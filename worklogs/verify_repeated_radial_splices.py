"""Replay repeated radial disk splices and the two native receiver repairs in closed spheres.

The explicit test charts are joins of two circles. All intermediate splices, vertex
splits and receiver repairs are checked in Regina. A route is searched on the actual
far vertex link using true edge directions and the specified radial-page disk.
"""

from argparse import ArgumentParser
from collections import defaultdict, deque
from functools import partial
from itertools import pairwise, product

from regina import engine as R
from verify_lune_midpoint_vertices import bisect


def cycle(a):
    return pairwise(a + a[:1])


def glue(tri, names, first, second):
    i, f = first
    j, g = second
    A, B = names[i][1], names[j][1]
    p = R.Perm4(*(g if k == f else B.index(a) for k, a in enumerate(A)))
    tri.tetrahedron(i).join(f, tri.tetrahedron(j), p)


def link_data(tri, centre):
    vert = tri.vertex(centre)
    L, inc = vert.buildLink(), vert.buildLinkInclusion()
    mats = {}
    for x in L.vertices():
        g = x.embedding(0)
        ti = g.simplex().index()
        t = tri.tetrahedron(inc.simpImage(ti))
        k = inc.facetPerm(ti)[g.vertex()]
        mats[x.index()] = t.vertex(k).index()
    return L, inc, mats


def images(old, new, mapping):
    ans = defaultdict(set)
    for i, js in mapping.items():
        t = old.tetrahedron(i)
        for j, orig in js:
            u = new.tetrahedron(j)
            for k, h in enumerate(orig):
                if h is not None:
                    ans[t.vertex(h).index()].add(u.vertex(k).index())
    return ans


def bisect_map(T, e):
    """Transport old material and permanent tetrahedron flags under edge subdivision."""
    ends = {
        emb.simplex().index(): [emb.vertices()[0], emb.vertices()[1]]
        for emb in e.embeddings()
    }
    N, mid = bisect(T, e)
    changes = defaultdict(list)
    j = 0
    for t in T.tetrahedra():
        for k in ends.get(t.index(), [None]):
            changes[t.index()].append((j, [None if h == k else h for h in range(4)]))
            if t.description():
                assert k is None
                N.tetrahedron(j).setDescription(t.description())
            j += 1
    A = images(T, N, changes)
    return N, {i: next(iter(js)) for i, js in A.items()}, mid.index()


def fix_duplicate(T, v, avoid=None, prefer=None, except_ids=()):
    """Give one repeated material neighbour a private true midpoint."""
    L, inc, mats = link_data(T, v)
    by = defaultdict(list)
    for k, j in mats.items():
        by[j].append(k)
    for j, ks in by.items():
        if len(ks) > 1 and j not in except_ids:
            choices = []
            for entry in ks:
                x = L.vertex(entry).embedding(0)
                i = x.simplex().index()
                t = T.tetrahedron(inc.simpImage(i))
                p = inc.facetPerm(i)
                edge = t.edge(p[3], p[x.vertex()])
                neigh = {
                    em.simplex().vertex(y).index()
                    for em in edge.embeddings()
                    for y in range(4)
                }
                choices.append(((prefer in neigh) - (avoid in neigh), edge))
            e = max(choices, key=lambda a: a[0])[1]
            return bisect_map(T, e)
    return None


def recontract(T, v, u, p, n, *, region=None):
    """Re-cone the downstream ball from p and flatten its fresh pn bipyramid."""
    flag = {t.index(): [t.vertex(k).index() for k in range(4)] for t in T.tetrahedra()}
    ids = region if region is not None else {i for i, vs in flag.items() if v in vs and u not in vs}
    N = R.Triangulation3()
    keep = {}
    pool = defaultdict(list)
    internal = []
    front = []

    def send(t, k, word):
        fixed = tuple(p if a == n else a for a in word)
        f = frozenset(fixed[:k] + fixed[k + 1 :])
        assert len(f) == 3
        pool[f].append((t, k, fixed))

    for old in T.tetrahedra():
        i = old.index()
        if i not in ids:
            t = N.newTetrahedron()
            t.setDescription(old.description())
            keep[i] = t.index()
            for f in range(4):
                adj = old.adjacentTetrahedron(f).index()
                if adj in ids:
                    send(t, f, flag[i])
                elif adj in keep and t.adjacentTetrahedron(f) is None:
                    t.join(f, N.tetrahedron(keep[adj]), old.adjacentGluing(f))
        else:
            assert not old.description()
            z = flag[i]
            assert len(set(z)) == 4
            k = z.index(v)
            tri = tuple(z[:k] + z[k + 1 :])
            assert old.adjacentTetrahedron(k).index() not in ids
            if p not in tri and n not in tri:
                internal.append(tri)
            if n in tri:
                assert p not in tri
            for f in range(4):
                if f != k and old.adjacentTetrahedron(f).index() not in ids:
                    tri = tuple(z[:f] + z[f + 1 :])
                    assert v in tri
                    front.append(tri)
    for tri in front + internal:
        t = N.newTetrahedron()
        word = tri + (p,)
        for f in range(4):
            send(t, f, word)
    for F, P in pool.items():
        if len(P) != 2:
            raise AssertionError(("face pool", F, len(P), v, u, p, n))
        (a, i, A), (b, j, B) = P
        perm = [
            j if k == i else next(h for h in range(4) if h != j and B[h] == lett)
            for k, lett in enumerate(A)
        ]
        a.join(i, b, R.Perm4(*perm))
    A = images(T, N, {i: [(j, range(4))] for i, j in keep.items()})
    for t, tri in zip(range(len(keep), N.size()), front + internal):
        tt = N.tetrahedron(t)
        for h, a in enumerate(tri + (p,)):
            A[a].add(tt.vertex(h).index())
    assert all(len(js) == 1 for js in A.values()), A
    assert N.isValid() and N.isClosed() and N.isSphere()
    return N, {i: next(iter(js)) for i, js in A.items()}, (len(front), len(internal))


def stock(names, age=0):
    """Join two circles and put the central disk triangle in the stellar subdivision."""
    line = ("u", "v", "m", "w", "t", "k")
    ring = ["a", "b", *names]
    T = R.Triangulation3()
    cells = {}
    ports = defaultdict(list)
    for x in cycle(line):
        for y in cycle(ring):
            word = x + y
            children = [word]
            if set(word) == {"t", "k", "a", "b"}:
                children = [word[:j] + ("h",) + word[j + 1 :] for j in range(4)]
            for ch in children:
                tet = T.newTetrahedron()
                if set(ch) == set("tkah"):
                    tet.setDescription(f"receipt-{age}")
                cells[tet.index()] = 0, ch
                for f in range(4):
                    ports[frozenset(ch[:f] + ch[f + 1 :])].append((tet.index(), f))
    for a, b in ports.values():
        glue(T, cells, a, b)
    ids = {
        a: T.tetrahedron(i).vertex(k).index()
        for i, (side, vs) in cells.items()
        for k, a in enumerate(vs)
    }
    return T, ids


def finddisk(T, ids, s, *, via_tip=False, include_abh=True):
    """Match the six triangles at s and the four outlet triangles on their true edges."""
    x = ids[s]
    L, inc, mats = link_data(T, x)
    adj = defaultdict(list)
    for e in L.edges():
        i, j = [e.vertex(q).index() for q in (0, 1)]
        adj[i].append((j, e.index()))
        adj[j].append((i, e.index()))
    labels = list("uvmwtk")

    def search(start, v, k, edges):
        if k == len(labels):
            return [edges + (e,) for nxt, e in adj[v] if nxt == start]
        return [
            p
            for nxt, e in adj[v]
            if mats[nxt] == ids[labels[k]]
            for p in search(start, nxt, k + 1, edges + (e,))
        ]

    options = [p for v, m in mats.items() if m == ids["u"] for p in search(v, v, 1, ())]

    def radial(e):
        g = L.edge(e).embedding(0)
        ti = g.simplex().index()
        te = T.tetrahedron(inc.simpImage(ti))
        p = inc.facetPerm(ti)
        return te.triangle(p[g.edge()]).index()

    ear = [("m", "v", "a"), ("m", "a", "b"), ("w", "m", "b"), ("b", "a", "h")]
    if not include_abh:
        ear.pop()
    if via_tip:
        ear[:1] = [("m", "v", "tip"), ("m", "tip", "a"), ("tip", "v", "a")]
    eopt = [
        [
            f.index()
            for f in T.triangles()
            if {f.vertex(i).index() for i in range(3)} == {ids[a] for a in tri}
        ]
        for tri in ear
    ]
    for P in options:
        words = [(a, b, s) for a, b in cycle(labels)] + ear
        for fs in product(*eopt):
            result = list(map(radial, P)) + list(fs)
            trueedges = {}
            good = True
            for f, w in zip(result, words):
                t = T.triangle(f)
                for a, b in cycle(w):
                    key = frozenset([a, b])
                    opp = next(
                        j
                        for j in range(3)
                        if t.vertex(j).index() not in (ids[a], ids[b])
                    )
                    edge = t.edge(opp).index()
                    if key in trueedges and trueedges[key] != edge:
                        good = False
                    trueedges[key] = edge
            if good:
                assert len(set(trueedges.values())) == len(trueedges)
                return result, words, trueedges
    raise ValueError(("no disk", s, options, eopt))


def route(T, ids, s, D):
    """Find a shortest far-link bypass avoiding every marked numerical direction."""
    L, inc, mats = link_data(T, ids["w"])
    adj = defaultdict(list)
    edgenames = {}
    for v in L.vertices():
        g = v.embedding(0)
        i = g.simplex().index()
        f = g.vertex()
        p = inc.facetPerm(i)
        edge = T.tetrahedron(inc.simpImage(i)).edge(p[3], p[f])
        edgenames[v.index()] = edge.index()
    for e in L.edges():
        i, j = (e.vertex(k).index() for k in (0, 1))
        adj[i].append((j, e.index()))
        adj[j].append((i, e.index()))

    def slot(name):
        key = D[2][frozenset(["w", name])]
        return next(i for i, e in edgenames.items() if e == key)

    src, dst = slot("t"), slot("b")
    avoid = {slot("m"), slot(s)}
    avoid.update(
        i
        for i, m in mats.items()
        if any(
            v == m and k not in ("u", "v", "m", "w", "t", "k", "a", "b", "h")
            for k, v in ids.items()
        )
    )
    q = deque([(src, ())])
    seen = {src}
    target = None
    while q and target is None:
        v, p = q.popleft()
        for j, e in adj[v]:
            if j == dst:
                target = p + (e,)
                break
            if j not in seen and j not in avoid:
                seen.add(j)
                q.append((j, p + (e,)))
    if target is None:
        raise ValueError(("no bypass", s))
    ports = []
    for e in target:
        g = L.edge(e).embedding(0)
        i = g.simplex().index()
        ports.append(
            (inc.simpImage(i), inc.facetPerm(i)[g.edge()], inc.facetPerm(i)[3])
        )
    return ports


def sew_disks(old, donor, D, E, bank_sign=-1):
    """Cross-sew two matching embedded disks from their labelled triangle flags."""
    T, I = old
    A, J = donor
    assert bank_sign in (-1, 1)
    N = R.Triangulation3(T)
    N.insertTriangulation(A)
    off = T.size()
    for (f, F), (g, G) in zip(zip(D[0], D[1]), zip(E[0], E[1])):
        faces = []
        for stock, idx, face, word, offset in [(T, I, f, F, 0), (A, J, g, G, off)]:
            enc = {}
            for em in stock.triangle(face).embeddings():
                tt = em.simplex()
                nf = em.face()
                ns = [
                    next(
                        k
                        for k in range(4)
                        if k != nf and tt.vertex(k).index() == idx[c]
                    )
                    for c in word
                ] + [nf]
                perm = R.Perm4(*ns)
                enc[perm.sign() * tt.orientation()] = (tt.index() + offset, ns)
            faces.append(enc)
        for X in faces:
            i, ns = X[1]
            N.tetrahedron(i).unjoin(ns[-1])
        for sign in [1, -1]:
            i, ns = faces[0][sign]
            j, ms = faces[1][bank_sign * sign]
            N.tetrahedron(i).join(
                ns[-1], N.tetrahedron(j), R.Perm4(*[ms[ns.index(k)] for k in range(4)])
            )
    assert N.isValid() and N.isConnected() and N.isClosed() and N.isSphere()
    return N


def splice(old, donor, s, *, search_bypass=True, via_tip=False, bank_sign=-1, include_abh=True):
    """Exchange the two disk banks using their full oriented face maps."""
    T, I = old
    A, J = donor
    assert bank_sign in (-1, 1)
    disk_finder = partial(finddisk, via_tip=True) if via_tip else finddisk
    if not include_abh:
        disk_finder = partial(disk_finder, include_abh=False)
    D = disk_finder(T, I, s)
    E = disk_finder(A, J, "don")
    routes = [route(T, I, s, D), route(A, J, "don", E)] if search_bypass else [(), ()]
    N = sew_disks(old, donor, D, E, bank_sign)
    off = T.size()
    Z = images(T, N, {i: [(i, range(4))] for i in range(T.size())})
    Y = images(A, N, {i: [(off + i, range(4))] for i in range(A.size())})
    cut = {(i + o, f, k) for o, rs in zip([0, off], routes) for i, f, k in rs}
    H = {k: next(iter(Z[v])) for k, v in I.items() if k not in (s, "m")}
    H["m0"], H["m1"] = sorted(Z[I["m"]])
    H[s], H[f"{s}new"] = sorted(Z[I[s]])
    H["donoradj"] = next(iter(Y[J["D"]]))
    # Donor triangle on u,v,a: its bypass will remove its occurrence of sentinel a.
    F = next(
        f
        for f in A.triangles()
        if {f.vertex(k).index() for k in range(3)} == {J[c] for c in ("u", "v", "a")}
    )
    e = F.embedding(0)
    flip = e.simplex().index() + off, e.face()
    return N, H, cut, flip, len(routes[0])


def blowup(T, w, cut):
    """Split the far vertex along the specified simple circuit of link edges."""
    L, inc, _ = link_data(T, w)
    es = {}
    for e in L.edges():
        for g in e.embeddings():
            ti = g.simplex().index()
            p = inc.facetPerm(ti)
            if (inc.simpImage(ti), p[g.edge()], p[3]) in cut:
                es[e.index()] = (e.vertex(0).index(), e.vertex(1).index())
    assert len(es) == len(cut)
    start = next(iter(es))
    order = [(start, *es[start])]
    used = {start}
    while len(order) < len(es):
        v = order[-1][2]
        e, ns = next((e, ns) for e, ns in es.items() if e not in used and v in ns)
        used.add(e)
        order.append((e, v, next(i for i in ns if i != v)))
    assert order[-1][2] == order[0][1]
    seen = {0}
    todo = [0]
    while todo:
        k = todo.pop()
        f = L.triangle(k)
        for j in range(3):
            if f.edge(j).index() not in es:
                n = f.adjacentTriangle(j).index()
                if n not in seen:
                    seen.add(n)
                    todo.append(n)
    ports = []
    for e, x, y in order:
        pair = []
        for g in L.edge(e).embeddings():
            k = g.simplex().index()
            p = inc.facetPerm(k)
            tel = inc.simpImage(k)
            coords = {
                v: p[h] for h in range(3) for v in [g.simplex().vertex(h).index()]
            }
            pair.append((k in seen, tel, p[g.edge()], p[3], coords[x], coords[y]))
        pair.sort()
        assert pair[0][0] != pair[1][0]
        ports.append(pair)
    child = []
    for pair in ports:
        t = T.newTetrahedron()
        T.tetrahedron(pair[0][1]).unjoin(pair[0][2])
        for bank, si, f, centre, x, y in pair:
            p = [None] * 4
            p[bank] = centre
            p[not bank] = f
            p[2:] = [x, y]
            t.join(not bank, T.tetrahedron(si), R.Perm4(*p))
        child.append(t.index())
    for first, second in cycle(child):
        T.tetrahedron(first).join(2, T.tetrahedron(second), R.Perm4(2, 3))
    return child[0]


def advance(H, s):
    age = sum(bool(t.description()) for t in H[0].tetrahedra())
    A = stock(["D", "don", "E"], age)
    T, I, C, F, L = splice(H, A, s)
    pre = R.Triangulation3(T)
    st = blowup(T, I["w"], C)
    T.tetrahedron(st).setDescription("new-connector")
    hist = images(pre, T, {j: [(j, range(4))] for j in range(pre.size())})
    I = {a: next(iter(hist[v])) for a, v in I.items() if a != "w"}
    I["w0"], I["w1"] = [T.tetrahedron(st).vertex(j).index() for j in range(2)]
    assert T.isSphere()
    receipts = {t.index(): t.description() for t in T.tetrahedra() if t.description()}
    for t in T.tetrahedra():
        t.setDescription(str(t.index()))
    pre = R.Triangulation3(T)
    assert T.pachner(T.tetrahedron(F[0]).triangle(F[1]))
    Z = images(
        pre,
        T,
        {
            int(t.description()): [(t.index(), range(4))]
            for t in T.tetrahedra()
            if t.description()
        },
    )
    for t in T.tetrahedra():
        old_index = int(t.description()) if t.description() else None
        t.setDescription(receipts.get(old_index, ""))
    I = {a: next(iter(Z[v])) for a, v in I.items()}
    for centre, up, p, n, fresh in [
        ("v", "u", "m0", "m1", "m"),
        ("m", "v", "w0", "w1", "w"),
    ]:
        for k in range(6):
            opts = {"prefer": I["donoradj"]} if centre == "v" else {"avoid": I[up]}
            result = fix_duplicate(T, I[centre], **opts)
            if result is None:
                break
            T, Z, _ = result
            I = {a: Z[v] for a, v in I.items()}
        T, Z, (_, residual) = recontract(T, I[centre], I[up], I[p], I[n])
        assert residual == (1 if centre == "v" else 3)
        I = {a: Z[v] for a, v in I.items()}
        I[fresh] = I[p]
    for a in ["m0", "m1", "w0", "w1", "donoradj"]:
        del I[a]
    (marked,) = [t for t in T.tetrahedra() if t.description() == "new-connector"]
    connector = marked.edge(0, 1)
    assert connector.degree() == L + 1
    check_connector_ends(T, I, connector.index())
    marked.setDescription("")
    return (T, I), L


def check_connector_ends(table, vertices, connector):
    """Check the routes from the two new link vertices to the active b direction."""
    link, inclusion, material = link_data(table, vertices["w"])
    graph = defaultdict(set)
    for edge in link.edges():
        i, j = (edge.vertex(k).index() for k in (0, 1))
        graph[i].add(j)
        graph[j].add(i)
    (midpoint,) = [i for i, x in material.items() if x == vertices["m"]]
    a, b = [
        next(i for i in graph[midpoint] if material[i] == vertices[key])
        for key in ("a", "b")
    ]
    assert b in graph[a]
    ends = []
    for point in link.vertices():
        flag = point.embedding(0)
        i = flag.simplex().index()
        corners = inclusion.facetPerm(i)
        tet = table.tetrahedron(inclusion.simpImage(i))
        if tet.edge(corners[3], corners[flag.vertex()]).index() == connector:
            ends.append(point.index())
    assert len(ends) == 2 and any(b in graph[e] for e in ends)
    for end in ends:
        if b not in graph[end]:
            assert any(
                material[x] == vertices["b"] and a in graph[x] for x in graph[end]
            )


def receipt_orders(state):
    """Read the common tetrahedra around each of the two opposite true edges."""
    table, vertices = state
    expected = {vertices[c] for c in "tkah"}
    polar = {vertices[c] for c in "vmab"}
    receipts = {}
    edges = {"tk": set(), "ah": set()}
    kept_ab = []
    for tet in table.tetrahedra():
        corners = [tet.vertex(j).index() for j in range(4)]
        if set(corners) == polar:
            i, j = (corners.index(vertices[c]) for c in "ab")
            kept_ab.append(tet.edge(i, j).index())
        is_receipt = set(corners) == expected
        assert is_receipt == bool(tet.description())
        if is_receipt:
            receipts[tet.index()] = int(tet.description().removeprefix("receipt-"))
            for name, physical in edges.items():
                i, j = (corners.index(vertices[c]) for c in name)
                physical.add(tet.edge(i, j).index())
    assert set(receipts.values()) == set(range(len(receipts)))
    (active_edge,) = kept_ab
    (active_triangle,) = [
        f.index()
        for f in table.triangles()
        if {f.vertex(k).index() for k in range(3)} == {vertices[c] for c in "abh"}
        and active_edge in [f.edge(k).index() for k in range(3)]
    ]
    orders = {}
    for name, physical in edges.items():
        (edge,) = physical
        flags = list(table.edge(edge).embeddings())
        if name == "ah":
            # Read from the direction of the actual current disk, located by
            # the old vab wedge. The centres are used only for verification.
            (end,) = [
                i
                for i, f in enumerate(flags)
                if f.simplex().triangle(f.vertices()[2]).index() == active_triangle
            ]
            trails = []
            for start in (end, end + 1):
                cut = flags[start:] + flags[:start]
                trails.append(
                    [
                        receipts[f.simplex().index()]
                        for f in cut
                        if f.simplex().index() in receipts
                    ]
                )
            age = list(range(len(receipts)))
            assert any(trail in (age, age[::-1]) for trail in trails), trails
        order = [
            receipts[e.simplex().index()]
            for e in flags
            if e.simplex().index() in receipts
        ]
        assert len(order) == len(receipts)
        at = order.index(0)
        orders[name] = order[at:] + order[:at]
    return orders


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--width", type=int, default=8)
    parser.add_argument(
        "slots",
        type=int,
        nargs="*",
        help="original numerical slots in chronological order",
    )
    args = parser.parse_args()
    sequence = args.slots or [2, 4, 1, 6, 0, 5, 3]
    if args.width < 1 or any(i < 0 or i >= args.width for i in sequence):
        parser.error("each slot must lie in the initial width")
    if len(set(sequence)) != len(sequence):
        parser.error("select distinct original slots for this test")
    state = stock([f"x{i}" for i in range(args.width)])
    positions = []
    for slot in sequence:
        old_size = state[0].size()
        state, length = advance(state, f"x{slot}")
        assert state[0].size() == old_size + 42 + length
        positions.append(slot)
        orders = receipt_orders(state)
        expected = {
            "tk": [
                1 + i for i in sorted(range(len(positions)), key=positions.__getitem__)
            ],
            "ah": list(range(1, len(positions) + 1)),
        }
        for name, tail in expected.items():
            assert orders[name] in ([0, *tail], [0, *reversed(tail)]), (
                name,
                orders[name],
                tail,
            )
        print(
            f"slot {slot}, bypass {length}, tetrahedra {old_size} -> {state[0].size()}"
        )


if __name__ == "__main__":
    main()
