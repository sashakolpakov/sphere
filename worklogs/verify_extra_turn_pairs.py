"""Check the tree with detached endpoints and both positive lists."""

from collections import Counter
from random import Random

from verify_cross_cycle_label_exchanges import reduced_group, s3_homs
from verify_residue_complements import cycles, from_cycles, inv, mul, prefix
from verify_three_active_roles import ids
from verify_two_roles_positive_lists import direct_defect, expand, rank, system


def prism(g, rng):
    # Two oppositely oriented g-cycles with a matching joining them.
    rot = []
    links = []
    partners = rng.sample(range(g), g)
    pairs = []
    for i in range(g):
        h = 3 * i
        rot.extend(((h, h + 1, h + 2), (h + 3 * g, h + 3 * g + 2, h + 3 * g + 1)))
        links.append((h + 1, h + 1 + 3 * g))
        for j in (0, 3 * g):
            links.append((h + 2 + j, 3 * ((i + 1) % g) + j))
        a = rng.randrange(3)
        for k in range(3):
            pairs.append((h + k, 3 * (partners[i] + g) + (k + a) % 3))
    return from_cycles(rot), from_cycles(links), from_cycles(pairs)


def detach(lam, p, mu, root=0):
    poles = cycles(lam)
    v = {i: j for j, row in enumerate(poles) for i in row}
    avail = {}
    for j, row in enumerate(poles):
        k = v[mu[row[0]]]
        avail[j] = (-2, -1) if j == root else (() if k == root else (min(j, k),))
    E = cycles(p)
    tree = set()
    matched = {}

    # Forest exchanges use paths between the two endpoints.
    def path(a, b):
        reached = {a: []}
        todo = [a]
        for x in todo:
            for pair in tree:
                s, t = map(v.get, pair)
                if t == x:
                    s, t = t, s
                if s == x and t not in reached:
                    reached[t] = reached[x] + [pair]
                    todo.append(t)
        return reached.get(b)

    for edge in E:
        todo = [edge]
        pred = {edge: None}
        for cur in todo:
            circuit = path(*map(v.get, cur))
            if circuit is None:
                move = None
                break
            nxt = {e: None for e in circuit}
            slots = {s for i in cur for s in avail[v[i]]}
            for s in slots:
                if s not in matched:
                    move = s
                    break
                nxt[matched[s]] = s
            else:
                for e, opt in nxt.items():
                    if e not in pred:
                        pred[e] = (cur, opt)
                        todo.append(e)
                continue
            break
        else:
            raise AssertionError("no augmentation")
        # Read a shortest augmentation backwards.
        while True:
            if move is None:
                tree.add(cur)
            else:
                matched[move] = cur
            if pred[cur] is None:
                break
            old = cur
            cur, move = pred[cur]
            if move is None:
                tree.remove(old)
    assert len(tree) == len(poles) - 1
    assert len(matched) == len(poles) // 2 + 1
    assert tree.isdisjoint(matched.values())
    assert path(*map(v.get, E[-1])) is not None
    det = {}
    for s, e in matched.items():
        slot = next(i for i in e if s in avail[v[i]])
        det.setdefault(v[slot], []).append(slot)
    return det


def lift(lam, p, mu):
    original = cycles(lam)
    g = len(original) // 2
    det = detach(lam, p, mu)
    q = []
    legs = list(p)
    mates = list(mu)
    for j, omit in det.items():
        a = original[j]
        if len(omit) == 2:
            assert j == 0
            q.extend((t,) for t in a)
            q.append(tuple(mu[t] for t in reversed(a)))
            continue
        t = omit[0]
        r = lam[t]
        s = lam[r]
        u = len(legs)
        v = u + 1
        legs.extend([v, u, v + 2, u + 2])
        mates.extend([u + 2, v + 2, u, v])
        q.extend([(r, u), (s, v), (t,), (mu[r], mu[t], v + 2), (mu[s], u + 2)])
    q = from_cycles(q)
    p, mu = tuple(legs), tuple(mates)
    y = mul(q, p)
    Q = mul(p, q, p)
    R = mul(mu, q, mu)
    P = mul(p, mu)
    assert len(cycles(y)) == 1 and prefix(Q, y) and prefix(R, y)
    assert mul(P, R) == mul(Q, P)
    assert mul(y, inv(Q), P) == mu
    assert Counter(map(len, cycles(Q))) == {1: g + 2, 2: 3 * (g - 1), 3: g}
    assert len(set(ids(q, R))) == 2 * g
    assert mul(inv(R), q) == lam + tuple(legs[len(lam) :])
    return y, Q, R, P


def four_poles(a, b):
    neighbors = [[1, 2, 3], [0, 3, 2], [0, 1, 3], [0, 2, 1]]
    lam = from_cycles([tuple(range(j, j + 3)) for j in range(0, 12, 3)])
    p = tuple(
        3 * w + neighbors[w].index(v) for v, row in enumerate(neighbors) for w in row
    )
    mu = from_cycles(
        [
            (3 * j + i, 3 * j + 3 + (r - i) % 3)
            for r, j in ((a, 0), (b, 2))
            for i in range(3)
        ]
    )
    return lam, p, mu


def test(lam, p, mu, rng):
    g = len(p) // 6
    assert len(cycles(mul(lam, p))) == g + 2 and mul(mu, lam, mu) == inv(lam)
    y, Q, R, P = lift(lam, p, mu)
    assert len(y) == 10 * g - 4
    # Recover without using the order of old slots.
    shift = cycles(y)[0]
    start = rng.randrange(len(y))
    shift = shift[start:] + shift[:start]
    a = inv(shift)

    def rename(h):
        return mul(a, h, shift)

    y1, Q1, R1, P1 = map(rename, (y, Q, R, P))
    turns = mul(y1, inv(Q1))
    mates = mul(turns, P1)
    pole = mul(turns, Q1, turns)
    split = mul(inv(R1), pole)
    keep = {i for c in cycles(split) if len(c) == 3 for i in c}
    assert keep == set(a[: len(lam)])
    for v, w in ((turns, p), (mates, mu), (split, lam)):
        assert all(v[a[i]] == a[j] for i, j in enumerate(w))
    # Inverse constraints on T must leave exactly the prescribed signed pole names.
    orbit = ids(R1, pole)
    assert len(set(orbit)) == 2 * g
    signed = {}
    for j, c in enumerate(cycles(lam)):
        h = orbit[a[c[0]]]
        k = orbit[mates[a[c[0]]]]
        assert h != k
        if h not in signed:
            signed[h] = 1 + len(signed) // 2
            signed[k] = -signed[h]
    lab = [signed[h] for h in orbit]
    assert all(lab[i] == lab[R1[i]] == -lab[mates[i]] for i in range(len(lab)))
    # Read the words before and after, preserving signs, cyclic order and multiplicity.
    old = [tuple(lab[a[i]] for i in c) for c in cycles(mul(p, mu))]
    for c in cycles(P1):
        if c[0] in keep:
            assert set(c) <= keep
        else:
            assert len(c) == 2 and lab[c[0]] == -lab[c[1]]

    def rotate(w):
        return min(w[j:] + w[:j] for j in range(len(w)))

    assert Counter(map(rotate, old)) == Counter(
        rotate(tuple(lab[i] for i in c)) for c in cycles(P1) if c[0] in keep
    )
    u, v, w, rows = system(P1, Q1)
    assert u == 5 * g - 1
    assert u - rank([r for _, _, r in rows]) == g - rank(
        [list(map(abs, r)) for r in old]
    )
    if g == 2:
        rel = [r for _, _, r in rows]
        assert direct_defect(expand(P1, Q1, y1)) == u - rank(rel)
        h = s3_homs(*reduced_group(g, old))
        assert h == s3_homs(*reduced_group(u, rel))
        return h


if __name__ == "__main__":
    rng = Random(1425)
    assert test(*four_poles(0, 1), rng) == 1
    assert test(*four_poles(1, 1), rng) == 4
    for g in (3, 4, 8, 12):
        for _ in range(4):
            test(*prism(g, rng), rng)
    print(
        "Checked the detached incidences, word signs, two full fibre ranks, S3 counts and inverse"
    )
