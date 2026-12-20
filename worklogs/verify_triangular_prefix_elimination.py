"""Check free elimination, complete turns and the anonymous gap decoder."""

from collections import Counter
from itertools import permutations


def cycles(p):
    seen = set()
    out = []
    for i in range(len(p)):
        if i in seen:
            continue
        row = []
        while i not in seen:
            row.append(i)
            seen.add(i)
            i = p[i]
        out.append(row)
    return out


def raw(m, start, i):
    n = len(m)
    return tuple(value for j in range(start, i) for value in (-1 - j % n, 1 + m[j % n]))


def empty(word, known):
    stack = []
    for x in word:
        if abs(x) - 1 in known:
            continue
        if stack and stack[-1] == -x:
            stack.pop()
        else:
            stack.append(x)
    return not stack


def eliminated(m, tau, freely):
    words = [raw(m, j, i) for i, j in enumerate(tau)]
    known = set()
    while True:
        added = False
        for i, word in enumerate(words):
            if i in known:
                continue
            if freely:
                ok = empty(word, known)
            else:
                ok = all(abs(x) - 1 in known for x in word)
            if ok:
                added = True
                known.add(i)
        if not added:
            return known


def shorten(m, tau):
    n = len(m)
    sites = [i for i, j in enumerate(m) if i != j]
    if not sites:
        return (), ()
    mu = tuple(sites.index(m[i]) for i in sites)
    start = []
    for i in sites:
        turn, j = divmod(tau[i], n)
        start.append(turn * len(sites) + sum(k < j for k in sites))
    return mu, tuple(start)


def schedule(n):
    # Rotate a minimum to zero and translate starts to minimum length zero.
    if n == 1:
        yield (0,)
        return
    for row in schedule(n - 1):
        for i in range(row[-1], n):
            yield row + (i,)


def encode(m, tau):
    n = len(m)
    gaps = tuple(m[i - 1] for i in range(n))
    lists = [[] for _ in range(n)]
    for i, a in enumerate(tau):
        turn, gap = divmod(a, n)
        lists[gap].append(i - turn * n)
    for i, row in enumerate(lists):
        lists[i] = [x % n for x in sorted(row, reverse=True)]
    beta = [None] * n
    for loop in cycles(gaps):
        markers = [i for j in loop for i in lists[j]]
        assert markers
        for i, v in enumerate(markers):
            beta[markers[i - 1]] = v
    numerical = (
        len(cycles(m)) + len(cycles(beta)) + len(cycles([m[i] for i in beta])) == n + 2
    )

    # Rename both sets independently, using distinct alphabets.
    markers = {i: -1 - m[(i + 2) % n] for i in range(n)}
    slots = {i: n + beta[(n - i) % n] for i in range(n)}
    owners = {markers[i]: markers[m[i]] for i in range(n)}
    h = {slots[i]: slots[gaps[i]] for i in range(n)}
    data = {slots[i]: [markers[j] for j in lists[i]] for i in range(n)}
    delta = {
        markers[i]: tau[(i + 1) % n] + (n if i == n - 1 else 0) - tau[i]
        for i in range(n)
    }
    roots = {markers[i] for i, j in enumerate(tau) if i == j}
    return (owners, h, data, delta, roots), markers, slots, numerical


def decode(m, h, lists, delta, roots):
    hold = {i: gap for gap, row in lists.items() for i in row}
    pred = {j: i for i, j in h.items()}
    at = {i: hold[i] for i in roots}
    steps = set()
    while True:
        arrows = {gap: pred[at[m[i]]] for i, gap in at.items() if m[i] in at}
        if len(arrows) == len(h):
            return at, arrows, steps
        old = len(at)
        for i, gap in list(at.items()):
            if gap not in arrows:
                continue
            loc = hold[i]
            for _ in range(delta[i]):
                if loc not in arrows:
                    break
                loc = arrows[loc]
            else:
                if delta[i]:
                    nxt = lists[loc][-1]
                else:
                    offset = lists[loc].index(i)
                    assert offset
                    nxt = lists[loc][offset - 1]
                if nxt not in at:
                    steps.add(delta[i])
                assert at.setdefault(nxt, arrows[gap]) == arrows[gap]
        assert len(at) > old


def check(m, tau, counts):
    n = len(m)
    counts["inputs"] += 1
    free = len(eliminated(m, tau, True)) == n
    if any(i == j for i, j in enumerate(m)):
        mu, short = shorten(m, tau)
        assert free == (len(eliminated(mu, short, True)) == len(mu))
        if not free or not mu:
            return
        assert encode(mu, short)[-1] == encode(m, tau)[-1]
        counts["fixed-site suppressions"] += 1
        return
    if not free:
        return
    record, markers, slots, numerical = encode(m, tau)
    if numerical:
        counts["plane passes"] += 1
    if all(i > a for i, a in enumerate(tau)):
        assert empty(raw(m, 0, n), set())
        assert all(i - tau[i] >= n for i in range(n) if empty(raw(m, tau[i], i), set()))
        counts["full-period cancellations"] += 1
        return
    assert len(eliminated(m, tau, False)) == n
    at, arrows, steps = decode(*record)
    for i in range(n):
        assert at[markers[i]] == slots[i]
        assert arrows[slots[i]] == slots[(i + 1) % n]
    counts["literal decodes"] += 1
    if 0 in steps:
        counts["tie steps used"] += 1
    if any(j >= 2 for j in steps):
        counts["jumps used"] += 1


def main():
    counts = Counter()
    for n in range(1, 6):
        for base in schedule(n):
            for d in range(2 * n + 1):
                starts = tuple(i - d for i in base)
                for m in permutations(range(n)):
                    # Reintroduce wrapped ties and a noncanonical origin.
                    shift = (d + sum(i == j for i, j in enumerate(m))) % n
                    tau = tuple(
                        starts[(i + shift) % n] + n * ((i + shift) // n) - shift
                        for i in range(n)
                    )
                    check(m, tau, counts)
    # A short first free step in the absence of empty windows.
    # All the other letters on the complementary interval stay blocked.
    m = (2, 0, 1, 4, 3)
    tau = (-2, -2, -2, -1, -1)
    assert empty(raw(m, tau[0], 0), set())
    assert eliminated(m, tau, True).isdisjoint({1, 2})
    for n in (6, 9, 13):
        check(
            tuple((i + 1) % n for i in range(n)),
            tuple(i - 9 * n for i in range(n)),
            counts,
        )
    assert all(
        counts[k] for k in ("tie steps used", "jumps used", "full-period cancellations")
    )
    print(dict(counts))


if __name__ == "__main__":
    main()
