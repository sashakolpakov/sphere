"""Trace the indigenous cusp meridian and two closed normal fibres of a 12-index module."""

from collections import Counter, defaultdict
from random import Random

from regina import engine as rg
from verify_localized_hexagon_clock import material_links, residual_words
from verify_multiclock_four_visit_presentations import catalogue

PREF = [6, 10, 5, 9, 7, 2, 1, 8, 3, 11, 0, 4]
SUP = [1, 1, 0, 1, 1, 0, 0, 1, 0, 1, 0, 0]
MAP = {
    "X": (0, 2),
    "Y": (0, 0),
    "Zb": (0, 3),
    "Za": (1, 0),
    "W": (1, 2),
    "V": (1, 1),
    "Ub": (1, 3),
    "Ua": (0, 1),
}
TRANSFER = [(2, 3, 1, 0), (3, 2, 0, 1)]


def inverse_permutation(p):
    return [p.index(i) for i in range(len(p))]


def event_table(m, ledger, interleave=None):
    """Assemble all public cusp visits and the private switches prescribing their exits."""
    h = 12 * m
    n = 1 + 6 * h
    slots = []

    def g(col, name):
        slots.append(("gate", col, name))

    def visit(role, i):
        packet, slot = MAP[role]
        slots.append(("visit", 2 * i + packet, slot))

    for side, cusp, module in ledger:
        ids = [
            module * 12
            + (inverse_permutation(PREF)[3 * cusp + i] if side else 3 * cusp + i)
            for i in range(3)
        ]
        key = (side, cusp, module)
        if side == 0:
            g(1, (key, 0))
            for i in ids:
                visit("Y", i)
            g(1, (key, 1))
            g(1, (key, 2))
            for i in ids:
                visit("W", i)
            g(1, (key, 2))
            g(1, (key, 1))
            for i in ids[::-1]:
                visit("Ub", i)
                visit("Ua", i)
            g(1, (key, 0))
        else:
            g(2, (key, 1))
            for i in ids[::-1]:
                visit("X", i)
            g(2, (key, 0))
            g(2, (key, 0))
            for i in ids:
                visit("Zb", i)
                visit("Za", i)
            g(2, (key, 1))
            g(2, (key, 2))
            for i in ids[::-1]:
                visit("V", i)
            g(2, (key, 2))
    if interleave is not None:
        slots = interleave(slots, ledger)
    order = defaultdict(list)
    for tag, i, j in slots:
        if tag == "visit":
            order[i].append(j)
    plans = {}
    for p, o in order.items():
        start = o.index(0)
        o = tuple(o[start:] + o[:start])
        plans[p] = catalogue(o)[TRANSFER[p % 2]]
    gates = {}
    ops = []
    for tag, i, j in slots:
        if tag == "gate":
            if j not in gates:
                gates[j] = n
                n += 1
            ops.append((i, 0, gates[j]))
        else:
            a = 1 + 3 * i
            b = a + 1
            f = a + 2
            ops.append((1, 0, a) if j < 2 else (2, 0, b))
            for gate in plans[i][j]:
                ops.append((1, b, f) if gate == "r" else (2, a, f))
    return n, ops


def mul(a, b):
    k = 0
    while k < len(a) and k < len(b) and a[-1 - k] == -b[k]:
        k += 1
    return (a[:-k] if k else a) + b[k:]


def neg(a):
    return tuple(-x for x in a[::-1])


def chart(m, n, ev, vals):
    """Compress away idle switch pairs and attach the signed y-words at red exchanges."""
    h = 12 * m
    occ = [[] for i in range(n)]
    src = {}
    column = []
    links = []
    word = []
    for t, (kind, a, b) in enumerate(ev):
        col = 0 if kind == 1 else 2
        for j in (a, b):
            occ[j].append((t, col))

    def make(t, col, i):
        v = len(column)
        column.append((t, col, i))
        links.append([None] * 4)
        word.append([()] * 4)
        return v

    wires = []
    for i, vis in enumerate(occ):
        assert vis
        slots = []
        for j, (t, col) in enumerate(vis):
            v = make(t, col, i)
            src[t, i] = v
            slots.append(v)
            if vis[(j + 1) % len(vis)][1] == col:
                slots.append(make(None, 2 - col, i))
        wires.append(slots)

    def join(x, y, c, w=()):
        assert links[x][c] is None and links[y][c] is None
        links[x][c] = y
        links[y][c] = x
        word[x][c] = w
        word[y][c] = neg(w)

    for slots in wires:
        for j, x in enumerate(slots):
            t, c, i = column[x]
            y = slots[(j + 1) % len(slots)]
            join(x, y, c)
            if t is None:
                join(x, y, c + 1)
    for t, (kind, a, b) in enumerate(ev):
        col = 0 if kind == 1 else 2
        x = src[t, a]
        y = src[t, b]
        v = ()
        if a == 0 and b <= 6 * h and (b - 1) % 3 == 0:
            j = (b - 1) // 3
            v = vals[j // 2]
            v = v if j % 2 == 0 else neg(v)
        join(x, links[y][col], col + 1, v)
        join(y, links[x][col], col + 1, neg(v))
    return links, word, column


def normals(m, n, ev, vals):
    """Lift each three-colour link to the Cayley tree and read all normal level surfaces."""
    link, word, col = chart(m, n, ev, vals)
    t = rg.Triangulation3()
    tt = t.newTetrahedra(len(col))
    for x, adj in enumerate(link):
        for c, y in enumerate(adj):
            if x < y:
                tt[x].join(c, tt[y], rg.Perm4())
    corn = [[None] * 4 for _ in col]
    viol = []
    for v in range(4):
        unseen = set(range(len(col)))
        while unseen:
            root = min(unseen)
            h = {root: ()}
            stack = [root]
            unseen.remove(root)
            extra = []
            while stack:
                x = stack.pop()
                for c, y in enumerate(link[x]):
                    if c == v:
                        continue
                    w = mul(neg(word[x][c]), h[x])
                    if y not in h:
                        h[y] = w
                        unseen.remove(y)
                        stack.append(y)
                    elif w != h[y]:
                        extra.append(mul(neg(w), h[y]))
            if extra:
                viol.append((len(h), extra[:3]))
            centre = Counter(h.values()).most_common(1)[0][0]
            for x, w in h.items():
                corn[x][v] = mul(w, neg(centre))
    if viol:
        return ("nontrivial", len(col), viol[:2])
    n = max(abs(x) for w in vals for x in w)
    coords = [[0] * (7 * len(col)) for _ in range(n)]
    qs = {frozenset([0, 1]): 4, frozenset([0, 2]): 5, frozenset([0, 3]): 6}
    for t0, ws in enumerate(corn):
        pre = defaultdict(set)
        for v, w in enumerate(ws):
            for j in range(1, len(w) + 1):
                pre[w[:j]].add(v)
        for w, ss in pre.items():
            if len(ss) == 4:
                continue
            if len(ss) > 2 or (len(ss) == 2 and 0 not in ss):
                ss = set(range(4)) - ss
            typ = next(iter(ss)) if len(ss) == 1 else qs[frozenset(ss)]
            coords[abs(w[-1]) - 1][7 * t0 + typ] += 1
    out = []
    for co in coords:
        S = rg.NormalSurface(t, rg.NormalCoords.Standard, co)
        assert S.embedded() and S.isCompact()
        splits = S.components()
        out.append(
            (
                sum(co),
                [
                    (int(str(s.eulerChar())), s.isOrientable(), s.hasRealBoundary())
                    for s in splits
                ],
            )
        )
    return len(col), out


def core(word):
    while len(word) > 1 and word[0] == -word[-1]:
        word = word[1:-1]
    return min(w[i:] + w[:i] for w in (word, neg(word)) for i in range(len(w)))


def free_rank(count, rows):
    group = rg.GroupPresentation(count, [])
    for row in rows:
        expr = rg.GroupExpression()
        for x in row:
            expr.addTermLast(abs(x) - 1, 1 if x > 0 else -1)
        group.addRelation(expr)
    group.simplify()
    assert group.countRelations() == 0
    return group.countGenerators()


steps = [
    1,
    3,
    1,
    3,
    1,
    2,
    1,
    3,
    1,
    3,
    1,
    3,
    1,
    3,
    1,
    2,
    1,
    3,
    1,
    2,
    3,
    1,
    3,
    1,
    2,
    3,
    1,
    3,
    1,
    3,
    1,
    2,
]


def verify(m, lr, fibres):
    n, sw = event_table(m, lr)
    ids = list(range(12 * m))
    rows = residual_words(12 * m, n, sw)
    assert free_rank(12 * m, rows) == 8 * m
    assert [material_links(n, sw, side) for side in (1, 2)] == [[3 * m]] * 2
    adj, w, col = chart(m, n, sw, [(i + 1,) for i in ids])
    ls = {}
    j = -1
    for t, (c, a, b) in enumerate(sw):
        if a:
            continue
        j += 1
        if j % 18 == 3:
            ss, q, v = lr[j // 18]
            if ss == 0 and q == 0:
                ls[t] = v
    done = set()
    for v, (t, c, s) in enumerate(col):
        if s or t not in ls:
            continue
        i = ls[t]
        x = v
        z = ()
        seen = set()
        for k in steps:
            assert x not in seen and x not in done
            seen.add(x)
            z = mul(z, w[x][k])
            x = adj[x][k]
        assert x == v
        assert core(z) == tuple(
            (a - 12 * i if a < 0 else a + 12 * i) for a in (-9, 8, -5, 4, -2, 3)
        )
        rows.append(z)
        done.update(seen)
    assert len(done) == 32 * m
    assert free_rank(12 * m, rows) == 7 * m
    if fibres:
        vals = [(2 * (i // 12) + 1 + (1 - SUP[i % 12]),) for i in ids]
        size, surfaces = normals(m, n, sw, vals)
        assert size == len(adj)
        assert surfaces == [(320, [(2, True, False)]), (304, [(0, True, False)])] * m
    return len(adj)


if __name__ == "__main__":
    for count in (1, 2, 4, 8):
        sizes = []
        for seed in range(3):
            ledger = [(s, c, j) for j in range(count) for s in (0, 1) for c in range(4)]
            Random(seed).shuffle(ledger)
            sizes.append(verify(count, ledger, fibres=(seed == 0 and count <= 4)))
        print(f"{count} modules, {sizes} tetrahedra, {count} disjoint primitive rows")
