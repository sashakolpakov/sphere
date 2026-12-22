"""Check the six-layer formulas on free words, rotations and split components."""

from collections import defaultdict
from itertools import permutations, product
from random import Random

from verify_prism_windows import indices, nullity, spanning_tree
from verify_three_letter_square_root import c, inv, mul, orbits, reverse


def reduced(*words):
    out = []
    for w in words:
        for x in w:
            if out and out[-1] == -x:
                out.pop()
            else:
                out.append(x)
    return tuple(out)


def data(f):
    # P0=0, Pi=i, Ri=t+i. Input f uses zero-based names.
    t = len(f)
    n = 2 * t + 1
    ident = tuple(range(n))
    q = tuple(range(1, t + 1)) + (0,) + ident[t + 1 :]
    s = (0,) + ident[t + 1 :] + ident[1 : t + 1]
    r = (0,) + tuple(t + 1 + i for i in f) + tuple(i + 1 for i in inv(f))
    m, b, d = mul(q, s), mul(q, r), mul(s, r)
    assert c(m) == c(b) == 1 and c(d) == 1 + 2 * c(f)

    def level(p, k):
        return tuple(n + j for j in p) + k

    mask = d + tuple(n + i for i in ident)
    sig = (
        level(m, inv(m)),
        level(ident, inv(m)),
        level(ident, ident),
        level(b, ident),
        level(q, inv(q)),
        mul(level(q, inv(q)), inv(mask)),
    )
    lam = [tuple(range(2 * n))]
    for p in sig:
        lam.append(mul(lam[-1], p))
    assert lam[6] == lam[0] and lam[4] == mask
    assert lam[3] == sig[1]
    for a, z in zip(sig, sig[1:] + sig[:1]):
        assert c(a) + c(z) + c(mul(a, z)) == 2 * n + 2 * len(orbits(a, z))

    # Independent free letters other than the chosen orbit representatives.
    roots = {min(a) for a in orbits(f)}
    u = [()] + [() if i in roots else (i + 1,) for i in range(t)]
    U = list(map(reverse, u + u[1:]))
    V = [()] * (t + 1) + [
        reduced(u[1 + i], reverse(u[1 + j])) for i, j in enumerate(inv(f))
    ]
    U = U + [U[j] for j in inv(m)]
    V = V + V
    labels = {}
    for j in range(2 * n):
        row = (
            ((), (), reverse(V[j]), reverse(V[j]), U[j], U[j]),
            ((),) * 4 + tuple(reduced(reverse(U[j]), U[lam[i][j]]) for i in (4, 5)),
            ((), ()) + (V[inv(lam[2])[j]],) * 2 + (reverse(U[j]),) * 2,
        )
        for role, values in zip("abc", row):
            for level_no, value in enumerate(values):
                labels[role, level_no, j] = value
    return n, d, lam, labels


def recover(u, v, marks, start):
    # Letter rotations u and word rotations v after random relabelling.
    ab = [i for i, (r, _, _) in enumerate(marks) if r == "a"]
    turn = indices(orbits(u, mul(inv(v), u, v)))
    names = {turn[i] for i in ab}
    order = {x: i for i, x in enumerate(sorted(names))}
    sheet = {i: order[turn[i]] for i in ab}
    letters = indices(orbits(u))
    slots = {(letters[i], s): v[i] for i, (r, _, s) in enumerate(marks) if r == "c"}
    sig = [[None] * len(names) for _ in range(6)]
    for i in ab:
        _, layer, slot = marks[i]
        if layer != 2 and slot == 1:
            a = slots[letters[v[v[i]]], 0]
            sig[layer][sheet[i]] = sheet[a]
    M, A, _, B, Q, _ = map(tuple, sig)
    p0 = sheet[start]
    x = [p0]
    while M[A[x[-1]]] != p0:
        x.append(M[A[x[-1]]])
    assert len(x) * 2 == len(names)
    convert = {A[j]: j for j in x}
    slots_q = [p0]
    while convert[Q[slots_q[-1]]] != p0:
        slots_q.append(convert[Q[slots_q[-1]]])
    qinv = dict(zip(slots_q, slots_q[-1:] + slots_q[:-1]))

    def comp(p, i):
        z = convert[p[i]]
        return qinv.get(z, z)

    rnames = [comp(M, j) for j in slots_q[1:]]
    return tuple(rnames.index(comp(B, j)) for j in slots_q[1:])


def check(f, split, rng):
    t = len(f)
    n, d, lam, labels = data(f)
    occurrence = defaultdict(dict)
    words = []
    for i, j, s in product(range(6), range(2 * n), range(3)):
        if split and i == 2 and s == int(j >= n):
            continue
        a = ("a", i, j)
        y = ("b", (i + s) % 6, j)
        z = ("c", i, lam[(i + s) % 6][j])
        words.append((a, y, z))
        assert not reduced(labels[a], labels[y], labels[z])
        for pos, key in enumerate(words[-1]):
            occurrence[key][s] = 3 * (len(words) - 1) + pos
    size = 3 * len(words)
    assert size == (102 if split else 108) * n
    assert occurrence.keys() == labels.keys()
    u = [None] * size
    v = [j + (1 if j % 3 != 2 else -2) for j in range(size)]
    marks = [None] * size
    for (a, i, _), mapping in occurrence.items():
        seq = [mapping[k] for k in sorted(mapping, reverse=i % 2 == 1)]
        for x, y in zip(seq, seq[1:] + seq[:1]):
            u[x] = y
        for slot, x in mapping.items():
            marks[x] = (a, i, slot)
    assert len(orbits(u, v)) == 1
    w = mul(inv(v), u, v)
    parts = orbits(u, w)
    comp = indices(parts)
    assert len(parts) == 4 * n + 6 + 3 * c(f) + (n - 1) * int(split)
    assert 2 * c(u) + c(mul(inv(u), w)) == size + 2 * len(parts)
    if split:
        groups = []
        for j in range(n):
            a = occurrence["a", 2, j][1]
            b = occurrence["a", 2, n + j][0]
            x = occurrence["c", 2, n + j][0]
            y = occurrence["c", 2, d[j]][2]
            assert comp[v[v[a]]] == comp[v[v[b]]] == comp[x] == comp[y]
            groups.append(comp[x])
        assert len(set(groups)) == n

    # Apply a different free coordinate at every turn component.
    letter_ids = {k: j for j, k in enumerate(occurrence)}
    edges = {}
    for key, mapping in occurrence.items():
        pairs = {(comp[v[v[i]]], comp[i]) for i in mapping.values()}
        assert len(pairs) == 1
        edges[key] = pairs.pop()
    tree = spanning_tree(edges, rng)
    values = {}
    for key, (a, b) in edges.items():
        values[key] = reduced((-t - 1 - a,), labels[key], (t + 1 + b,))
    assert all(not reduced(*(values[k] for k in row)) for row in words)
    matrix = [[letter_ids[k] for k in row] for row in words]
    matrix.extend([letter_ids[k]] for k in tree)
    assert nullity(len(labels), matrix) == t - c(f)

    shuffle = tuple(rng.sample(range(size), size))
    start = shuffle[occurrence["a", 0, 0][0]]
    decoded = recover(
        mul(shuffle, u, inv(shuffle)),
        mul(shuffle, v, inv(shuffle)),
        [marks[i] for i in inv(shuffle)],
        start,
    )
    assert decoded == f

    if not split and all(abs(j - i) <= 1 for i, j in enumerate(f)):
        path = [("b", 0, j) for j in range(n)] + [("b", 2, j) for j in range(1, n)]
        extra = [("b", 4, i + 1) for i, j in enumerate(f) if j > i]
        root = {z for k in path for z in edges[k]}
        assert len(root) == 2 * n
        assert all(not labels[k] for k in path)
        assert {abs(labels[k][0]) for k in extra} == {
            j + 1 for i, j in enumerate(f) if j > i
        }
        assert all(len(labels[k]) == 1 for k in extra)
        cut = {
            key: tuple(-1 if i in root else i for i in pair)
            for key, pair in edges.items()
        }
        pins = path + extra + spanning_tree(cut, rng)
        assert len(set(pins)) == len(pins) == len(parts) - 1 + t - c(f)
        for key in pins:
            _, i, _ = key
            x = occurrence[key][2 if i % 2 == 0 else 0]
            y = len(v)
            u.append(u[x])
            u[x] = y
            v.append(y)
        w = mul(inv(v), u, v)
        assert len(orbits(u, w)) == 1
        assert 2 * c(u) + c(mul(inv(u), w)) == len(v) + 2
        assert (
            nullity(len(labels), matrix[: len(words)] + [[letter_ids[k]] for k in pins])
            == 0
        )


def main():
    rng = Random(91057)
    samples = [f for t in range(1, 5) for f in permutations(range(t))]
    for t in (9, 13, 18):
        samples.append(tuple(rng.sample(range(t), t)))
    for f in samples:
        for split in (False, True):
            check(f, split, rng)
    print(f"Checked {len(samples)} permutations before and after splitting.")


if __name__ == "__main__":
    main()
