"""Check the prescribed neutral-face chords, including both one-sided endpoint cases."""

from itertools import pairwise, permutations


def neutral_slit(p):
    n = len(p)
    times = [p.index(i) + 1 for i in range(n)]
    variations = []
    for i, (a, b) in enumerate(pairwise(times)):
        lo, hi = sorted((a, b))
        flags = [
            False,
            *(lo <= s < hi and p[s - 1] <= i for s in range(1, n + 1)),
            False,
        ]
        w = [s if flags[s] else -s for s in range(1, n + 1) if flags[s] != flags[s + 1]]
        variations.append(w if a < b else [-s for s in reversed(w)])

    boundary = []
    upper, lower = {}, {}
    start, finish = {}, {}
    verticals = [[] for _ in range(n + 1)]
    for i, time in enumerate(times):
        if i:
            for z in variations[i - 1]:
                upper[i - 1, abs(z)] = len(boundary)
                verticals[abs(z)].append(i - 1)
                boundary.append(z)
        start[time] = len(boundary)
        boundary.append(-time)
        if time > 1:
            finish[time - 1] = len(boundary)
            boundary.append(time - 1)
    for i in reversed(range(n - 1)):
        for z in reversed(variations[i]):
            lower[i, abs(z)] = len(boundary)
            boundary.append(-z)
    finish[n] = len(boundary)
    boundary.append(n)

    matching = {}
    for t in range(1, n + 1):
        pos = start[t]
        backwards = t < n and p[t - 1] > p[t]
        for i in sorted(verticals[t], reverse=backwards):
            a, b = upper[i, t], lower[i, t]
            if boundary[a] < 0:
                a, b = b, a
            matching[pos] = a
            matching[a] = pos
            pos = b
        matching[pos] = finish[t]
        matching[finish[t]] = pos
    return boundary, matching, upper, lower, start, finish


def check(p):
    boundary, matching, *_ = neutral_slit(p)
    assert len(matching) == len(boundary)
    stack = []
    for j, z in enumerate(boundary):
        assert boundary[matching[j]] == -z
        if matching[j] > j:
            stack.append(j)
        else:
            assert stack.pop() == matching[j]
    assert not stack


if __name__ == "__main__":
    total = 0
    for n in range(1, 9):
        for p in permutations(range(n)):
            check(p)
            total += 1
    print(f"{total} complete planar neutral pairings verified")
