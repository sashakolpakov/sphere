"""Check the six-site cumulant with scalar moments and nonabelian transports."""

from collections import Counter
from fractions import Fraction
from itertools import permutations, product
from math import factorial, prod


def matchings(sites):
    if not sites:
        yield ()
        return
    i, *rest = sites
    for j in rest:
        for tail in matchings([x for x in rest if x != j]):
            yield ((i, j),) + tail


def table(n, pairs):
    s = [0] * (6 * n)
    for i, j in pairs:
        s[i], s[j] = j, i
    u = [6 * block + j for block in range(n) for j in (1, 2, 0, 5, 3, 4)]
    v = [6 * block + j for block in range(n) for j in (3, 4, 5, 0, 1, 2)]
    return s, u, v


def cycles(p):
    seen = set()
    result = []
    for i in range(len(p)):
        if i not in seen:
            cycle = []
            while i not in seen:
                seen.add(i)
                cycle.append(i)
                i = p[i]
            result.append(cycle)
    return result


def face_words(s, u, v):
    faces = cycles([u[j] for j in s])
    circuits = [word for word in cycles([v[j] for j in s]) if min(word) < min(s[i] for i in word)]
    return faces, circuits


def binary_rank(rows):
    pivots = {}
    for row in rows:
        while row:
            p = row.bit_length()
            if p not in pivots:
                pivots[p] = row
                break
            row ^= pivots[p]
    return len(pivots)


def connected_betti_profile(n):
    profile = Counter()
    for pairs in matchings(range(6 * n)):
        # Here n is at most two, so a single interchart edge ensures connectivity.
        if n == 2 and not any(i // 6 != j // 6 for i, j in pairs):
            continue
        s, u, v = table(n, pairs)
        faces, circuits = face_words(s, u, v)
        edge = {i: bit for bit, pair in enumerate(pairs) for i in pair}
        rows = []
        for word in faces + circuits:
            row = 0
            for i in word:
                row ^= 1 << edge[i]
            rows.append(row)
        b2 = len(rows) - binary_rank(rows)
        profile[len(faces), len(circuits), b2] += 1
    return profile


def multiply_polynomials(a, b):
    result = Counter()
    for first, c in a.items():
        for second, e in b.items():
            result[tuple(sorted(first + second))] += c * e
    return result


def scaled_observable_polynomial(d, colors, q):
    """q^3 V for q=1 or 2; one independent Hermitian matrix per ordinary colour."""
    size = d * q

    def trace(labels):
        result = Counter()
        for indices in product(range(size), repeat=3):
            entries = []
            for pos, (col, shift) in enumerate(labels):
                row = indices[pos] ^ shift
                column = indices[(pos + 1) % 3] ^ shift
                entries.append((col, row, column))
            result[tuple(sorted(entries))] += 1
        return result

    all_colors = list(product(range(colors), range(q)))
    result = Counter()
    for labels in product(all_colors, repeat=3):
        result.update(multiply_polynomials(trace(labels), trace(labels[::-1])))
    return result


def gaussian_moment(monomial):
    entries = Counter(monomial)
    answer = 1
    for (color, row, col), count in entries.items():
        if row == col:
            if count % 2:
                return 0
            answer *= prod(range(1, count, 2))
        else:
            if count != entries[color, col, row]:
                return 0
            if row < col:
                answer *= factorial(count)
    return answer


def gaussian_cumulants(d, colors, q):
    observable = scaled_observable_polynomial(d, colors, q)
    moments = []
    for j, polynomial in enumerate([observable, multiply_polynomials(observable, observable)], 1):
        value = sum(coefficient * gaussian_moment(monomial) for monomial, coefficient in polynomial.items())
        moments.append(Fraction(value, q ** (3 * j)))
    return moments[0], moments[1] - moments[0] ** 2


def symmetric_group():
    elements = list(permutations(range(3)))
    mul = [[elements.index(tuple(b[j] for j in a)) for b in elements] for a in elements]
    inv = [row.index(0) for row in mul]
    return mul, inv


def constraint_assignments(edges, size, mul, inv):
    """Count literal index assignments B=A*h on rows, columns and colours."""
    graph = [[] for _ in range(size)]
    for a, b, h in edges:
        graph[a].append((b, h))
        graph[b].append((a, inv[h]))
    phases = {}
    components = 0
    for root in range(size):
        if root in phases:
            continue
        phases[root] = 0
        components += 1
        queue = [root]
        while queue:
            a = queue.pop()
            for b, h in graph[a]:
                value = mul[phases[a]][h]
                if b in phases:
                    if phases[b] != value:
                        return 0
                else:
                    phases[b] = value
                    queue.append(b)
    return len(mul) ** components


def check_nonabelian_covariance():
    mul, inv = symmetric_group()
    for pairs in matchings(range(6)):
        s, u, v = table(1, pairs)
        faces, circuits = face_words(s, u, v)
        for values in product(range(6), repeat=3):
            dart = [0] * 6
            equations = []
            for (i, j), h in zip(pairs, values):
                dart[i], dart[j] = h, inv[h]
                # One row variable per occurrence, and three colour variables.
                equations.extend(((i, u[j], h), (u[i], j, h), (6 + min(i, v[i]), 6 + min(j, v[j]), h)))
            consistent = True
            for word in faces + circuits:
                holonomy = 0
                for i in word:
                    holonomy = mul[holonomy][dart[i]]
                consistent &= holonomy == 0
            expected = 6 ** (len(faces) + len(circuits)) if consistent else 0
            assert constraint_assignments(equations, 9, mul, inv) == expected
    print("S3 transport: all 15 matchings and 216 assignments per matching passed")


def main():
    profiles = [connected_betti_profile(n) for n in (1, 2)]
    assert [sum(p.values()) for p in profiles] == [15, 10170]
    for d, colors, q in ((1, 1, 1), (2, 1, 1), (1, 2, 1), (2, 2, 1), (1, 1, 2), (1, 2, 2)):
        expected = tuple(sum(count * d**f * colors**l * q**b for (f, l, b), count in p.items()) for p in profiles)
        actual = gaussian_cumulants(d, colors, q)
        assert expected == actual, (d, colors, q, expected, actual)
        print(f"d={d}, D={colors}, q={q}: cumulants {expected}")
    check_nonabelian_covariance()


if __name__ == "__main__":
    main()
