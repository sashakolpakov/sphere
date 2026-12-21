"""Check the two-dimensional turn quotient on signed packet systems."""

from collections import Counter, defaultdict
from random import Random

from verify_packet_corner_circuits import (
    eliminate,
    evaluate,
    families,
    local_templates,
    packet_relations,
)

rng = Random(96107)
stats = Counter()


def quotient(row, p):
    # Three coordinates per row, all oriented by the row traversal.
    ids = {i // 3 for i in row}
    out = {}
    for i in ids:
        for s in (0, 1):
            y = row.get(3 * i + s, 0) - row.get(3 * i + 2, 0)
            if p:
                y %= p
            if y:
                out[2 * i + s] = y
    return out


def rank(matrix, p):
    return len(eliminate(matrix, p)[0])


def check(packets, p, pure):
    exp, turns, ends, supports = local_templates(packets)
    relations, corners = packet_relations(exp, turns, ends, supports)
    # Arbitrarily oriented copies of each packet in both polarities.
    # For each support match opposite incidences independently.
    packets = [(a, s) for a in relations for s in (-1, 1)]
    A = len(packets)
    T = len(exp)
    edge = {}
    faces = []
    for f in exp:
        pos, neg = [], []
        for a, s in packets:
            if f in relations[a]:
                (pos if s * relations[a][f] == 1 else neg).append((a, s))
        assert len(pos) == len(neg)
        rng.shuffle(pos)
        for u, v in zip(pos, neg):
            edge[u, f] = edge[v, f] = len(faces)
            faces.append((f, u, v))
    assert len(faces) == 2 * A
    # Recover the circuits by following each of a packet's six slots.
    # Through the B paths travel in a fixed class, in matching signs.
    adj = defaultdict(list)
    for f, u, v in faces:
        for x in exp[f]:
            adj[u, x].append((v, x))
            adj[v, x].append((u, x))
    assert len(adj) == 6 * A and all(len(a) == 2 for a in adj.values())
    circuit = {}
    hA = 0
    for slot in adj:
        if slot not in circuit:
            todo = [slot]
            while todo:
                y = todo.pop()
                if y not in circuit:
                    circuit[y] = hA
                    todo.extend(adj[y])
            hA += 1
    raw_exp = {}
    for i, (f, u, v) in enumerate(faces):
        raw_exp[i] = {circuit[u, x]: s for x, s in exp[f].items()}
        assert raw_exp[i] == {circuit[v, x]: s for x, s in exp[f].items()}
        assert len(raw_exp[i]) == 3
    rA = rank(raw_exp, p)
    # Pure representatives use three private circuit names. Permit
    # both repeated and new supports among them.
    raw_exp = dict(raw_exp)
    for i in range(pure):
        f = rng.randrange(T + 1)
        if f == T:
            exp[T] = {10000 + 3 * T + t: rng.choice((-1, 1)) for t in range(3)}
            T += 1
        raw_exp[2 * A + i] = {hA + 3 * i + j: s for j, s in enumerate(exp[f].values())}
    h = hA + 3 * pure
    d0 = rank(raw_exp, p)
    d = rank(exp, p)
    assert d0 == rA + pure and d <= d0
    turn_id = {e: (f, j) for f in turns for j, e in enumerate(turns[f])}
    corner = {}
    raw = {}
    compressed = {}
    for u in packets:
        a, pol = u
        for k in range(4):
            r, c = {}, {}
            for e, sign in corners[a, k].items():
                f, j = turn_id[e]
                t = pol * sign * turns[f][e]
                assert t == pol * relations[a][f]
                r[3 * edge[u, f] + j] = c[3 * f + j] = t
                for x, s in ends[e]:
                    assert corner.setdefault((u, x, s), k) == k
            raw[u, k] = quotient(r, p)
            compressed[u, k] = quotient(c, p)
        assert not evaluate(compressed, {(u, k): 1 for k in range(4)}, p)
    assert len(corner) == 12 * A
    keep, ker = eliminate(raw, p)
    assert len(ker) == A + hA - rA
    # Check every null vector in the triangular basis on the actual
    # signed slots, including consistency across all repeated faces.
    for lam in ker.values():
        diffs = {}
        for u, k in lam:
            for e in corners[u[0], k]:
                for x, sgn in ends[e]:
                    val = lam.get((u, corner[u, x, 1]), 0) - lam.get(
                        (u, corner[u, x, -1]), 0
                    )
                    if p:
                        val %= p
                    if val:
                        assert diffs.setdefault(circuit[u, x], val) == val
        if diffs:
            for (u, x), i in circuit.items():
                val = lam.get((u, corner[u, x, 1]), 0) - lam.get(
                    (u, corner[u, x, -1]), 0
                )
                assert (val % p if p else val) == diffs.get(i, 0)
            for row in raw_exp.values():
                val = sum(a * diffs.get(x, 0) for x, a in row.items())
                assert (val % p if p else val) == 0
            stats["nonconstant null vectors"] += 1
    R = rank(compressed, p)
    z = rank(relations, p)
    assert R >= len(keep) - 2 * (2 * A + pure - T) == 2 * T - A - h + d0
    assert R <= 3 * z <= 3 * (T - d)
    assert 3 * d - T <= A + h - d0
    stats["systems"] += 1
    stats["raw rows"] += 2 * A + pure
    stats["kernel vectors"] += len(ker)
    stats["rank loss"] += len(keep) - R


if __name__ == "__main__":
    for p in (0, 2, 3, 5, 7):
        for family in families():
            for pure in (0, 5):
                check(family, p, pure)
    assert stats["nonconstant null vectors"] and stats["rank loss"]
    print(stats)
