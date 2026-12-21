"""Check the lift of packet dependencies to individual ordered corner circuits."""

from collections import Counter, defaultdict
from fractions import Fraction
from itertools import combinations, product
from random import Random

rng = Random(53041)
stats = Counter()


def plus(u, v, c, p):
    for i, x in v.items():
        val = u.get(i, 0) + c * x
        if p:
            val %= p
        if val:
            u[i] = val
        elif i in u:
            del u[i]


def inv(a, p):
    return pow(a, -1, p) if p else Fraction(1, a)


def eliminate(matrix, p):
    """Original rows only. For a dependent row give a minimal dependence."""
    pivot, keep, dep = {}, [], {}
    for j, row in matrix.items():
        t, coef = row.copy(), {j: 1}
        while t:
            i = min(t)
            if i not in pivot:
                pivot[i] = t, coef
                keep.append(j)
                break
            v, w = pivot[i]
            c = -t[i] * inv(v[i], p)
            plus(t, v, c, p)
            plus(coef, w, c, p)
        else:
            dep[j] = coef
    return keep, dep


def evaluate(table, coeff, p):
    s = {}
    for j, c in coeff.items():
        plus(s, table[j], c, p)
    return s


def parts(edges):
    g = defaultdict(set)
    for x, y in edges:
        g[x].add(y)
        g[y].add(x)
    seen = set()
    k = 0
    for x in g:
        if x in seen:
            continue
        k += 1
        todo = [x]
        seen.add(x)
        while todo:
            for y in g[todo.pop()] - seen:
                todo.append(y)
                seen.add(y)
    return k


def arbitrary_direction():
    return rng.choice([-1, 1])


def local_templates(packets):
    """Forget all original names after deriving the turn vectors."""
    faces = sorted({tuple(sorted(f)) for a in packets for f in combinations(a, 3)})
    labels = sorted({e for f in faces for e in combinations(f, 2)})
    assert max(Counter(e for f in faces for e in combinations(f, 2)).values()) <= 5
    num = list(range(len(labels)))
    rng.shuffle(num)
    arrow = {e: (i, arbitrary_direction()) for e, i in zip(labels, num)}
    face_id = list(range(len(faces)))
    rng.shuffle(face_id)
    fid = dict(zip(faces, face_id))
    exponent, turns, endpoints = {}, {}, {}
    for a, b, c in faces:
        f = fid[a, b, c]
        w = [a, b, c]
        rng.shuffle(w)
        word = []
        for i, j in zip(w, w[1:] + w[:1]):
            u, s = arrow[tuple(sorted((i, j)))]
            word.append((u, s if i < j else -s))
        exponent[f] = dict(word)
        tv = {}
        for k, (x, s) in enumerate(word):
            y, t = word[(k + 1) % 3]
            e = len(endpoints)
            u, v = (x, s), (y, -t)
            sign = arbitrary_direction()
            endpoints[e] = (u, v) if sign == 1 else (v, u)
            tv[e] = sign
        turns[f] = tv
    packets = list(packets)
    rng.shuffle(packets)
    support = []
    for a in packets:
        fs = [fid[tuple(sorted(f))] for f in combinations(a, 3)]
        rng.shuffle(fs)
        support.append(fs)
    return exponent, turns, endpoints, support


def packet_relations(exp, turns, endpoints, supports):
    """Use only the signed rows, compressed turns and four supports per packet."""
    relations, corners = {}, {}
    for j, faces in enumerate(supports):
        # Derive coefficients by cancellation at each abstract slot.
        coeff = {faces[0]: arbitrary_direction()}
        for f in faces[1:]:
            (x,) = exp[f].keys() & exp[faces[0]].keys()
            coeff[f] = -coeff[faces[0]] * exp[faces[0]][x] * exp[f][x]
        assert not evaluate(exp, coeff, 0)
        relations[j] = coeff
        flow = evaluate(turns, coeff, 0)
        assert len(flow) == 12
        outgoing = {}
        for i, a in flow.items():
            u, v = endpoints[i]
            if a == -1:
                u, v = v, u
            assert u not in outgoing
            outgoing[u] = i, v
        k = 0
        while outgoing:
            x = x0 = next(iter(outgoing))
            part = {}
            while x in outgoing:
                i, x = outgoing.pop(x)
                part[i] = flow[i]
            assert x == x0 and len(part) == 3
            corners[j, k] = part
            k += 1
        assert k == 4
        for s, t in combinations(range(4), 2):
            a, b = ({v for i in corners[j, k] for v in endpoints[i]} for k in (s, t))
            assert len({(x, -d) for x, d in a} & b) == 1
    return relations, corners


def check_circuit(circuit, discard, basis, corners, ends, p):
    assert not evaluate(corners, circuit, p)
    assert sum(k[0] == discard for k in circuit) == 1
    assert all(k[0] in basis or k[0] == discard for k in circuit)
    cnt = Counter(i for k in circuit for i in corners[k])
    assert min(cnt.values()) >= 2
    adjacency = [ends[i] for i in cnt]
    assert parts(adjacency) == 1
    degrees = Counter(v for e in adjacency for v in e)
    assert max(degrees.values()) <= 5
    v, e, f = len(degrees), len(cnt), len(circuit)
    assert 2 * e <= 3 * f and f - 1 <= e - v + 1
    assert 3 * v - 6 <= e and v <= 12
    stats["corner circuits"] += 1
    stats["largest pole support"] = max(stats["largest pole support"], v)


def check(packets, p):
    exp, turns, endpoints, supports = local_templates(packets)
    equations, corners = packet_relations(exp, turns, endpoints, supports)
    basis, discarded = eliminate(equations, p)
    assert discarded
    assert len(exp) - len(eliminate(exp, p)[0]) >= len(basis)
    for j, coef in discarded.items():
        assert coef[j] == 1 and not evaluate(equations, coef, p)
        full = {(i, s): v for i, v in coef.items() for s in range(4)}
        assert not evaluate(corners, full, p)
        # Minimize separately, initially allowing all three other discarded
        # corners, in fact putting them FIRST in the independent term order.
        for s in range(4):
            target = j, s
            others = sorted((k for k in full if k != target), key=lambda k: k[0] != j)
            sub = {k: corners[k] for k in others + [target]}
            _, deps = eliminate(sub, p)
            check_circuit(deps[target], j, basis, corners, endpoints, p)
    rank = len(eliminate(corners, p)[0])
    assert rank == len(
        eliminate({k: r for k, r in corners.items() if k[0] in basis}, p)[0]
    )
    assert rank <= 4 * len(basis)
    stats["runs"] += 1
    stats["discarded packets"] += len(discarded)


def double_ring():
    # Twenty triples on two five-element rings and two extra names.
    faces = []
    for i in range(5):
        j = (i + 1) % 5
        faces.extend([(10, i, j), (11, 5 + i, 5 + j), (i, j, 5 + i), (j, 5 + i, 5 + j)])
    return [(*f, x) for f in faces for x in (12, 13)]


def families():
    yield list(combinations(range(5), 4))
    yield list(product(*(range(2 * i, 2 * i + 2) for i in range(4))))
    yield double_ring()
    # Repeated packets, then distinct dependencies sharing a packet.
    base = list(combinations(range(5), 4))
    yield base + base + base[:2]
    yield [*base, *[(*f, 5) for f in combinations(range(4), 3)]]
    yield [*base, *[(*f, x) for f in combinations(range(4), 3) for x in (5, 6)]]


if __name__ == "__main__":
    for p in (0, 2, 3, 5, 7):
        for family in families():
            for _ in range(3):
                check(family, p)
    assert stats["largest pole support"] == 12
    print(stats)
