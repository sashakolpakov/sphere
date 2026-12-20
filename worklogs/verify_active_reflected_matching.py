"""Reflected matching transfer, including the test after bypassing pinned uses."""

from random import Random

from verify_compressed_transposition_words import history
from verify_fixed_noncrossing_mother import (
    canonical,
    eliminate,
    relations,
    step,
)
from verify_fixed_noncrossing_mother import cycles as orbit_count
from verify_shift_four_plane_pairs import compose, count, cycles, pairing


def pairs(d):
    return [(i, j) for i, j in enumerate(d) if i < j]


def first(p, subset):
    def nxt(i):
        j = p[i]
        while j not in subset:
            j = p[j]
        return j

    return {i: nxt(i) for i in subset}


def lift(d):
    n = 2 * len(d)
    r = list(reversed(range(n)))
    q = list(range(1, n)) + [0]
    tau = list(range(n))
    active = set()
    for i, j in pairs(d):
        active.update([i, j, r[i], r[j]])
        order = first(compose(q, tau), active)
        assert orbit_count(order) == 1
        possible = []
        for v in (j, r[j]):
            a = tau.copy()
            a[i] = v
            a[v] = i
            a[r[i]] = r[v]
            a[r[v]] = r[i]
            if orbit_count(first(compose(q, a), active)) == 1:
                possible.append(a)
        assert len(possible) == 1
        tau = possible[0]
    return q, r, tau


def schedule(q, r, tau):
    n = len(q)
    pos = dict(enumerate(q))
    labels = {}
    for i in range(n):
        if i not in labels:
            k = len(labels) // 4 + 1
            labels[i] = labels[r[tau[i]]] = k
            labels[tau[i]] = labels[r[i]] = -k
    order = []
    kept = []

    def retire(i):
        j = tau[i]
        order.append(tuple(sorted((i, j))))
        pos[i], pos[j] = pos[j], pos[i]
        new = first(pos, set(pos) - {i, j})
        pos.clear()
        pos.update(new)

    def save(seq):
        assert seq and all(pos[i] == j for i, j in zip(seq, seq[1:] + seq[:1]))
        kept.append((len(order), seq))

    while pos:
        assert orbit_count(pos) == 1
        assert orbit_count({i: pos[tau[i]] for i in pos}) == 1
        u = min(i for i in pos if pos[r[i]] == i)
        vs = [u]
        while pos[vs[-1]] != u:
            vs.append(pos[vs[-1]])
        h = vs[: len(vs) // 2]
        assert vs == h + [r[i] for i in reversed(h)]
        cross = [i for i in h if tau[i] not in h]
        if cross:
            a = cross[0]
            j = vs.index(tau[a])
            i = vs.index(a)
            retire(a)
            save(min(vs[i + 1 : j], vs[j + 1 :] + vs[:i], key=len))
            retire(r[a])
        else:
            i, j, k, l = next(
                (i, j, h.index(tau[a]), h.index(tau[b]))
                for i, a in enumerate(h)
                for j, b in enumerate(h)
                if i < j < h.index(tau[a]) < h.index(tau[b])
            )
            retire(h[i])
            save(h[i + 1 : k])
            retire(h[j])
            retire(r[h[j]])
            save([r[z] for z in reversed(h[j + 1 : l])])
            retire(r[h[i]])
    assert eliminate([[labels[i] for i in row] for _, row in kept], n // 4)
    return order, kept


def verify(q, r, tau, order, kept):
    n = len(q)
    s = compose(q, tau)
    assert count(s) == 1
    p0 = compose(tau, r)
    states = history(tau, order)
    assert states[-1] == list(range(n))
    # Each site has three successive partners, and each switch in either
    # disjoint batch joins two consecutive layers at both names.
    ps = [p0, tau, states[-1]]
    rt = {}
    mt = {}
    turn = {}
    top = {}
    sign = {}
    registers = {}
    for t, p in enumerate(ps):
        for i, j in enumerate(p):
            a = t * n + i + 1
            top[a] = []
            top[-a] = []
            registers[t, 2 * i] = a
            registers[t, 2 * j + 1] = -a
            for k in (["L"] if t else []) + (["R"] if t < 2 else []):
                step(mt, (a, k), (-a, k))
        if t:
            for i in range(2 * n):
                step(turn, (registers[t - 1, i], "R"), (registers[t, i], "L"))
    expected = []
    for t, changes in enumerate([pairs(r), order]):
        for i, j in changes:
            expected.append(
                [
                    t * n + i + 1,
                    -((t + 1) * n + j + 1),
                    t * n + j + 1,
                    -((t + 1) * n + i + 1),
                ]
            )
    idx = 0

    def row(vals):
        nonlocal idx
        idx += 1
        expected.append(vals)
        for x, y in zip(vals, vals[1:] + vals[:1]):
            step(mt, (x, "T", idx), (-x, "B", idx))
            top[x].append(idx)
            step(turn, (-x, "B", idx), (y, "T", idx))

    for t, p in enumerate(ps[:2]):
        for a in cycles(p):
            row([-(t * n + i + 1) for i in reversed(a)])
        for a in cycles(compose(s, p)):
            row([t * n + i + 1 for i in a])
    removed = []
    slack = 0
    for time, seq in kept:
        p = states[time]
        full = next(f for f in cycles(compose(s, p)) if seq[0] in f)
        active = [i for i in full if p[i] != i]
        assert canonical([i + 1 for i in seq]) == canonical([i + 1 for i in active])
        vals = [(1 if p[i] != i else 2) * n + i + 1 for i in full]
        row(vals)
        for x in vals:
            if x > 2 * n:
                removed.append((x, idx))
                slack += 1
        expected[-1] = [x for x in vals if x <= 2 * n]
    for i in range(n):
        row([-(2 * n + i + 1)])
    for x, uses in top.items():
        t = (abs(x) - 1) // n
        slots = (
            ([(x, "L")] if t else [])
            + [(x, "T", z) for z in uses]
            + ([(x, "R")] if t < 2 else [])
            + [(x, "B", z) for z in reversed(top[-x])]
        )
        rt.update(zip(slots, slots[1:] + slots[:1]))
        sign.update(dict.fromkeys(slots, x))

    def check():
        assert len(rt) == len(mt) == len(turn)
        assert all(mt[rt[mt[rt[i]]]] == i for i in rt)
        assert (
            orbit_count(rt)
            + orbit_count(turn)
            + orbit_count({i: rt[turn[i]] for i in rt})
            == len(rt) + 2
        )

    check()
    for x, z in reversed(removed):
        a, b = (x, "T", z), (-x, "B", z)
        assert mt[a] == b
        assert rt[turn[rt[a]]] == b
        left = turn.pop(a)
        right = turn.pop(b)
        turn[left] = right
        turn[right] = left
        for j in (a, b):
            pred = next(i for i in rt if rt[i] == j)
            rt[pred] = rt.pop(j)
            del mt[j]
    check()
    assert len(mt) == 2 * (9 * n + sum(len(seq) for _, seq in kept))
    assert sorted(map(canonical, relations(mt, turn, sign))) == sorted(
        map(canonical, expected)
    )
    return slack


def main():
    rng = Random(12)
    extra = 0
    for m in (1, 2, 3, 4, 6, 9, 13):
        for _ in range(6):
            q, r, tau = lift(pairing(m, rng))
            order, kept = schedule(q, r, tau)
            extra += verify(q, r, tau, order, kept)
    assert extra
    print(
        f"Verified lifts, group elimination, both rotation tests and removal of {extra} inactive letters."
    )


if __name__ == "__main__":
    main()
