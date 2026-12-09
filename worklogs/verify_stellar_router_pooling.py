"""Native audit of permanent bin vertices and disposable stellar router resets.

The relative midpoint replacement keeps one W-corner child per old W-corner.
It also accepts multiple occurrences of the selected edge in one tetrahedron.
"""
from collections import defaultdict
import regina as R
from verify_local_archive_export import old_merge

EN = R.Edge3.edgeNumber


def v(t, ref):
    return t.tetrahedron(ref[0]).vertex(ref[1]).index()


def e(t, ref):
    return t.tetrahedron(ref[0]).edge(EN[ref[1]][ref[2]])


def pick_vertex(t, target):
    for i, tet in enumerate(t.tetrahedra()):
        for j in range(4):
            if tet.vertex(j).index() == target:
                return i, j
    raise AssertionError(target)


def pick_edge(t, a, b):
    matches = [ed for ed in t.edges() if {ed.vertex(k).index() for k in (0, 1)} == {a, b}]
    assert len(matches) == 1, (a, b, len(matches))
    em = matches[0].embedding(0)
    return em.simplex().index(), em.vertices()[0], em.vertices()[1]


def edge_faces(t, axis, target):
    hits = {}
    for em in axis.embeddings():
        i = em.simplex().index()
        a, b, c, f = [em.vertices()[k] for k in range(4)]
        if t.tetrahedron(i).vertex(c).index() == target:
            hits[t.tetrahedron(i).triangle(f).index()] = (i, f, (a, b, c))
    return list(hits.values())


class State:
    def __init__(self, n):
        self.t = R.Triangulation3()
        rows = []
        for a, b in [('A', 'W'), ('W', 'B'), ('B', 'A')]:
            for i in range(n):
                rows.append([a, b, f'T{i}', f'T{(i+1)%n}'])
                self.t.newTetrahedron()
        table = defaultdict(list)
        for i, row in enumerate(rows):
            for f in range(4):
                table[tuple(sorted(row[:f] + row[f+1:]))].append((i, f))
        for pair in table.values():
            assert len(pair) == 2
            (i, f), (j, g) = pair
            perm = [rows[j].index(z) if k != f else g for k, z in enumerate(rows[i])]
            self.t.tetrahedron(i).join(f, self.t.tetrahedron(j), R.Perm4(*perm))
        self.vr = {}
        for i, row in enumerate(rows):
            for j, name in enumerate(row):
                self.vr.setdefault(name, (i, j))
        self.er = {'work': pick_edge(self.t, v(self.t, self.vr['A']), v(self.t, self.vr['W'])),
                   'index': pick_edge(self.t, v(self.t, self.vr['A']), v(self.t, self.vr['B']))}
        for i in range(n):
            self.er['tmp'] = pick_edge(self.t, v(self.t, self.vr['B']), v(self.t, self.vr[f'T{i}']))
            self.star('tmp', 'B', f'X{i}')
            del self.er['tmp']
        for i in range(n):
            self.er[f'source{i}'] = pick_edge(self.t, v(self.t, self.vr[f'T{i}']), v(self.t, self.vr[f'X{i}']))
            self.er[f'rad{i}'] = pick_edge(self.t, v(self.t, self.vr['W']), v(self.t, self.vr[f'T{i}']))
        self.n = n
        self.initial_degrees = {i: e(self.t, self.er[f'rad{i}']).degree() for i in range(n)}
        self.serial = 0
        assert self.t.isValid() and self.t.isSphere()

    def star(self, edge_key, pole_key, new_key):
        """A relative physical-edge subdivision with unchanged pole link."""
        old = self.t
        axis = e(old, self.er[edge_key])
        pole = v(old, self.vr[pole_key])
        assert axis.vertex(0) != axis.vertex(1)
        selected = defaultdict(set)
        poles = {}
        for em in axis.embeddings():
            i = em.simplex().index()
            a, b = em.vertices()[0], em.vertices()[1]
            if old.tetrahedron(i).vertex(a).index() != pole:
                a, b = b, a
            assert old.tetrahedron(i).vertex(a).index() == pole
            assert sum(old.tetrahedron(i).vertex(j).index() == pole for j in range(4)) == 1
            poles[i] = a
            selected[i].add(b)
        degree = axis.degree()
        old_pole_corners = sum(t.vertex(j).index() == pole for t in old.tetrahedra() for j in range(4))
        out = R.Triangulation3()
        children = defaultdict(list)
        words = []
        midpoint_ref = None
        edge_from_pole = None
        for i, tet in enumerate(old.tetrahedra()):
            if i not in selected:
                local = [[f'v{j}' for j in range(4)]]
            else:
                w = poles[i]
                chosen = selected[i]
                head = [f'm{j}' if j in chosen else f'v{j}' for j in range(4)]
                local = [head]
                if len(chosen) == 1:
                    j, = chosen
                    tail = [f'm{j}' if k == w else f'v{k}' for k in range(4)]
                    local.append(tail)
                else:
                    # Clip every old face by lambda_w <= sum lambda_chosen.
                    polygons = []
                    for f in range(4):
                        verts = [j for j in range(4) if j != f]
                        def h(j):
                            return 1 if j == w else (-1 if j in chosen else 0)
                        poly = []
                        for a, b in zip(verts, verts[1:] + verts[:1]):
                            if h(a) <= 0:
                                poly.append(f'v{a}')
                            if h(a) * h(b) < 0:
                                q = b if a == w else a
                                poly.append(f'm{q}')
                        # Adjacent zero-valued corners only occur once.
                        if len(poly) >= 3:
                            polygons.append((f, poly))
                    cut = [f'm{j}' if j in chosen else f'v{j}' for j in range(4) if j != w]
                    polygons.append((None, cut))
                    for f, poly in polygons:
                        if len(poly) == 3:
                            local.append(['c'] + poly)
                        else:
                            assert len(poly) == 4 and f is not None
                            for a, b in zip(poly, poly[1:] + poly[:1]):
                                local.append(['c', f'f{f}', a, b])
            for word in local:
                j = out.size()
                out.newTetrahedron()
                words.append(word)
                children[i].append(j)
                if i in selected and midpoint_ref is None:
                    tag = next(z for z in word if z.startswith('m'))
                    midpoint_ref = j, word.index(tag)
                    edge_from_pole = j, word.index(f'v{poles[i]}'), word.index(tag)
        internal = defaultdict(list)
        boundary = {}
        for i, kids in children.items():
            w = poles.get(i)
            def support(tag):
                if tag.startswith('v'):
                    return {int(tag[1:])}
                if tag.startswith('m'):
                    return {w, int(tag[1:])}
                if tag.startswith('f'):
                    return set(range(4)) - {int(tag[1:])}
                return set(range(4))
            for j in kids:
                word = words[j]
                for f in range(4):
                    face = word[:f] + word[f+1:]
                    supp = set().union(*(support(z) for z in face))
                    key = tuple(sorted(face))
                    if len(supp) == 3:
                        oldf, = set(range(4)) - supp
                        assert (i, oldf, key) not in boundary
                        boundary[i, oldf, key] = j, f
                    else:
                        internal[i, key].append((j, f))
        def glue(s, r, mapping):
            i, f = s; j, g = r
            perm = [words[j].index(mapping[z]) if k != f else g for k, z in enumerate(words[i])]
            out.tetrahedron(i).join(f, out.tetrahedron(j), R.Perm4(*perm))
        for (i, key), pairs in internal.items():
            assert len(pairs) == 2, (i, key, pairs)
            glue(pairs[0], pairs[1], {z: z for z in key})
        for (i, f, key), s in boundary.items():
            if out.tetrahedron(s[0]).adjacentTetrahedron(s[1]) is not None:
                continue
            nei = old.tetrahedron(i).adjacentTetrahedron(f).index()
            perm = old.tetrahedron(i).adjacentGluing(f)
            g = perm[f]
            def mapped(z):
                if z.startswith(('v', 'm')):
                    return z[0] + str(perm[int(z[1:])])
                assert z == f'f{f}'
                return f'f{g}'
            trans = {z: mapped(z) for z in key}
            mate = boundary[nei, g, tuple(sorted(trans.values()))]
            glue(s, mate, trans)
        def remap_vertex(ref):
            i, a = ref; tag = f'v{a}'
            j = next(j for j in children[i] if tag in words[j])
            return j, words[j].index(tag)
        def remap_edge(ref):
            i, a, b = ref; ta, tb = f'v{a}', f'v{b}'
            hits = [j for j in children[i] if ta in words[j] and tb in words[j]]
            if not hits:
                return None
            j = hits[0]
            return j, words[j].index(ta), words[j].index(tb)
        self.vr = {k: remap_vertex(ref) for k, ref in self.vr.items()}
        new_edges = {}
        for k, ref in self.er.items():
            mapped = remap_edge(ref)
            if mapped is not None:
                new_edges[k] = mapped
            else:
                assert e(old, ref) == axis, (k, ref)
        self.er = new_edges
        self.vr[new_key] = midpoint_ref
        self.er[edge_key] = edge_from_pole
        self.t = out
        self.last_replacement = children, words
        assert out.isValid() and out.isOrientable() and out.isClosed()
        new_pole = v(out, self.vr[pole_key])
        assert old_pole_corners == sum(t.vertex(j).index() == new_pole for t in out.tetrahedra() for j in range(4))
        assert out.size() <= old.size() + 14 * degree
        return degree, out.size() - old.size()

    def triangle(self, names):
        ids = [v(self.t, self.vr[z]) for z in names]
        assert len(set(ids)) == 3
        for i, tet in enumerate(self.t.tetrahedra()):
            corners = []
            for z in ids:
                choices = [j for j in range(4) if tet.vertex(j).index() == z]
                if len(choices) != 1:
                    break
                corners.append(choices[0])
            if len(corners) == 3:
                return i, corners
        raise AssertionError(names)

    def merge(self, names):
        pole, node, router = names
        axis = e(self.t, self.er['nextwork'])
        hit = edge_faces(self.t, axis, v(self.t, self.vr[node]))
        assert hit, names
        i, f, (a, b, c) = hit[0]
        if self.t.tetrahedron(i).vertex(a).index() != v(self.t, self.vr[pole]):
            a, b = b, a
        assert self.t.tetrahedron(i).vertex(b).index() == v(self.t, self.vr[router])
        before = self.t.size()
        old_merge(self.t, self.t.tetrahedron(i), [a, c, b])
        assert self.t.size() == before + 2

    def combine(self, fragments, acc, other):
        ta, tb = v(self.t, self.vr[acc]), v(self.t, self.vr[other])
        assert ta != tb
        for key in fragments:
            axis = e(self.t, self.er[key])
            aa, bb = edge_faces(self.t, axis, ta), edge_faces(self.t, axis, tb)
            if aa and bb:
                break
        else:
            raise AssertionError(('no common fragment', acc, other))
        axis = e(self.t, self.er[key])
        cuts = {}
        for k, em in enumerate(axis.embeddings()):
            cuts[em.simplex().triangle(em.vertices()[3]).index()] = k
        a = cuts[self.t.tetrahedron(aa[0][0]).triangle(aa[0][1]).index()]
        b = cuts[self.t.tetrahedron(bb[0][0]).triangle(bb[0][1]).index()]
        start = self.t.size()
        old_router = axis.vertex(0).index()
        wp = v(self.t, self.vr['W'])
        if old_router == wp:
            old_router = axis.vertex(1).index()
        assert self.t.zeroTwoMove(axis, a, b)
        old_keys = []
        for i in (start, start+1):
            tet = self.t.tetrahedron(i)
            w, = [j for j in range(4) if tet.vertex(j).index() == wp]
            rr, = [j for j in range(4) if tet.vertex(j).index() == old_router]
            old_keys.append((i, w, rr))
        assert e(self.t, old_keys[0]) != e(self.t, old_keys[1])
        self.er[key] = old_keys[0]
        new_key = f'fragment{self.serial}'
        self.serial += 1
        self.er[new_key] = old_keys[1]
        fragments.append(new_key)
        # The newly inserted core may have old parallel mates: pick its degree-two occurrence.
        tet = self.t.tetrahedron(start)
        ca, = [j for j in range(4) if tet.vertex(j).index() == ta]
        cb, = [j for j in range(4) if tet.vertex(j).index() == tb]
        self.er['core'] = start, ca, cb
        p = f'P{self.serial}'
        self.star('core', acc, p)
        self.er['otherhalf'] = pick_edge(self.t, v(self.t, self.vr[p]), v(self.t, self.vr[other]))
        for half in ['core', 'otherhalf']:
            axis = e(self.t, self.er[half])
            i, f, (a, b, w) = edge_faces(self.t, axis, v(self.t, self.vr['W']))[0]
            before_merge = self.t.size()
            old_merge(self.t, self.t.tetrahedron(i), [w, a, b])
            assert self.t.size() == before_merge + 2
        del self.er['core']
        del self.er['otherhalf']
        assert v(self.t, self.vr[acc]) == v(self.t, self.vr[other])

    def check_sources(self, classes, done):
        t = self.t
        roots = {}
        for i in range(self.n):
            source = e(t, self.er[f'source{i}'])
            xi, ti = v(t, self.vr[f'X{i}']), v(t, self.vr[f'T{i}'])
            assert {source.vertex(j).index() for j in (0, 1)} == {xi, ti}
            key = ('bin', classes[i]) if classes[i] in done else ('pending', i)
            roots.setdefault(key, ti)
            assert roots[key] == ti
        assert len(set(roots.values())) == len(roots)
        index = e(t, self.er['index'])
        lookup = {v(t, self.vr[f'X{i}']): i for i in range(self.n)}
        read = []
        for em in index.embeddings():
            z = em.simplex().vertex(em.vertices()[2]).index()
            if z in lookup:
                read.append(lookup[z])
        assert len(read) == self.n, read
        start = read.index(0)
        read = read[start:] + read[:start]
        assert read in [list(range(self.n)), [0]+list(range(self.n-1, 0, -1))], read

    def run(self, classes):
        done = set()
        for label in dict.fromkeys(classes):
            positions = [i for i, c in enumerate(classes) if c == label]
            acc = f'T{positions[0]}'
            fragments = ['work']
            before = self.t.size()
            for i in positions[1:]:
                self.combine(fragments, acc, f'T{i}')
            # The pooled data vertex is separated from a fresh router by a physical edge subdivision.
            self.er['binrad'] = self.er[f'rad{positions[0]}']
            router = f'router{label}'
            bin_degree, _ = self.star('binrad', 'W', router)
            self.er['nextwork'] = self.er['binrad']
            del self.er['binrad']
            reset_debt = 0
            for number, key in enumerate(fragments):
                node = f'gap{label}_{number}'
                degree, _ = self.star(key, 'W', node)
                reset_debt += degree
                self.merge(['W', node, router])
            self.er['work'] = self.er.pop('nextwork')
            for key in fragments:
                if key != 'work':
                    del self.er[key]
            done.add(label)
            self.check_sources(classes, done)
            axis = e(self.t, self.er['work'])
            for i, c in enumerate(classes):
                if c not in done:
                    assert edge_faces(self.t, axis, v(self.t, self.vr[f'T{i}']))
                    assert e(self.t, self.er[f'rad{i}']).degree() == self.initial_degrees[i]
            assert self.t.isValid() and self.t.isSphere()
            w_id = v(self.t, self.vr['W'])
            w_corners = sum(t.vertex(j).index() == w_id for t in self.t.tetrahedra() for j in range(4))
            assert all(sum(t.vertex(j).index() == w_id for j in range(4)) <= 1 for t in self.t.tetrahedra())
            print(dict(bin=label, receipts=len(positions), bin_degree=bin_degree, w_link_triangles=w_corners,
                       reset_degree_sum=reset_debt, tetrahedra=self.t.size(),
                       added=self.t.size()-before))
        return self.t.size()


if __name__ == '__main__':
    for assignment in [[0, 1, 2, 0, 2, 1], [0, 0, 1, 2, 1, 2]]:
        state = State(len(assignment))
        result = state.run(assignment)
        print(f'full partition readout and renewed access checked, {result} tetrahedra')
