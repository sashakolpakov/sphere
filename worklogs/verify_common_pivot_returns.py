"""Check the common-pivot criterion against the original nine return families."""

from itertools import combinations, permutations

from verify_cycle_restriction_returns import cycles, matrix_rank, permutation, raw_betti


def subsets(values):
    return [set(subset) for size in range(len(values) + 1)
            for subset in combinations(values, size)]


def check(cycle_data, tip_choices):
    degree = sum(map(len, cycle_data))
    identity = tuple(range(degree))
    back = tuple((i - 1) % degree for i in identity)
    p = permutation(cycle_data, degree)

    def tip(supports):
        selected = [[i for i in cycle if i in support]
                    for cycle, support in zip(cycle_data, supports)]
        return permutation([c for c in selected if len(c) > 1], degree)

    def defect(q):
        return degree + 1 - len(cycles(q)) - len(cycles([(j + 1) % degree for j in q]))

    counts = [0, 0]
    for left, right in tip_choices:
        u, v = tip(left), tip(right)
        w = tip([a | b for a, b in zip(left, right)])
        predicted = defect(u) == defect(v) == 0 and defect(w) == defect(p)
        actual = raw_betti([identity, back, p, u, v]) == 0
        assert actual == predicted, (cycle_data, left, right, predicted, actual)
        counts[predicted] += 1
    return counts


def check_opposite_pairs():
    size = 4
    identity = tuple(range(2 * size))
    # Alternating A_i,B_i slots make the full clock numerical.
    back = tuple((i - 1) % (2 * size) for i in identity)
    a = (1, 0, 3, 2)
    count = 0
    for q in permutations(range(size)):
        inv = tuple(q.index(i) for i in range(size))
        b = tuple(q[a[inv[j]]] for j in range(size))
        if b[0] == 2:  # crossing matching on the four B slots
            continue
        p = list(identity)
        u = list(identity)
        v = list(identity)
        for i in range(size):
            p[2 * i] = 2 * q[i] + 1
            p[2 * i + 1] = 2 * a[inv[i]]
            u[2 * i] = 2 * a[i]
            v[2 * i + 1] = 2 * b[i] + 1
        families = [[(q[i] + 1) % size for i in range(size)],
                    [inv[a[i]] for i in range(size)]]
        relations = []
        for sign, perm in zip((1, -1), families):
            for orbit in cycles(perm):
                row = [0] * (size // 2)
                for i in orbit:
                    row[i // 2] += sign
                relations.append(row)
        actual = raw_betti([identity, back, p, u, v])
        assert actual == size // 2 - matrix_rank(relations), (q, actual)
        count += 1
    return count


def main():
    totals = [0, 0]
    for cycle in ([0, 1, 2], [0, 2, 1], [0, 3, 1, 2], [0, 2, 3, 1]):
        options = [part | {cycle[0]} for part in subsets(cycle[1:])]
        result = check([cycle], [([a], [b]) for a in options for b in options])
        totals = [x + y for x, y in zip(totals, result)]

    # Each transposition in the second row may use a different pivot from
    # the first row's preferred cyclic origin. Both triples are interleaved.
    triples = [[0, 2, 4], [1, 5, 3]]
    choices = []
    for r, s in ((0, 0), (1, 2), (2, 1)):
        a, b = triples
        left = [{a[r], a[(r + 1) % 3]}, {b[s], b[(s + 1) % 3]}]
        right = [{a[r], a[(r - 1) % 3]}, {b[s], b[(s - 1) % 3]}]
        choices.append((left, right))
        choices.append((left, [{a[r]}, set(b)]))
        choices.append((right, left))
    result = check(triples, choices)
    totals = [x + y for x, y in zip(totals, result)]
    assert all(totals)
    print(f"Matched raw nine-family rank in {sum(totals)} cases "
          f"({totals[1]} zero and {totals[0]} positive first Betti numbers).")


if __name__ == "__main__":
    main()
    print(f"Checked the opposite-pair presentation on {check_opposite_pairs()} tables.")
