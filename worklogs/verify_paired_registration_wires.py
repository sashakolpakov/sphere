"""Verify signed wires, including the tree wires and the unlabelled inverse."""

from itertools import product
from random import Random

from verify_alternating_transport_products import connectivity, many
from verify_batched_rotation_faces import UnionFind
from verify_residue_complements import cycles, from_cycles, inv, length
from verify_six_tree_batches import summary

PORTS = ((0, 7), (1, 4), (2, 6), (3, 5))
ROT = ((0, 1), (2, 4, 3), (5, 7, 6))
LEFT = {
    (0, 1): ((0, 2, 4), (1, 5, 3, 6), (7,)),
    (0, 2): ((0, 2), (1, 5, 3, 4, 6), (7,)),
    (0, 3): ((0, 5), (1, 2, 7, 6, 4), (3,)),
    (1, 2): ((0, 5, 4, 3, 7), (1, 2), (6,)),
    (1, 3): ((0, 2, 6, 7, 3), (1, 5), (4,)),
    (2, 3): ((0, 5, 4, 7), (1, 2, 3), (6,)),
}


def types(wires):
    return [
        tuple(sorted(r[0] % 8 for r, _ in wires if r[0] // 8 == i))
        for i in range(len(wires) // 2)
    ]


def paired(f, g, order, eps, delta):
    wires = []
    for i, target in enumerate(f):
        red = (8 * i, 8 * i + 7)
        sign = eps[i]
        for j in order:
            if g[j] == target:
                blue = (8 * j + 3, 8 * j + 5)
                wires.append((red, blue[:: sign * delta[j]]))
                red = (8 * j + 2, 8 * j + 6)
                sign = delta[j]
        blue = (8 * target + 1, 8 * target + 4)
        wires.append((red, blue[::sign]))
    return sorted(wires)


def build(wires, rng):
    n = len(wires) // 2
    left, right, pi, sigma, pairs, tracks = [], [], [], [], [], []
    for i, kind in enumerate(types(wires)):
        left.extend(tuple(8 * i + x for x in c) for c in LEFT[kind])
        pi.extend(tuple(8 * i + x for x in c) for c in ROT)
    rot = from_cycles(pi)
    uf = UnionFind(n)
    d = 8 * n
    for red, blue in rng.sample(wires, len(wires)):
        pairs.extend((red, blue))
        tracks.extend(zip(red, blue, strict=True))
        if uf.join(red[0] // 8, blue[0] // 8):
            u, v, w = d, d + 1, d + 2
            d += 3
            for t in (u, v, w):
                left.append((t,))
                pi.append((t,))
            # Local slots 0,3 = red, 1,5 = blue, 2,4,6 = extra.
            a, b = red
            c, e = blue
            right.extend([(a, c, v, b, w), (u, e)])
            sigma.extend([(a, u, c), (b, w, e, v)])
        else:
            right.extend([red, (blue[0],), (blue[1],)])
            sigma.extend(zip(red, blue, strict=True))
    if d != 11 * n - 3:
        return None
    p, b, pi, s, pair, mu = map(from_cycles, (left, right, pi, sigma, pairs, tracks))
    pair = pair + tuple(range(8 * n, d))
    r = many([pi, p, inv(pi)])
    t = many([s, b, inv(s)])
    assert many([inv(p), r]) == pair == many([b, inv(t)])
    assert length(p) + length(b) == d - 1 == length(many([p, b]))
    assert many([p, b]) == many([r, t])
    assert len(cycles(many([rot, mu]))) == len(cycles(many([inv(pi), s])))
    assert connectivity([rot, mu]) == connectivity([pi, s])
    assert (len(cycles(many([rot, mu]))) == n + 2) == (
        length(pi) + length(many([inv(pi), s])) + length(s) == 2 * d - 2
    )
    return (p, b, pi, s, r, t)


def recover(p, b, pi, s, rng, marks):
    n = (len(p) + 3) // 11
    perm = tuple(rng.sample(range(len(p)), len(p)))
    p, b, pi, s = (many([inv(perm), x, perm]) for x in (p, b, pi, s))
    roots = [j for j in range(len(p)) if p[j] == j != pi[j]]
    assert len(roots) == n
    labels = {}
    relabel = {}
    redslots = set()
    for i, z in enumerate(roots):
        # Original index is used only to look up its local mark and
        # compare the answer after decoding.
        relabel[i] = inv(perm)[z] // 8
        kind = marks[relabel[i]]
        model = LEFT[kind]
        block = {model[2][0]: z}
        for _ in range(8):
            for old, new in [(from_cycles(model), p), (from_cycles(ROT), pi)]:
                for u, v in list(block.items()):
                    w = block.setdefault(old[u], new[v])
                    assert w == new[v]
        assert len(block) == 8
        for k, v in block.items():
            labels[v] = 8 * i + k
        redslots.update(8 * i + x for j in kind for x in PORTS[j])
    uf = UnionFind(len(p))
    for i in range(len(p)):
        uf.join(i, b[i])
        uf.join(i, s[i])
    wires = {}
    for cyc in cycles(s):
        a, z = sorted(
            (labels[i] for i in cyc if i in labels), key=lambda j: j not in redslots
        )
        wires.setdefault(uf.root(cyc[0]), []).append((a, z))

    def key(j):
        return 8 * relabel[j // 8] + j % 8

    result = []
    for wire in wires.values():
        (u, w), (v, z) = sorted(wire)
        result.append(((key(u), key(v)), (key(w), key(z))))
    return sorted(result)


def read(wires):
    n = len(wires) // 2
    routes = {u: (v, 1 if v < w else -1) for (u, _), (v, w) in wires}
    f, eps = [], []
    delta = [0] * n
    orders = [[] for _ in range(n)]
    for i in range(n):
        slot = 8 * i
        path = []
        while True:
            dst, sg = routes.pop(slot)
            path.append((dst // 8, sg))
            if dst % 8 in (1, 4):
                break
            slot = 8 * (dst // 8) + 2
        target = dst // 8
        f.append(target)
        orders[target] = [j for j, _ in path[:-1]]
        sign = 1
        for k in range(len(path) - 1, -1, -1):
            sign *= path[k][1]
            if k > 0:
                delta[path[k - 1][0]] = sign
        eps.append(sign)
    assert not routes
    return f, orders, eps, delta


def check(f, g, order, eps, delta, rng):
    n = len(f)
    wires = paired(f, g, order, eps, delta)
    assert read(wires) == (
        f,
        [[i for i in order if g[i] == j] for j in range(n)],
        eps,
        delta,
    )
    data = build(wires, rng)
    if data is None:
        return False
    rows = [(i + 1, delta[i] * (g[i] + 1), -eps[i] * (f[i] + 1)) for i in range(n)]
    return compare(wires, rng, data, n, rows)


def compare(wires, rng, data, n, rows):
    p, b, pi, s, r, t = data
    assert recover(p, b, pi, s, rng, types(wires)) == wires
    regs = []
    for u, v in [(r, pi), (t, s)]:
        for cyc in cycles(u):
            for i in cyc[:-1]:
                regs.append(tuple(x for x in (-i, u[i], -v[u[i]], v[i]) if x))
    ans = summary(n, rows)
    assert summary(len(p) - 1, regs) == ans
    if ans == (0, (), 1):
        assert connectivity([pi, s])
        return length(pi) + length(many([inv(pi), s])) + length(s) == 2 * len(p) - 2
    return False


def arbitrary(marks, rng):
    red, blue = [], []
    n = len(marks)
    for i, kind in enumerate(marks):
        for j, (x, y) in enumerate(PORTS):
            (red if j in kind else blue).append((8 * i + x, 8 * i + y))
    rng.shuffle(blue)
    wires = sorted(
        (r, b[:: rng.choice((1, -1))]) for r, b in zip(red, blue, strict=True)
    )
    data = build(wires, rng)
    if data is None:
        return
    # Variables a,b,c per index, followed by one signed equality per wire.
    rows = [(3 * i + 1, -(3 * i + 3), -(3 * i + 2)) for i in range(n)]

    def val(pair):
        j = min(pair)
        return 3 * (j // 8) + min(j % 8, 2) + 1

    for r, b in wires:
        rows.append((val(r), -val(b) if b[0] < b[1] else val(b)))
    compare(wires, rng, data, 3 * n, rows)


def main():
    rng = Random(511)
    for ep, de in product((1, -1), repeat=2):
        check([0], [0], [0], [ep], [de], rng)
    # Each equation b_i = b_i b_{g(i)} immediately pins its target.
    for n in range(2, 6):
        identity = list(range(n))
        g = identity[1:] + [0]
        assert any(
            check(identity, g, identity, [1] * n, list(de), rng)
            for de in product((1, -1), repeat=n)
        )
    for n in range(2, 6):
        for _ in range(15):
            f, order = (rng.sample(range(n), n) for _ in range(2))
            eps, delta = (rng.choices((1, -1), k=n) for _ in range(2))
            check(f, rng.choices(range(n), k=n), order, eps, delta, rng)
    for kind in LEFT:
        arbitrary([kind], rng)
    for _ in range(20):
        arbitrary(rng.choices(list(LEFT), k=4), rng)
    print(
        "Paired wires agree on products, rotations, signed lists, Smith forms and S3 counts."
    )


if __name__ == "__main__":
    main()
