"""Literal two-rail colour charts with a shared correction prefix per lower block."""

from itertools import permutations, product
from random import Random

from collections import Counter, defaultdict
from verify_alternating_guard_returns import (
    cycles,
    rotation,
    guard,
    variable,
    check_rotation,
)


def necklaces(g, k, seed):
    cyc = sorted(
        {
            min((a, b, c), (b, c, a), (c, a, b))
            for a, b, c in product(range(g), repeat=3)
            if not a == b == c
        }
    )
    ns = Random(seed).sample(cyc, k)
    words = sorted(u[j:] + u[:j] for u in ns for j in range(3))
    p = [words.index(u[1:] + u[:1]) for u in words]
    colors = [u[0] for u in words]
    return p, colors


def table(p, color, mode="prefix"):
    g = max(color) + 1
    lower = []
    data = []
    ctrl = []
    counts = Counter(color)
    for r in sorted(counts):
        ctrl.append(len(lower))
        lower.append(("c", r))
        for s in range(counts[r]):
            data.append(len(lower))
            lower.append(("p", s))
    h = len(lower)
    m = 2 * h
    n = 4 * m
    upp = {
        **{c: h + j for j, c in enumerate(ctrl)},
        **{i: h + len(ctrl) + j for j, i in enumerate(data)},
    }
    I = {**upp, **dict((j, i) for i, j in upp.items())}
    perm = {**{c: c for c in ctrl}, **{i: data[p[k]] for k, i in enumerate(data)}}
    phi = {
        **{I[i]: pi for i, pi in perm.items()},
        **{pi: I[i] for i, pi in perm.items()},
    }
    A = {
        4 * i + d: 4 * t + r
        for i in range(m)
        for d, (t, r) in enumerate(
            [(I[(i - 1) % m], 3), (I[i], 0), (phi[i], 1), (phi[i], 2)]
        )
    }
    (ao,) = cycles(A)
    clock = rotation([[("a", j) for j in ao], [("c", j) for j in range(n)]])
    for i in range(m):
        x, y = ("y", 4 * i + 1), ("y", 4 * i + 3)
        clock[x], clock[y] = y, x

    def rows(ph, gate):
        t = {}
        for s in range(n):
            t.update(variable(s, ph(s)) if s % 4 else guard(s, s // 4 in gate))
        return [
            [j for z, j in word if z == "c"]
            for word in cycles({i: clock.get(j, j) for i, j in t.items()})
        ]

    allsites = set(range(m))
    R = []
    supports = set(ctrl) | {I[i] for i in ctrl}
    for stage, pp in enumerate(("BBB", "HBB", "TBB", "THB", "THH"), 1):
        rr = rows(lambda s: {"B": "H2", "H": "H3", "T": "T"}[pp[s % 4 - 1]], allsites)
        for w in rr:
            if not w:
                continue
            if any(set(w) == {4 * i + 1, 4 * ((i + 1) % m)} for i in supports):
                continue
            R.append((str(stage), w))
    GG = lambda i: [4 * i + 1, 4 * i + 2, 4 * ((phi[i] + 1) % m)]
    QQ = lambda i: [4 * i + 1, 4 * i + 2, 4 * i + 3, 4 * ((i + 1) % m)]
    active = set(allsites)
    for b in range(h, m):
        i = phi[b]
        G = GG(i)
        C = []
        for j in range(i):
            if j not in active:
                if mode == "full" or j in ctrl:
                    C.extend(QQ(j))
            elif mode == "full":
                C += GG(j) + GG(phi[j])
        R.append(("prefix", G + C))
        active -= {i, b}
    R.append(("number", [l for i in range(h + len(ctrl), m) for l in QQ(i)]))
    R.extend(("ret", QQ(i)) for i in data)
    return dict(
        rows=R,
        data=data,
        controls=ctrl,
        I=I,
        phi=phi,
        perm=perm,
        m=m,
        h=h,
        raw=rows,
        Q=QQ,
        G=GG,
    )


def inverse(w):
    return tuple(-x for x in reversed(w))


def multiply(*words):
    result = []
    for word in words:
        for x in word:
            if result and result[-1] == -x:
                result.pop()
            else:
                result.append(x)
    return tuple(result)


def representations(chart):
    data, ctrl, I, phi, perm, m = (
        chart[key] for key in ("data", "controls", "I", "phi", "perm", "m")
    )
    pred = {j: i for i, j in perm.items()}
    values = {}
    binary = {}
    prefix = ()
    colours = {}

    def assign(store, i, a, b, c, d):
        A, B, C, D = chart["Q"](i)
        store.update({A: a, B: b, C: c, D: d})

    for j in range(chart["h"]):
        if j in ctrl:
            r = (ctrl.index(j) + 1,)
            a = multiply(r, inverse(prefix))
            b = prefix
            c = inverse(b)
            d = multiply(prefix, r)
            prefix += r + r
            assign(binary, j, 0, 0, 0, 0)
        else:
            colours[j] = prefix
            continue
        assign(values, j, a, b, c, d)
    for i in data:
        a = inverse(colours[i])
        b = colours[pred[i]]
        assign(values, i, a, b, inverse(b), inverse(a))
        u = 1 << data.index(i)
        s = 1 << data.index(pred[i])
        assign(binary, i, u, u ^ s, u ^ s, u)
    for v in range(chart["h"], m):
        ia, _, _, id_ = chart["Q"](I[v])
        _, pb, pc, _ = chart["Q"](phi[v])
        assign(
            values,
            v,
            inverse(values[ia]),
            inverse(values[pb]),
            inverse(values[pc]),
            inverse(values[id_]),
        )
        assign(binary, v, binary[ia], binary[pb], binary[pc], binary[id_])
    # The two parity orbits of an even data cycle impose its single
    # all-ones sum. Distinct cycles have disjoint constraints.
    masks = [
        sum(1 << data.index(i) for i in orbit)
        for orbit in cycles({i: perm[i] for i in data})
        if len(orbit) % 2 == 0
    ]
    for letter, value in binary.items():
        for mask in masks:
            if value & (mask & -mask):
                value ^= mask
        binary[letter] = value
    return values, binary, colours


def check(p, colour):
    full = table(p, colour, mode="full")
    small = table(p, colour, mode="prefix")
    h, m, g = small["h"], small["m"], len(small["controls"])
    I, phi = small["I"], small["phi"]
    q = small["Q"]
    paired = {small["data"][i] for i in range(len(p)) if p[i] != i and p[p[i]] == i}
    for chart in (full, small):
        check_rotation([w for _, w in chart["rows"]])
    vals, binary, col = representations(small)
    for tag, w in full["rows"] + small["rows"]:
        assert multiply(*(vals[j] for j in w)) == ()
        x = 0
        for j in w:
            x ^= binary[j]
        assert not x

    def cyc(w):
        return min(tuple(w[k:] + w[:k]) for k in range(len(w)))

    live = set(range(m))
    extra = [w for tag, w in full["rows"] if tag == "prefix"]
    for b, w in enumerate(extra, h):
        i = phi[b]
        stage = lambda j: "H3" if j % 4 in (2, 3) and j // 4 in live else "T"
        real = full["raw"](stage, {0} | set(range(b + 1, m)))
        assert cyc(w) in {cyc(z) for z in real if z}
        live -= {i, b}
    (face,) = [w for t, w in small["rows"] if t == "number"]
    # At the actual end of the two-rail sweep both gates bounding the upper
    # data interval are on. At the subsequent snapshot every gate is on.
    real = full["raw"](lambda j: "L1", {0, h + g})
    assert cyc(face) in {cyc(z) for z in real if z}
    assert set(cyc(r) for r in full["raw"](lambda j: "L1", set(range(m))) if r) == set(
        cyc(q(i)) for i in range(m)
    )
    middle = {}
    tips = {}
    colour_roots = set(col.values())
    assert len(colour_roots) == g and () not in colour_roots
    for i in small["data"]:
        b = phi[i]
        a, bl, _, _ = q(i)
        up, ub, _, _ = q(b)
        mid = (multiply(col[i], vals[a]), binary[a])
        end = (multiply(col[i], vals[a], vals[bl]), binary[a] ^ binary[bl])
        assert mid == (multiply(vals[up], vals[ub]), binary[up] ^ binary[ub])
        assert end == (vals[up], binary[up])
        if i not in paired:
            assert mid not in middle and end not in tips
        middle[mid] = i
        tips[end] = b
    assert not middle.keys() & tips.keys()
    assert not any(bits == 0 for _, bits in (*middle, *tips))
    return sum(len(w) for _, w in full["rows"]), sum(len(w) for _, w in small["rows"])


def check_double_occurrences():
    colours = (0, 0, 1, 1, 2, 2)
    words = set(permutations(colours))
    readings = 0
    for word in words:
        positions = {c: iter([i for i, v in enumerate(colours) if v == c]) for c in set(colours)}
        p = [next(positions[c]) for c in word]
        chart = table(p, colours)
        _, binary, _ = representations(chart)
        slots = defaultdict(list)
        for j, i in enumerate(p):
            a = chart["Q"](chart["data"][i])[0]
            slots[binary[a]].append(j)
        pairs = []
        for group in slots.values():
            if len(group) > 1:
                j, k = group
                assert (p[j], p[k]) == (k, j)
                pairs.append((j, k))
        # The actual group may separate either pair that the quotient merges.
        for mask in range(1 << len(pairs)):
            recovered = [colours[i] for i in p]
            for bit, (j, k) in enumerate(pairs):
                if mask & (1 << bit):
                    recovered[j], recovered[k] = colours[k], colours[j]
            assert tuple(recovered) == word
            readings += 1
    return len(words), readings


if __name__ == "__main__":
    print("colour words and permitted fold patterns", check_double_occurrences())
    for g, k in [(2, 2), (3, 5), (4, 15), (6, 40)]:
        p, c = necklaces(g, k, 731)
        # The colour-rank decoder uses inverse monotonicity of the input shift.
        p = [p.index(i) for i in range(len(p))]
        print(g, k, "fully priced and shortened sizes", check(p, c))

    for lengths in ((1, 4, 5), (7, 6), (9,), (2, 4, 7)):
        p = []
        for length in lengths:
            i = len(p)
            p.extend(i + (j + 1) % length for j in range(length))
        colours = [5 * j // len(p) for j in range(len(p))]
        print("mixed data cycle lengths", lengths, check(p, colours))
