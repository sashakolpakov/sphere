"""Round-free recovery of forced squares with two independent readings."""

from collections import Counter
from random import Random

from verify_four_occurrence_square import prism12, ret, select_prefix, test
from verify_three_letter_square_root import c, mul, orbits, rank2


def transcript(p, t, seed, *, source=None, code=None):
    """Read J only while encoding. Replay from p,t and the transcript."""
    writing = source is not None
    out = []
    known = dict(seed)
    pending = {i for i, x in seed.items() if i < x}
    live = set(range(len(p)))
    parts = [list(w) for w in orbits(p)]

    def put(v=None):
        v = v if writing else next(code)
        out.append(v)
        return v

    def tell(i, j):
        for x, y in [(i, j), (j, i), (t[i], t[j]), (t[j], t[i])]:
            assert x != y and known.setdefault(x, y) == y
            if writing:
                assert source[x] == y
        if t[i] in live:
            pending.add(min(t[i], t[j]))
        live.difference_update((i, j))

    # Encode the initial noncrossing loops by parentheses.
    stacks = []
    for w in parts:
        stack = []
        for h, i in enumerate(w):
            if writing:
                j = source[i]
                token = 0 if j not in w else (1 if w.index(j) > h else 2)
            else:
                token = None
            tag = put(token)
            if tag == 1:
                stack.append(i)
            if tag == 2:
                tell(stack.pop(), i)
        assert not stack

    def split(w):
        for u, i in enumerate(w):
            if i not in live:
                v = w.index(known[i])
                assert u < v
                split(w[u + 1 : v])
                split(w[v + 1 :] + w[:u])
                return
        if w:
            stacks.append(w)

    for w in parts:
        split(w)
    merges = 0
    while pending:
        i = min(pending)
        pending.remove(i)
        if i not in live:
            continue
        j = known[i]

        def take(x):
            w = next(w for w in stacks if x in w)
            stacks.remove(w)
            u = w.index(x)
            return w[u + 1 :] + w[:u]

        a, b = take(i), take(j)
        merges += 1
        live.difference_update((i, j))
        while True:
            moves = []
            if writing:
                # These are exactly the new loops.
                for u, x in enumerate(a):
                    if source[x] in b:
                        v = b.index(source[x])
                        moves.extend(
                            [
                                (u + len(b) - 1 - v, 0, u, len(b) - 1 - v),
                                (v + len(a) - 1 - u, 1, v, len(a) - 1 - u),
                            ]
                        )
            move = put(min(moves)[1:] if moves else None)
            if move is None:
                break
            rev, l, r = move
            if rev:
                a, b = b, a
            tell(a[l], b[-r - 1])
            if l + r:
                stacks.append(b[len(b) - r :] + a[:l])
            a, b = a[l + 1 :], b[: -r - 1]
        if a or b:
            stacks.append(a + b)
    assert sorted(x for w in stacks for x in w) == sorted(live)
    assert set(known).isdisjoint(live)
    return out, known, merges


def index(parts):
    return {i: k for k, w in enumerate(parts) for i in w}


def simplerank(v, j):
    return (
        len({(v[i], v[x]) for i, x in enumerate(j) if v[i] < v[x]})
        - len(set(v.values()))
        + 1
    )


def closure(p, j, t, stats, picked=()):
    v = index(orbits(p))
    seed = {i: j[i] for w in picked for i in w}
    done = set(seed)
    for i, x in seed.items():
        a, b = v[i], v[x]
        v = {k: a if y == b else y for k, y in v.items()}
    rounds = 0
    while True:
        now = {i for i, x in enumerate(j) if i not in done and v[i] == v[x]}
        if not now:
            break
        rounds += 1
        done.update(now)
        for h in now:
            i = t[h]
            x = j[i]
            done.update((i, x))
            a, b = v[i], v[x]
            v = {k: (a if y == b else y) for k, y in v.items()}
    out, known, m = transcript(p, t, seed, source=j)
    assert transcript(p, t, seed, code=iter(out)) == (out, known, m)
    assert set(known) == done
    assert m == c(p) - len(set(v.values()))
    r = simplerank(v, j)
    # Verify the number of interchanged components on the two shores.
    part = index(orbits(p, t, tuple(seed.get(i, i) for i in range(len(j)))))
    kappa = len(set(part.values()))
    assert len(picked) + kappa >= len(orbits(p, t))
    assert all(part[i] == part[x] for i, x in known.items())
    ids = {}
    for i, x in enumerate(j):
        if i not in done:
            ids[i] = (v[i], v[x])
    comp = {k: k for k in set(ids.values())}
    for i, x in ids.items():
        a, b = comp[x], comp[ids[t[i]]]
        if a != b:
            comp = {k: a if y == b else y for k, y in comp.items()}
    pairs = {(comp[x], comp[x[::-1]]) for x in comp}
    z = sum(x < y for x, y in pairs)
    assert len({x for x, _ in pairs}) == len(pairs)
    assert kappa - 1 <= z <= r + kappa - 1
    stats["orbit checks"] += 1
    stats["maximum rounds"] = max(stats["maximum rounds"], rounds)
    return rounds, r


def restrict(p, w):
    loc = {x: i for i, x in enumerate(w)}
    return tuple(loc[p[x]] for x in w)


def check(p, j, t, stats):
    n = len(p)
    assert all(len(x) == 4 for x in orbits(j, t))
    assert all(a[b[i]] == i for a, b in [(j, j), (t, t)] for i in range(n))
    assert mul(j, t) == mul(t, j)
    sets = orbits(p, j)
    assert c(p) + c(mul(p, j)) == n // 2 + 2 * len(sets)
    var = index(orbits(j, t))
    words = [[var[i] + 1 for i in w] for w in orbits(mul(p, t))]
    null = rank2(n // 4, words)
    if not null:
        assert len(orbits(p, j, t)) == len(sets)
        for w in sets:
            a, b, h = (restrict(s, w) for s in [p, j, t])
            for u, v in ((a, h), (mul(a, b), mul(b, h))):
                assert c(u) + c(mul(u, v)) == len(w) // 2 + 2 * len(orbits(u, v))
                closure(u, b, v, stats)
                closure(u, b, v, stats, orbits(b, v)[::3])
    return null


def template(pi, B):
    d = len(pi)
    a = list(range(12 * d))
    for i in range(d):
        for x, y in [(i, 3 * d + (i + 1) % d)] + (
            [(4 * d + i, 10 * d + i)] if B[5 * d + pi[i]] == 11 * d + pi[i] else []
        ):
            a[x], a[y] = y, x
    p = ret(mul(B, tuple(a)), list(range(6 * d, 10 * d)))
    j = tuple((i + 2 * d) % (4 * d) for i in range(4 * d))
    rho = tuple(pi.index(i) for i in range(d))
    t = tuple(x * d + i for x in (1, 0, 3, 2) for i in (pi if x % 2 else rho))
    return p, j, t


def chain(d):
    w = [[] for i in range(d + 1)]
    for k in range(1, d + 1):
        for h, i in enumerate([0, k - 1, k - 1 if not k % 2 else 0, k]):
            w[i].append(4 * k - 4 + h)
    for i in range(1, d - 1, 2):
        w[i][1:] = w[i][1:][::-1]
    p = [0] * (4 * d)
    for l in w:
        for i, j in zip(l, l[1:] + l[:1], strict=True):
            p[i] = j
    return (
        tuple(p),
        tuple(i ^ 1 for i in range(4 * d)),
        tuple(i ^ 3 for i in range(4 * d)),
    )


def main():
    stats = Counter()
    rng = Random(36927)
    for d in [*range(1, 13), 31, 68]:
        p, j, t = chain(d)
        assert closure(p, j, t, stats) == (d, 0)
        assert (
            simplerank(index(orbits(p)), j)
            == simplerank(index(orbits(mul(p, j))), j)
            == (d - 1) // 2
        )
        assert not check(p, j, t, stats)
        for _ in range(3):
            w = rng.sample(range(4 * d), 4 * d)
            assert not check(*(restrict(q, w) for q in (p, j, t)), stats)
    for d in range(1, 10):
        for _ in range(55):
            pi = tuple(rng.sample(range(d), d))
            y, z, *_ = prism12(pi, 7)
            B = select_prefix(y, mul(z, y), rng)
            expected = rank2(d, [[abs(x) for x in w if x] for w in test(pi, B, 7)])
            assert check(*template(pi, B), stats) == expected
            stats["case 7 reductions"] += 1
    print(dict(stats))


if __name__ == "__main__":
    main()
