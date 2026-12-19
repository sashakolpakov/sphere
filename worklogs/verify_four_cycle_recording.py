"""Two independent partitions, recoverable from a single selected site."""

from random import Random

from verify_common_cycle_reorder import read, star, vertices
from verify_connected_site_recorder import record
from verify_five_directed_returns import orbits, parts
from verify_splice_mother import dual
from verify_uniform_eight_cycle import inv, mul


def add(h, s, rng):
    n = len(h[0])
    for _ in range(2):
        a, x, _ = h
        p, q = read(a, s), read(mul(a, x), s)
        for c in parts(p, q):
            h = record(h, [s[i] for i in c], rng)
        h = dual(h)
    assert len(h[0]) == n + 8 * len(s)
    return h


def remove(h, start):
    a, x, y = h
    back = inv(a)
    owner = {s: min(c) for c in parts(x, y) for s in c}
    red, blue = set(), {owner[back[start]]}
    while True:
        old = len(red) + len(blue)
        for i, j in enumerate(a):
            v, w = owner[i], owner[j]
            if v == w:
                continue
            if w in blue:
                red.add(v)
            if v in red:
                blue.add(w)
        if old == len(red) + len(blue):
            break
    assert not red & blue
    s = {j for i, j in enumerate(a) if owner[i] in blue and owner[j] not in blue}
    keep = {i for i in owner if owner[i] not in red | blue}

    def reduce_to(p, S):
        result = {}
        for i in S:
            j = p[i]
            while j not in S:
                j = p[j]
            result[i] = j
        return result

    u = reduce_to(a, {i for i in owner if owner[i] not in blue})
    d = reduce_to({i: u[y[i]] for i in u}, keep)
    return s, {i: (d[y[i]], x[i], y[i]) for i in keep}


def main():
    rng = Random(8463)
    for k in range(3, 9):
        h = star(k)
        history = []
        root = 0
        for n in [2, 4, 2, 4]:
            fs = [orbits(g) for g in vertices(h)]
            s = {root}
            while len(s) < n:
                options = [
                    i
                    for i in range(len(h[0]))
                    if i not in s and any(f[i] == f[v] for v in s for f in fs)
                ]
                s.add(rng.choice(options))
            history.append((h, s))
            h = add(h, sorted(s), rng)
            root = rng.choice(sorted(s))
        for old, s in reversed(history):
            labels = rng.sample(range(len(h[0])), len(h[0]))
            labelled = tuple(mul(labels, p, inv(labels)) for p in h)
            for start in s:
                choices, data = remove(labelled, labels[start])
                assert choices == {labels[i] for i in s}
                assert data == {
                    labels[i]: tuple(labels[g[i]] for g in old)
                    for i in range(len(old[0]))
                }
            h = old
    print("Four-return selections, signed intervals and unlabelled inverse checked")


if __name__ == "__main__":
    main()
