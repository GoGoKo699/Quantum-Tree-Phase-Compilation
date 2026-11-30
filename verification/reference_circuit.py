"""Gate-level compiler and exact basis-branch evaluator for a modular tree."""

from cmath import exp
from collections import Counter
from dataclasses import dataclass
from math import sqrt


@dataclass(frozen=True)
class Operation:
    kind: str
    qubits: tuple[int, ...]
    exponent: int = 0
    destination: int | None = None


@dataclass(frozen=True)
class Circuit:
    phase_order: int | None
    root: int
    parents: tuple[int | None, ...]
    subtree_sizes: tuple[int, ...]
    link_widths: tuple[int, ...]
    data_wires: tuple[tuple[int, ...], ...]
    wire_sites: tuple[int, ...]
    operations: tuple[Operation, ...]

    @property
    def measurement_wires(self):
        return tuple(op.qubits[0] for op in self.operations if op.kind == "X_MEASURE")

    def link_resources(self):
        """Return upward CNOT and downward bit counts, indexed by child module."""
        crossings = Counter()
        messages = Counter()
        for operation in self.operations:
            if operation.kind == "LINK_CNOT":
                control, _ = operation.qubits
                crossings[self.wire_sites[control]] += 1
            if operation.kind == "SEND":
                messages[operation.destination] += len(operation.qubits)
        return tuple(
            (crossings[v], messages[v]) for v in range(len(self.parents))
        )


@dataclass(frozen=True)
class Branch:
    phase_exponent: int
    sign_bit: int
    measurements: int

    @property
    def probability(self):
        """The probability of this complete measurement record."""
        return 2.0 ** -self.measurements

    def amplitude(self, theta):
        return (-1) ** self.sign_bit * sqrt(self.probability) * exp(
            1j * theta * self.phase_exponent
        )


def _root_tree(populations, edges):
    count = len(populations)
    adjacency = [[] for _ in populations]
    seen = set()
    for u, v in edges:
        if not (0 <= u < count and 0 <= v < count) or u == v:
            raise ValueError("Each link must join two distinct valid modules")
        edge = (min(u, v), max(u, v))
        if edge in seen:
            raise ValueError("Duplicate tree link")
        seen.add(edge)
        adjacency[u].append(v)
        adjacency[v].append(u)
    if len(seen) != count - 1:
        raise ValueError("The module graph must be a tree")
    for neighbors in adjacency:
        neighbors.sort()

    def orient(root):
        parents = [None] * count
        order = [root]
        visited = {root}
        for v in order:
            for neighbor in adjacency[v]:
                if neighbor not in visited:
                    parents[neighbor] = v
                    order.append(neighbor)
                    visited.add(neighbor)
        if len(order) != count:
            raise ValueError("The module graph must be connected")
        sizes = list(populations)
        for v in reversed(order[1:]):
            sizes[parents[v]] += sizes[v]
        return parents, order, sizes

    parents, order, sizes = orient(0)
    total = sizes[0]

    def heaviest_piece(v):
        pieces = [total - sizes[v]]
        pieces.extend(sizes[c] for c in adjacency[v] if parents[c] == v)
        return max(pieces)

    root = next(v for v in range(count) if 2 * heaviest_piece(v) <= total)
    parents, order, sizes = orient(root)
    children = [tuple(c for c in adjacency[v] if parents[c] == v) for v in order]
    return root, parents, order, sizes, dict(zip(order, children))


def _adder(source, target, carry):
    """Cuccaro majority/unmajority ripple addition modulo 2**len(target)."""
    lower_source = (carry,) + source[:-1]
    stages = list(zip(source, target, lower_source))
    gates = []
    for a, b, c in stages:
        gates.extend(
            (Operation("CNOT", (a, b)), Operation("CNOT", (a, c)),
             Operation("TOFFOLI", (c, b, a)))
        )
    for a, b, c in reversed(stages):
        gates.extend(
            (Operation("TOFFOLI", (c, b, a)), Operation("CNOT", (a, c)),
             Operation("CNOT", (c, b)))
        )
    return gates


class _Builder:
    def __init__(self, count):
        self.operations = []
        self.wire_sites = []
        self.free = [[] for _ in range(count)]

    def allocate(self, site, width):
        wires = []
        for _ in range(width):
            if self.free[site]:
                wires.append(self.free[site].pop())
            else:
                wires.append(len(self.wire_sites))
                self.wire_sites.append(site)
        return tuple(wires)

    def release(self, site, *registers):
        for register in registers:
            self.free[site].extend(register)

    def emit(self, kind, qubits, exponent=0, destination=None):
        self.operations.append(Operation(kind, qubits, exponent, destination))

    def _copy(self, source, destination):
        for a, b in zip(source, destination):
            self.emit("CNOT", (a, b))

    def add(self, site, source, target, subtract=False):
        # Padding preserves every source wire and gives the adder disjoint inputs.
        padded = self.allocate(site, len(target))
        carry = self.allocate(site, 1)
        self._copy(source, padded)
        gates = _adder(padded, target, carry[0])
        self.operations.extend(reversed(gates) if subtract else gates)
        self._copy(source, padded)
        self.release(site, padded, carry)

    def less_than(self, site, left, right, flag):
        """XOR [left < right] into flag by extracting signed subtraction."""
        difference = self.allocate(site, 1 + max(len(left), len(right)))
        start = len(self.operations)
        self._copy(left, difference)
        self.add(site, right, difference, subtract=True)
        prefix = self.operations[start:]
        self.emit("CNOT", (difference[-1], flag))
        self.operations.extend(reversed(prefix))
        self.release(site, difference)

    def add_residue(self, site, source, target, modulus):
        """Add two inputs in [0, modulus) and clear the reduction flag."""
        if modulus == 1 << len(target):
            self.add(site, source, target)
            return

        high = self.allocate(site, 1)
        flag = self.allocate(site, 1)
        constant = self.allocate(site, len(target) + 1)
        wide_target = target + high
        self.add(site, source, wide_target)

        # Set flag iff the unreduced sum is at least the modulus.
        constant_ones = [
            wire for index, wire in enumerate(constant) if (modulus >> index) & 1
        ]
        for wire in constant_ones:
            self.emit("X", (wire,))
        self.emit("X", flag)
        self.less_than(site, wide_target, constant, flag[0])
        for wire in constant_ones:
            self.emit("X", (wire,))

        # Subtract the modulus on the reduction branch. After reduction, the
        # new result is smaller than source exactly when reduction occurred.
        for wire in constant_ones:
            self.emit("CNOT", (flag[0], wire))
        self.add(site, constant, wide_target, subtract=True)
        for wire in constant_ones:
            self.emit("CNOT", (flag[0], wire))
        self.less_than(site, target, source, flag[0])
        self.release(site, high, flag, constant)


def _accumulate(builder, site, groups, target, modulus, phase_order):
    start = len(builder.operations)
    builder._copy(groups[0], target)
    arithmetic = builder.operations[start:]
    for source in groups[1:]:
        for i, a in enumerate(target):
            for j, b in enumerate(source):
                exponent = 1 << (i + j)
                if phase_order is not None:
                    exponent %= phase_order
                if exponent:
                    builder.emit("CONTROLLED_PHASE", (a, b), exponent)
        start = len(builder.operations)
        builder.add_residue(site, source, target, modulus)
        arithmetic.extend(builder.operations[start:])
    return arithmetic


def compile_tree(populations, edges, phase_order=None):
    """Compile order-d phase, or an incommensurate phase when order is None.

    Modules are numbered from 0; edges are unordered pairs of module numbers.
    Registers are little endian. The caller provides arbitrary input on data
    wires. All other wires start in zero.
    """
    populations = tuple(populations)
    if not populations or any(type(n) is not int or n < 0 for n in populations):
        raise ValueError("Provide nonnegative integer populations for a nonempty tree")
    if not sum(populations):
        raise ValueError("At least one data qubit is required")
    if phase_order is not None and (type(phase_order) is not int or phase_order < 1):
        raise ValueError("A finite order must be a positive integer")

    root, parents, order, sizes, children = _root_tree(populations, edges)
    capacities = [s + 1 if phase_order is None else min(s + 1, phase_order) for s in sizes]
    widths = [(capacity - 1).bit_length() for capacity in capacities]
    builder = _Builder(len(populations))
    data = tuple(builder.allocate(v, n) for v, n in enumerate(populations))
    senders = {v: builder.allocate(v, widths[v]) for v in order if widths[v]}
    receivers = {
        v: builder.allocate(parents[v], widths[v])
        for v in order[1:] if widths[v]
    }

    inverse = {}
    for v in reversed(order):
        if not widths[v]:
            continue
        groups = [(wire,) for wire in data[v]]
        groups.extend(receivers[c] for c in children[v] if c in receivers)
        modulus = 1 << widths[v]
        if phase_order is not None and capacities[v] == phase_order:
            modulus = phase_order
        inverse[v] = _accumulate(builder, v, groups, senders[v], modulus, phase_order)
        if v == root:
            builder.operations.extend(reversed(inverse[v]))
        else:
            for a, b in zip(senders[v], receivers[v]):
                builder.emit("LINK_CNOT", (a, b))

    for v in order[1:]:
        if not widths[v]:
            continue
        for wire in receivers[v]:
            builder.emit("X_MEASURE", (wire,))
        builder.emit("SEND", receivers[v], destination=v)
        for a, b in zip(senders[v], receivers[v]):
            # First operand is local. The second names a classical message bit.
            builder.emit("Z_IF", (a, b))
        for wire in receivers[v]:
            builder.emit("RESET", (wire,))
        builder.operations.extend(reversed(inverse[v]))

    widths[root] = 0
    return Circuit(
        phase_order, root, tuple(parents), tuple(sizes), tuple(widths),
        data, tuple(builder.wire_sites), tuple(builder.operations),
    )


def simulate_basis(circuit, bits, outcomes):
    """Evaluate a selected measurement branch exactly in phase-exponent form."""
    data_wires = tuple(wire for module in circuit.data_wires for wire in module)
    bits = tuple(bits)
    outcomes = tuple(outcomes)
    measurement_wires = circuit.measurement_wires
    if len(bits) != len(data_wires) or len(outcomes) != len(measurement_wires):
        raise ValueError("Wrong number of input or measurement bits")
    if any(bit not in (0, 1) for bit in bits + outcomes):
        raise ValueError("Every input and outcome must be 0 or 1")

    values = [0] * len(circuit.wire_sites)
    for wire, bit in zip(data_wires, bits):
        values[wire] = bit
    selected = dict(zip(measurement_wires, outcomes))
    measured = {}
    delivered = {}
    exponent = sign = 0
    for operation in circuit.operations:
        qubits = operation.qubits
        match operation.kind:
            case "X":
                values[qubits[0]] ^= 1
            case "CNOT" | "LINK_CNOT":
                a, b = qubits
                values[b] ^= values[a]
            case "TOFFOLI":
                a, b, c = qubits
                values[c] ^= values[a] & values[b]
            case "CONTROLLED_PHASE":
                a, b = qubits
                exponent += operation.exponent * (values[a] & values[b])
            case "X_MEASURE":
                wire, = qubits
                measured[wire] = selected[wire]
                sign ^= values[wire] & measured[wire]
            case "SEND":
                for wire in qubits:
                    delivered[operation.destination, wire] = measured[wire]
            case "Z_IF":
                target, bit_wire = qubits
                bit = delivered[circuit.wire_sites[target], bit_wire]
                sign ^= values[target] & bit
            case "RESET":
                wire, = qubits
                if wire not in measured:
                    raise AssertionError("Reset scheduled before measurement")
                values[wire] = 0
            case _:
                raise ValueError(f"Unknown operation {operation.kind}")

    if tuple(values[w] for w in data_wires) != bits:
        raise AssertionError("Data basis label changed")
    for wire in data_wires:
        values[wire] = 0
    if any(values):
        raise AssertionError("A scratch wire was left uncleared")
    if circuit.phase_order is not None:
        exponent %= circuit.phase_order
    return Branch(exponent, sign, len(measurement_wires))
