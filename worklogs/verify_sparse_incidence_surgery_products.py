"""Check the integral surgery readout and the short-subset directory."""

from fractions import Fraction
from itertools import combinations, permutations, product
from random import Random


def subsets(n):
    return [set(i for i in range(n) if mask >> i & 1) for mask in range(1 << n)]


def packet_vector(indices, p, is_row):
    ports = (0, 1) if is_row else (1, 2)
    return {3*i + slot for i in indices for slot in ports if i < p}


def correction(left, right):
    return sum(-1 if p % 3 == 1 else 1 for p in left & right)


def check_surgeries():
    total = 0
    for p in range(1, 5):
        for left, right in product(subsets(p), repeat=2):
            for first, second in product((False, True), repeat=2):
                actual = correction(packet_vector(left, p, first), packet_vector(right, p, second))
                assert actual == (-len(left & right) if first != second else 0)
                total += 1
    return total


def check_directory(rows, width, block_size, cap):
    keys = []
    for start in range(0, width, block_size):
        block = range(start, min(start + block_size, width))
        for size in range(1, min(cap, len(block)) + 1):
            keys.extend(combinations(block, size))
    names = {key: i for i, key in enumerate(keys)}
    fixed = [{i for i, key in enumerate(keys) if col in key} for col in range(width)]
    entries = 0
    for row in rows:
        variable = set()
        for start in range(0, width, block_size):
            hits = sorted(i for i in row if start <= i < start + block_size)
            for offset in range(0, len(hits), cap):
                variable.add(names[tuple(hits[offset:offset + cap])])
        assert [len(variable & column) for column in fixed] == [int(i in row) for i in range(width)]
        entries += len(variable)
    assert entries*cap <= cap*len(rows)*((width+block_size-1)//block_size) + sum(map(len, rows))


def inverse(matrix):
    size = len(matrix)
    augmented = [[Fraction(x) for x in line] + [int(i == j) for j in range(size)]
                 for i, line in enumerate(matrix)]
    for j in range(size):
        pivot = next(i for i in range(j, size) if augmented[i][j])
        augmented[j], augmented[pivot] = augmented[pivot], augmented[j]
        scale = augmented[j][j]
        augmented[j] = [x/scale for x in augmented[j]]
        for i in range(size):
            if i != j and augmented[i][j]:
                multiple = augmented[i][j]
                augmented[i] = [x-multiple*y for x, y in zip(augmented[i], augmented[j])]
    return [line[size:] for line in augmented]


def check_circuit(n, arrows):
    # Split all gates so inputs meet the first colour, and outputs the second.
    gates = 2*n
    size = 2*gates
    surgery = [[0]*size for _ in range(size)]
    for a in range(gates):
        surgery[a][gates+a] = surgery[gates+a][a] = 1
    physical_arrows = [(2*a, 2*a+1) for a in range(n)] + [(2*a+1, 2*b) for a, b in arrows]
    for a, b in physical_arrows:
        surgery[a][gates+b] = surgery[gates+b][a] = -1
    response = inverse(surgery)
    for source in range(n):
        paths = [0]*n
        paths[source] = 1
        for a in range(n):
            for b in range(a+1, n):
                if (a, b) in arrows:
                    paths[b] += paths[a]
        for target, count in enumerate(paths):
            assert response[gates+2*source][2*target+1] == count


def check_unnamed_gate_order(partners, rng):
    width = len(partners)
    size = 2*width + 1
    parents = [[a-1] if a else [] for a in range(size)]
    for source, target in enumerate(partners):
        parents[width+1+target].append(source)
    counts = [[0]*size for _ in range(size)]
    for gate, incoming in enumerate(parents):
        counts[gate][gate] = 1
        for source in range(gate):
            counts[source][gate] = sum(counts[source][parent] for parent in incoming)

    row_order = list(range(size))
    col_order = list(range(size))
    rng.shuffle(row_order)
    rng.shuffle(col_order)
    observed = [[counts[i][j] for j in col_order] for i in row_order]
    sorted_rows = sorted(observed, key=lambda row: -sum(x > 0 for x in row))
    sorted_columns = sorted(zip(*sorted_rows), key=lambda col: sum(x > 0 for x in col))
    correction = inverse(list(zip(*sorted_columns)))
    decoded = [next(j for j in range(width) if correction[i][width+1+j] == -1) for i in range(width)]
    assert tuple(decoded) == partners


def check_signed_circuit(n, possible, weights):
    surgery = [[0]*(2*n) for _ in range(2*n)]
    for a in range(n):
        surgery[a][n+a] = surgery[n+a][a] = 1
    for (a, b), weight in zip(possible, weights):
        surgery[a][n+b] = surgery[n+b][a] = -weight
    response = inverse(surgery)
    for source in range(n):
        paths = [int(a == source) for a in range(n)]
        for (a, b), weight in zip(possible, weights):
            paths[b] += weight*paths[a]
        assert response[n+source][:n] == paths


def main():
    total = check_surgeries()
    for width in range(1, 9):
        for block in range(1, width + 1):
            for cap in range(1, block + 1):
                check_directory(subsets(width), width, block, cap)
    rng = Random(90217)
    rows = [{i for i in range(61) if rng.randrange(5) == 0} for _ in range(61)]
    check_directory(rows, 61, 9, 3)
    possible = list(combinations(range(4), 2))
    for mask in subsets(len(possible)):
        check_circuit(4, {possible[i] for i in mask})
    for weights in product((-1, 0, 1), repeat=len(possible)):
        check_signed_circuit(4, possible, weights)
    for partners in permutations(range(5)):
        check_unnamed_gate_order(partners, rng)
    print(f"Checked {total:,} surgery pairings, 64 split and 729 signed circuit matrices, 120 unnamed matching decodes, "
          "and all subset directories through eight columns.")


if __name__ == "__main__":
    main()
