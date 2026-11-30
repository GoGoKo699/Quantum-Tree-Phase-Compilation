"""Reproduce finite circuit and cut checks with Python's standard library."""

from cmath import exp
from fractions import Fraction
from itertools import product
from math import pi, sqrt
from random import Random

from reference_circuit import compile_tree, simulate_basis


def rank(matrix, tolerance=1e-9):
    """Numerical row rank for the small diagnostic phase matrices."""
    rows = [list(row) for row in matrix]
    pivot_row = 0
    for column in range(len(rows[0])):
        candidate = max(range(pivot_row, len(rows)), key=lambda i: abs(rows[i][column]))
        if abs(rows[candidate][column]) < tolerance:
            continue
        rows[pivot_row], rows[candidate] = rows[candidate], rows[pivot_row]
        pivot = rows[pivot_row]
        for row in rows[pivot_row + 1:]:
            ratio = row[column] / pivot[column]
            for j in range(column, len(row)):
                row[j] -= ratio * pivot[j]
        pivot_row += 1
        if pivot_row == len(rows):
            break
    return pivot_row


def check_gate_schedule(circuit, edges):
    adjacency = {frozenset(edge) for edge in edges}
    measurements = {}
    messages = {}
    corrected = set()
    resets = set()
    for operation in circuit.operations:
        kind, wires = operation.kind, operation.qubits
        sites = {circuit.wire_sites[w] for w in wires}
        assert len(wires) == len(set(wires))
        if kind == "LINK_CNOT":
            sender = circuit.wire_sites[wires[0]]
            receiver = circuit.wire_sites[wires[1]]
            assert not measurements
            assert circuit.parents[sender] == receiver
            assert sites in adjacency
        elif kind == "SEND":
            child = operation.destination
            assert child not in messages
            messages[child] = operation
            for wire in wires:
                assert measurements[wire] == circuit.parents[child]
        elif kind == "Z_IF":
            target, bit = wires
            child = circuit.wire_sites[target]
            assert bit in messages[child].qubits
            assert bit not in corrected
            corrected.add(bit)
        else:
            assert len(sites) == 1
        if kind == "X_MEASURE":
            wire, = wires
            assert wire not in measurements
            measurements[wire] = circuit.wire_sites[wire]
        elif kind == "RESET":
            wire, = wires
            assert wire in corrected and wire not in resets
            resets.add(wire)
    assert corrected == resets == set(measurements)
    assert circuit.link_resources() == tuple((m, m) for m in circuit.link_widths)


def check_cuts(circuit, theta):
    total = circuit.subtree_sizes[circuit.root]
    for v, parent in enumerate(circuit.parents):
        if parent is None:
            continue
        s = circuit.subtree_sizes[v]
        assert 2 * s <= total
        d = circuit.phase_order or total + 1
        matrix = [
            [exp(1j * theta * a * b) for b in range(total - s + 1)]
            for a in range(s + 1)
        ]
        expected = min(s + 1, d)
        assert rank(matrix) == expected
        assert circuit.link_widths[v] == (expected - 1).bit_length()


def check_branches(circuit, theta, samples, rng):
    n = sum(map(len, circuit.data_wires))
    m = len(circuit.measurement_wires)
    count = 0
    for state in samples:
        bits = tuple((state >> i) & 1 for i in range(n))
        weight = sum(bits)
        expected = weight * (weight - 1) // 2
        if circuit.phase_order is not None:
            expected %= circuit.phase_order
        if m <= 4:
            outcomes = product((0, 1), repeat=m)
        else:
            alternate = tuple(i % 2 for i in range(m))
            outcomes = [
                (0,) * m,
                (1,) * m,
                alternate,
                tuple(rng.randrange(2) for _ in range(m)),
            ]
        for record in outcomes:
            branch = simulate_basis(circuit, bits, record)
            assert branch.phase_exponent == expected and branch.sign_bit == 0
            assert branch.measurements == m and branch.probability == 2 ** -m
            reference = exp(1j * theta * expected) * 2 ** (-m / 2)
            assert abs(branch.amplitude(theta) - reference) < 1e-12
            count += 1
    return count


def check_fourier_witnesses():
    for d in (2, 3, 5, 8, 11):
        for r in range(1, d + 1):
            rows = [
                [exp(2j * pi * a * b / d) / sqrt(r * d) for b in range(d)]
                for a in range(r)
            ]
            for i, left in enumerate(rows):
                for j, right in enumerate(rows):
                    overlap = sum(x * y.conjugate() for x, y in zip(left, right))
                    assert abs(overlap - (1 / r if i == j else 0)) < 1e-12
    # Saving one gate on a rank-r cut leaves rank at most 2**(ceil(log2(r))-1).
    gaps = [1 - Fraction(1 << ((r - 1).bit_length() - 1), r) for r in range(2, 9)]
    assert min(gaps) == Fraction(1, 5)


def check_carry_obstruction():
    # A sender-side X-basis phase on the high binary bit of w=0,1,2 is
    # +,+,- for data weights 0,1,2. It cannot factor into two one-qubit phases.
    def sign(a, b):
        return (-1) ** ((a + b) >> 1)

    assert sign(0, 0) * sign(1, 1) != sign(0, 1) * sign(1, 0)


def check_local_phase_decomposition():
    # Compute AND, apply a T power, and uncompute AND.
    for exponent, a, b in product(range(8), (0, 1), (0, 1)):
        scratch = 0
        scratch ^= a & b
        applied = (exponent * scratch) % 8
        scratch ^= a & b
        assert scratch == 0 and applied == (exponent * a * b) % 8


def check_architecture_resources(rng):
    n = 15
    edges = [(v, (v - 1) // 2) for v in range(1, n)]
    circuit = compile_tree([1] * n, edges, phase_order=8)
    assert circuit.root == 0
    expected = (0, 3, 3) + (2,) * 4 + (1,) * 8
    assert circuit.link_widths == expected
    assert sum(crossings for crossings, _ in circuit.link_resources()) == 22
    assert sum(bits for _, bits in circuit.link_resources()) == 22
    check_gate_schedule(circuit, edges)
    count = check_branches(circuit, pi / 4, rng.sample(range(1 << n), 100), rng)

    edges = [(0, v) for v in range(1, 9)]
    circuit = compile_tree([0] + [1] * 8, edges, phase_order=8)
    assert circuit.root == 0 and circuit.link_widths == (0,) + (1,) * 8
    assert sum(crossings for crossings, _ in circuit.link_resources()) == 8
    return count


def main():
    rng = Random(48331)
    instances = [
        ([1], []),
        ([4], []),
        ([1, 0, 0, 1], [(0, 1), (1, 2), (2, 3)]),
        ([0, 2, 2, 3], [(0, 1), (0, 2), (0, 3)]),
        ([7, 0, 1], [(0, 1), (1, 2)]),
        ([4, 0, 2, 2, 0], [(0, 1), (1, 2), (2, 3), (2, 4)]),
    ]
    for modules in range(2, 8):
        edges = [(v, rng.randrange(v)) for v in range(1, modules)]
        populations = [0] * modules
        for _ in range(7):
            populations[rng.randrange(modules)] += 1
        instances.append((populations, edges))

    branches = 0
    odd_order_tests = 0
    for populations, edges in instances:
        n = sum(populations)
        samples = range(1 << n)
        for d in (None, 1, 2, 3, 4, 5, 8, 11):
            circuit = compile_tree(populations, edges, d)
            theta = pi * sqrt(2) if d is None else 2 * pi / d
            check_cuts(circuit, theta)
            check_gate_schedule(circuit, edges)
            branches += check_branches(circuit, theta, samples, rng)
            odd_order_tests += d in (3, 5, 11)
    branches += check_architecture_resources(rng)
    circuit = compile_tree([4, 3], [(0, 1)], phase_order=5)
    theta = 4 * pi / 5
    check_cuts(circuit, theta)
    branches += check_branches(circuit, theta, range(1 << 7), rng)
    check_fourier_witnesses()
    check_carry_obstruction()
    check_local_phase_decomposition()

    print(f"Passed {branches:,} corrected gate-level basis/outcome branches.")
    print(f"Checked cuts and schedules on {len(instances)} weighted trees and 8 phase orders.")
    print(f"Passed {odd_order_tests} odd-order circuit cases, the carry obstruction, and Fourier witnesses.")
    print("Verified 22 upward CNOTs and 22 downward bits on the 15-module example.")


if __name__ == "__main__":
    main()
