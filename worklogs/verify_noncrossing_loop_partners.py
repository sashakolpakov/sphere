"""Reconstruct loop partners from the local noncrossing marks of the blue plane map."""

from itertools import permutations


def cycles(perm):
    rows = []
    seen = set()
    for i in range(len(perm)):
        if i in seen:
            continue
        row = []
        while i not in seen:
            seen.add(i)
            row.append(i)
            i = perm[i]
        rows.append(row)
    return rows


def inverse(perm):
    result = [None] * len(perm)
    for i, x in enumerate(perm):
        result[x] = i
    return tuple(result)


def canonical_sigmas(n, min_part=1):
    if n == 0:
        yield ()
        return
    for k in range(min_part, n + 1):
        first = tuple(range(1, k)) + (0,)
        for rest in canonical_sigmas(n - k, k):
            yield first + tuple(x + k for x in rest)


def matchings(sites):
    if not sites:
        yield ()
        return
    first = sites[0]
    for i in range(1, len(sites)):
        for rest in matchings(sites[1:i] + sites[i + 1 :]):
            yield ((first, sites[i]),) + rest


def connected(p, sigma):
    seen = {0}
    stack = [0]
    while stack:
        x = stack.pop()
        for y in (p[x], sigma[x]):
            if y not in seen:
                seen.add(y)
                stack.append(y)
    return len(seen) == len(p)


def decode(blue_rotation, marks):
    pairing = {}
    red_rotation = []
    for row, pairs in zip(blue_rotation, marks):
        index = {d: k for k, d in enumerate(row)}
        intervals = []
        for a, l in pairs:
            left, right = sorted([index[a, "in"], index[l, "out"]])
            intervals.append((left, right))
            assert a not in pairing and l not in pairing
            pairing[a] = l
            pairing[l] = a
        for a, b in intervals:
            assert not any(a < c < b < d for c, d in intervals)
    for row in blue_rotation:
        red_rotation.append(
            [(i, "in") if end == "out" else (pairing[i], "out") for i, end in row]
        )
    return pairing, red_rotation


def check(size):
    all_pairs = tuple(matchings(tuple(range(size))))
    records = two_loop_pairs = 0
    for sigma in canonical_sigmas(size):
        rows = cycles(inverse(sigma))
        vertex = {i: v for v, row in enumerate(rows) for i in row}
        for p in permutations(range(size)):
            rho = tuple(p[sigma[i]] for i in range(size))
            if len(rows) + len(cycles(p)) + len(cycles(rho)) != size + 2 or not connected(p, sigma):
                continue
            loops = {p[i] for i in range(size) if vertex[i] == vertex[p[i]]}
            if len(loops) < size // 2:
                continue
            red = [[end for i in row for end in ((i, "in"), (p[i], "out"))] for row in rows]
            inv_rho = inverse(rho)
            for pairs in all_pairs:
                if any(a not in loops and l not in loops for a, l in pairs):
                    continue
                j = dict(pairs)
                j.update((l, a) for a, l in pairs)
                b = tuple(inv_rho[j[i]] for i in range(size))
                if len(rows) + len(cycles(b)) + len(cycles(tuple(b[sigma[i]] for i in range(size)))) != size + 2:
                    continue
                assert connected(b, sigma)
                inv_b = inverse(b)
                blue = [
                    [end for k, i in enumerate(row) for end in (
                        (i, "out"), (inv_b[row[(k + 1) % len(row)]], "in")
                    )]
                    for row in rows
                ]
                marks = [[] for _ in rows]
                for a, l in pairs:
                    if l not in loops:
                        a, l = l, a
                    assert vertex[l] == vertex[b[a]]
                    marks[vertex[l]].append((a, l))
                got_j, got_red = decode(blue, marks)
                assert got_j == j and got_red == red
                records += 1
                two_loop_pairs += any(a in loops and l in loops for a, l in pairs)
    print(f"{size} arcs: {records} records reconstructed, {two_loop_pairs} with loop-loop pairs")


if __name__ == "__main__":
    for size in (2, 4, 6):
        check(size)
