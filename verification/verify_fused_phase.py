"""Check finite phase records and exact cut-rank certificates for fused phases.

The arithmetic is exact. A nonzero minor modulo 17, evaluated with eighth
root 2, certifies a nonzero minor over the complex eighth roots of unity.
"""

from collections import Counter
from fractions import Fraction
from itertools import product


PRIME = 17
ROOT_POWERS = tuple(pow(2, exponent, PRIME) for exponent in range(8))


def parity(value):
    return value.bit_count() % 2


def verify_one_bit_path():
    """Check all basis inputs and X-readout patterns on a rooted 3-node path."""
    checked_branches = 0
    for labels in product(range(8), repeat=3):
        addresses = [label >> 2 for label in labels]
        tables = [label & 3 for label in labels]
        weights = [table.bit_count() for table in tables]
        address = sum(addresses) % 2
        weight = sum(weights)
        selected_parity = sum((table >> address) & 1 for table in tables) % 2
        target_phase = (weight * (weight - 1) // 2 + 4 * selected_parity) % 8

        phase = sum(
            w * (w - 1) // 2 + 4 * (table & 1) + 4 * a * w
            for a, table, w in zip(addresses, tables, weights)
        )
        local_residues = [(w + 4 * a) % 8 for w, a in zip(weights, addresses)]
        running_residue = local_residues[2]
        sender_registers = []
        receiver_registers = []
        for parent_residue in reversed(local_residues[:-1]):
            sender_registers.append(running_residue)
            receiver_registers.append(running_residue)  # Three upward CNOTs.
            phase += parent_residue * receiver_registers[-1]
            running_residue = (parent_residue + receiver_registers[-1]) % 8
        assert phase % 8 == target_phase

        # Clean the edge records starting at the root. Each 3-bit X-basis
        # outcome supplies a branch factor of magnitude 1/sqrt(8).
        for outcomes in product(range(8), repeat=len(receiver_registers)):
            branch_phase = phase
            records = receiver_registers.copy()
            live_sums = sender_registers.copy()
            for outcome in outcomes:
                receive_label = records.pop()
                branch_phase += 4 * parity(outcome & receive_label)
                sender_label = live_sums.pop()
                for bit in range(3):
                    branch_phase += 4 * ((outcome >> bit) & (sender_label >> bit) & 1)
                # After the Z correction, the sender reverses the addition
                # that produced this record, one edge at a time down the tree.
            assert not records and not live_sums
            assert branch_phase % 8 == target_phase
            checked_branches += 1
    assert checked_branches == 32768
    return checked_branches


def attainable_table_labels(table_bits, modules):
    """Return all (XOR table, integer weight modulo eight) labels."""
    labels = {(0, 0)}
    for _ in range(modules):
        labels = {
            (aggregate ^ table, (weight + table.bit_count()) % 8)
            for aggregate, weight in labels
            for table in range(1 << table_bits)
        }
    return sorted(labels)


def rank_mod_17(matrix):
    """Gaussian elimination over the field of order 17."""
    matrix = [row.copy() for row in matrix]
    rank = 0
    for column in range(len(matrix[0])):
        pivot = next(
            (row for row in range(rank, len(matrix)) if matrix[row][column] % PRIME),
            None,
        )
        if pivot is None:
            continue
        matrix[rank], matrix[pivot] = matrix[pivot], matrix[rank]
        inverse = pow(matrix[rank][column], -1, PRIME)
        for row in range(rank + 1, len(matrix)):
            scale = matrix[row][column] * inverse % PRIME
            if scale:
                for entry in range(column, len(matrix[0])):
                    matrix[row][entry] = (
                        matrix[row][entry] - scale * matrix[rank][entry]
                    ) % PRIME
        rank += 1
        if rank == len(matrix):
            break
    return rank


def one_bit_ranks():
    one_module = (0, 1, 2, 4, 5, 6)
    two_modules = tuple(range(8))
    ranks = []
    for left, right in (
        (one_module, one_module),
        (one_module, two_modules),
        (two_modules, two_modules),
    ):
        ranks.append(rank_mod_17([
            [ROOT_POWERS[lvalue * rvalue % 8] for rvalue in right] for lvalue in left
        ]))
    return tuple(ranks)


def two_bit_ranks(left_modules, right_modules):
    """Evaluate the four address-Walsh cut blocks modulo 17."""
    table_bits = 4
    left = attainable_table_labels(table_bits, left_modules)
    right = attainable_table_labels(table_bits, right_modules)
    ranks = []
    for character in range(table_bits):
        block = []
        for left_table, left_weight in left:
            row = []
            for right_table, right_weight in right:
                table_xor = left_table ^ right_table
                signs = sum(
                    (-1) ** (parity(character & address) + ((table_xor >> address) & 1))
                    for address in range(table_bits)
                )
                row.append(ROOT_POWERS[left_weight * right_weight % 8] * signs % PRIME)
            block.append(row)
        ranks.append(rank_mod_17(block))
    return tuple(ranks)


def eighth_root_sum(exponents):
    """Represent a sum of eighth roots in the basis 1, ζ, ζ², ζ³."""
    coefficients = [0] * 4
    for exponent in exponents:
        reduced = exponent % 8
        coefficients[reduced % 4] += 1 if reduced < 4 else -1
    return tuple(coefficients)


def verify_central_witness():
    """Verify the weighted cut input and its eight-dimensional Fourier blocks."""
    labels = set(attainable_table_labels(4, 2))
    weights = {(0, 0): Fraction(1, 29)}
    for residue in range(1, 8):
        if residue % 2:
            for table in range(16):
                if table.bit_count() == 1:
                    weights[table, residue] = Fraction(1, 29)
        else:
            weights[0, residue] = Fraction(1, 29)
            for table in range(16):
                if table.bit_count() == 2:
                    weights[table, residue] = Fraction(1, 58)
    assert weights.keys() <= labels
    assert sum(weights.values()) == 1

    # The zero-residue Gram matrix is J/29. The others are 4I/29, so
    # the trivial table-character sector retains all eight residues
    # and each nontrivial sector retains the seven nonzero residues.
    for residue, left, right in product(range(8), range(4), range(4)):
        gram_entry = sum(
            probability * (-1) ** (((table >> left) ^ (table >> right)) & 1)
            for (table, weight), probability in weights.items()
            if weight == residue
        )
        if residue == 0:
            expected = Fraction(1, 29)
        else:
            expected = Fraction(4, 29) if left == right else 0
        assert gram_entry == expected

    # The full Fourier rows have Gram 8I. Removing column zero gives
    # 8I - J. In the 7-by-7 block, J has eigenvalue 7 once and 0 six times.
    for left, right in product(range(8), repeat=2):
        expected = 8 if left == right else 0
        assert eighth_root_sum((left - right) * column for column in range(8)) == (
            expected, 0, 0, 0
        )
        assert eighth_root_sum((left - right) * column for column in range(1, 8)) == (
            expected - 1, 0, 0, 0
        )

    # Multiplication by an address character shifts the label of a
    # table-character sector by XOR. The amplitude scale is 1/29.
    spectrum = Counter()
    for address_character, right_character in product(range(4), repeat=2):
        left_character = right_character ^ address_character
        if left_character and right_character:
            spectrum[Fraction(8, 841)] += 6
            spectrum[Fraction(1, 841)] += 1
        elif left_character or right_character:
            spectrum[Fraction(8, 841)] += 7
        else:
            spectrum[Fraction(8, 841)] += 8
    assert spectrum == {Fraction(8, 841): 104, Fraction(1, 841): 9}
    assert sum(weight * count for weight, count in spectrum.items()) == 1
    lower_bound = 1 - sum(sorted(spectrum.elements(), reverse=True)[:64])
    assert lower_bound == Fraction(329, 841)
    return lower_bound


def verify_central_windows():
    """Check the central class count, window coverage and offset encoding."""
    table_labels = attainable_table_labels(4, 2)
    labels = {
        (address, residue, min(table, table ^ 15))
        for address in range(4)
        for table, residue in table_labels
    }
    assert len(labels) == 116
    for address in range(4):
        for residue in range(8):
            count = sum(a == address and weight == residue for a, weight, _ in labels)
            assert count == (1 if residue == 0 else 4)

    # Replacing Alice's table by its complement-class representative
    # changes every addressed sign by the same, purely local factor.
    for table, address in product(range(16), range(4)):
        representative = min(table, table ^ 15)
        complemented = int(table != representative)
        assert ((table >> address) & 1) == (((representative >> address) & 1) ^ complemented)

    alphabet = len(labels)
    capacity = 64
    coverage = Counter()
    for window in range(alphabet):
        allowed = {(window + offset) % alphabet for offset in range(capacity)}
        assert len(allowed) == capacity
        coverage.update(allowed)
        offsets = {(label - window) % alphabet for label in allowed}
        assert offsets == set(range(capacity))
    assert coverage == {label: capacity for label in range(alphabet)}
    error = 1 - Fraction(capacity, alphabet)
    assert error == Fraction(13, 29)
    return error


def main():
    assert ROOT_POWERS[4] == PRIME - 1 and pow(2, 8, PRIME) == 1
    branches = verify_one_bit_path()
    ranks = one_bit_ranks()
    assert ranks == (5, 6, 8)
    print(f"One-bit phase and cleanup verified for {branches:,} path cases.")
    print(f"One-bit cut-rank lower certificates for 1+1, 1+2, 2+2: {ranks}.")

    cases = (
        ((1, 1), (13, 12, 12, 12)),
        ((1, 2), (13, 13, 13, 13)),
        ((2, 2), (29, 28, 28, 28)),
    )
    for (left, right), expected in cases:
        ranks = two_bit_ranks(left, right)
        assert ranks == expected
        print(f"Two-bit {left}+{right} Walsh block ranks {ranks}; total {sum(ranks)}.")
    lower_bound = verify_central_witness()
    print(f"Six-gate half-diamond lower bound on the two-bit 2+2 cut: {lower_bound}.")
    upper_bound = verify_central_windows()
    print(f"Six-gate half-diamond upper bound from cyclic windows: {upper_bound}.")


if __name__ == "__main__":
    main()
