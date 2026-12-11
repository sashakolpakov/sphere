"""Replace an active mount by a fresh vertex, refunding regular runs of tetrahedra."""

from collections import Counter
from dataclasses import dataclass

from verify_local_meridian_fan_edits import R
from verify_paired_hole_cap_union import split_native


def local_edge(tet, a, b):
    return tet.edge(R.Edge3.edgeNumber[a][b])


@dataclass
class Sector:
    top: object
    mount: int
    rear: int
    left: int
    right: int

    @property
    def bottom(self):
        return self.top.adjacentTetrahedron(self.rear)

    @property
    def down(self):
        return self.top.adjacentGluing(self.rear)


def split_bucket(mesh, rows, watch, w, m):
    """Transfer each named live mount to its w-side daughter and carry directed edges."""
    (axis,) = [
        e for e in mesh.edges() if {e.vertex(i).index() for i in (0, 1)} == {w, m}
    ]
    degree = axis.degree()
    embeddings = list(axis.embeddings())
    tops = {e.tetrahedron().index() for e in embeddings}
    assert len(tops) == degree and degree >= 3
    sectors = []
    for i, emb in enumerate(embeddings):
        top, perm = emb.tetrahedron(), emb.vertices()
        mount, rear = perm[0], perm[1]
        if top.vertex(mount).index() != m:
            mount, rear = rear, mount
        left, right = perm[2], perm[3]
        nxt = embeddings[(i + 1) % degree].tetrahedron()
        if top.adjacentTetrahedron(left) != nxt:
            left, right = right, left
        assert top.adjacentTetrahedron(left) == nxt
        sectors.append(Sector(top, mount, rear, left, right))

    bottoms = Counter(s.bottom.index() for s in sectors)
    protected = set(rows.values()) - tops
    keep_back = set()
    saved = []
    for i, a, b in watch:
        te = mesh.tetrahedron(i)
        e = local_edge(te, a, b)
        assert e != axis
        direction = int(te.edgeMapping(R.Edge3.edgeNumber[a][b])[0] != a)
        options = []
        for ep in e.embeddings():
            t, p = ep.tetrahedron(), ep.vertices()
            u, v = p[direction], p[1 - direction]
            idx = t.index()
            needs_back = idx in tops and m in (t.vertex(u).index(), t.vertex(v).index())
            priority = 2 if needs_back else int(idx in bottoms)
            options.append((priority, idx, u, v, needs_back))
        _, idx, u, v, needs_back = min(options)
        if needs_back:
            keep_back.add(idx)
        elif idx not in tops:
            protected.add(idx)
        saved.append((idx, u, v))

    forbidden_bottom = protected | tops
    allowed = [
        s.bottom.index() not in forbidden_bottom
        and s.top.index() not in keep_back
        and bottoms[s.bottom.index()] == 1
        for s in sectors
    ]

    def follows(i):
        j = (i + 1) % degree
        if not (allowed[i] and allowed[j]):
            return False
        a, b = sectors[i], sectors[j]
        side, enter = a.down[a.left], b.down[b.right]
        return (
            a.bottom.adjacentTetrahedron(side) == b.bottom
            and a.bottom.adjacentGluing(side)[side] == enter
            and a.bottom.adjacentGluing(side)[a.down[a.mount]] == b.down[b.mount]
            and a.bottom.adjacentGluing(side)[a.down[a.rear]] == b.down[b.rear]
            and a.top.adjacentGluing(a.left)[a.mount] == b.mount
            and a.top.adjacentGluing(a.left)[a.right] == b.left
            and local_edge(a.top, a.mount, a.right).degree() == 4
        )

    joins = [follows(i) for i in range(degree)]
    # Reserve a sector when the whole link closes up as a single two-layer annulus.
    if all(joins):
        allowed[0] = False
        joins[0] = joins[-1] = False
    runs = []
    for i in range(degree):
        if allowed[i] and not joins[i - 1]:
            run = [sectors[i]]
            while joins[i]:
                i = (i + 1) % degree
                run.append(sectors[i])
            if len(run) > 2:
                runs.append(run)

    images = {}
    new, _ = split_native(mesh, axis, record_images=images)
    by_top = {s.top.index(): s for s in sectors}
    named = {}
    for name, i in rows.items():
        if i in tops:
            s = by_top[i]
            (t,) = [t for t, labels in images[i] if labels[s.mount] == 4]
            if name.startswith("mount "):
                t.setDescription(name)
        else:
            t, _ = images[i][0]
        named[name] = t
    held = []
    for idx, a, b in saved:
        candidates = [
            (t, labels) for t, labels in images[idx] if a in labels and b in labels
        ]
        if idx in tops and len(candidates) > 1:
            candidates = [
                (t, lab) for t, lab in candidates if lab[by_top[idx].mount] == 4
            ]
        t, labels = candidates[0]
        held.append((t, labels.index(a), labels.index(b)))

    for run in runs:
        first = run[0]
        bottom = images[first.bottom.index()][0][0]
        assert new.pachner(bottom.triangle(first.down[first.rear]))
        for s in run[1:]:
            bottom = images[s.bottom.index()][0][0]
            corner = local_edge(bottom, s.down[s.mount], s.down[s.left])
            assert corner.degree() == 3 and new.pachner(corner)
    regular = sum(map(len, runs))
    net = degree - regular + 2 * len(runs)
    assert new.size() == mesh.size() + net and new.isValid() and new.isClosed()
    return (
        new,
        {name: t.index() for name, t in named.items()},
        [(t.index(), a, b) for t, a, b in held],
        {"degree": degree, "regular": regular, "intervals": len(runs), "net": net},
    )
