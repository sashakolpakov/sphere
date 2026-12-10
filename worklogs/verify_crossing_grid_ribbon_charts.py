"""Exact simultaneous crossing pillows and their suspended ribbon surfaces.

The crossing insertion is a FORMAL face-table operation, not a claim that
each crossing pair remains eligible for a native 0-to-2 move.  All cuts
use the original, distinct page occurrences.  Every resulting physical
row/column edge is then stellar-subdivided, including parallel classes.
"""
import argparse
from collections import Counter, defaultdict
from fractions import Fraction
from itertools import permutations
import json
from math import comb, factorial
from pathlib import Path
import random

from measure_multipole_permutation_slits import Complex, EDGE
from verify_interleaved_two_hub_reset import R
from verify_opposite_edge_cell_records import pillow as native_pillow, sample_row


def empty_model(cells):
    c = Complex.__new__(Complex)
    c.cells = list(cells)
    c.mates = [[None]*4 for _ in c.cells]
    c.cached = None
    return c


def initial_grid(q):
    cells = []
    for i in range(q):
        for j in range(q):
            old = (i, (i+1) % q, q+j, q+(j+1) % q)
            token = 2*q+i*q+j
            cells.extend(tuple(v for k, v in enumerate(old) if k != f)+(token,)
                         for f in range(4))
    c = empty_model(cells)
    bank = defaultdict(list)
    for t, word in enumerate(c.cells):
        for f in range(4):
            bank[tuple(sorted(word[:f]+word[f+1:]))].append((t, f))
    for pair in bank.values():
        assert len(pair) == 2
        c.attach(*pair)
    return c


def oriented_axis(c, core):
    """Original sectors S_i go from incoming page i to page i+1."""
    i = next(t for t, word in enumerate(c.cells) if set(core) <= set(word))
    a, b = (c.cells[i].index(v) for v in core)
    x, y = [j for j in range(4) if j not in (a, b)]
    begin = (i, a, b, x, y)
    state = begin
    sectors, pages, names = [], [], []
    while True:
        i, a, b, x, y = state
        sectors.append(i)
        pages.append((i, y))
        names.append(c.cells[i][x])
        j, f = c.mates[i][x]
        state = (j, c.cells[j].index(core[0]), c.cells[j].index(core[1]),
                 c.cells[j].index(c.cells[i][y]), f)
        if state == begin:
            break
        assert len(sectors) <= len(c.cells)
    assert len(set(names)) == len(names)
    return sectors, pages, names


def cycles(perm):
    todo = set(range(len(perm)))
    result = []
    while todo:
        start = min(todo)
        orbit, x = [], start
        while x in todo:
            todo.remove(x)
            orbit.append(x)
            x = perm[x]
        assert x == start
        result.append(orbit)
    return result


def maximal_genus_calibration(q):
    """Exhaust all q! permutations; no triangulation or group enumeration.

    The hook character connection coefficient is
      (q-1)!/q * sum_r (-1)^r / binom(q-1,r).
    For odd q the sum is 2q/(q+1), giving 2(q-1)!/(q+1).
    """
    assert q % 2 == 1
    histogram = Counter()
    full_cycles = both_full = 0
    total = 0
    for pi in permutations(range(q)):
        inverse = [None]*q
        for i, target in enumerate(pi):
            inverse[target] = i
        left = len(cycles(pi))
        right = len(cycles([(inverse[i]+1) % q for i in range(q)]))
        f = left+right
        assert (q+1-f) % 2 == 0
        genus = (q+1-f)//2
        assert 0 <= genus <= (q-1)//2
        assert (genus == (q-1)//2) == (left == right == 1)
        histogram[genus] += 1
        full_cycles += left == 1
        both_full += left == right == 1
        total += 1
    hook_sum = sum((Fraction((-1)**r, comb(q-1, r)) for r in range(q)), Fraction())
    hook_value = Fraction(factorial(q-1), q)*hook_sum
    formula = Fraction(2*factorial(q-1), q+1)
    assert hook_sum == Fraction(2*q, q+1)
    assert hook_value == formula and formula.denominator == 1
    assert total == factorial(q) and full_cycles == factorial(q-1)
    assert both_full == histogram[(q-1)//2] == formula.numerator
    return dict(q=q, permutations_examined=total,
                permutation_full_cycles=full_cycles, both_full_cycles=both_full,
                maximum_genus=(q-1)//2, formula_count=formula.numerator,
                hook_sum=str(hook_sum), genus_counts=dict(sorted(histogram.items())))


def plan(c, q, rows, columns):
    groups, specs = [], []
    selected = set()
    for kind, permutations in [('row', rows), ('column', columns)]:
        for line, pi in enumerate(permutations):
            assert sorted(pi) == list(range(q))
            core = ((line, (line+1) % q) if kind == 'row'
                    else (q+line, q+(line+1) % q))
            sectors, pages, names = oriented_axis(c, core)
            assert len(sectors) == 2*q
            loc = {name: j for j, name in enumerate(names)}
            matching = [None]*(2*q)
            group = dict(kind=kind, line=line, core=core, sectors=sectors,
                         rim=names, new_cells=[])
            for source, target in enumerate(pi):
                i, j = (line, source) if kind == 'row' else (source, line)
                token = 2*q+i*q+j
                value = q+target if kind == 'row' else target
                x, y = loc[token], loc[value]
                matching[x], matching[y] = y, x
                banks = []
                for index in (x, y):
                    after = pages[index]
                    before = c.mates[after[0]][after[1]]
                    assert before[0] == sectors[(index-1) % (2*q)]
                    key = min(after, before)
                    assert key not in selected
                    selected.add(key)
                    banks.append((after, before))
                specs.append(dict(group=len(groups), core=core,
                                  tips=(token, value), banks=banks,
                                  key=(kind, line, source)))
            # Following an original sector across its next cut page gives M R.
            components = cycles([matching[(i+1) % (2*q)] for i in range(2*q)])
            f = len(components)
            assert (q+1-f) % 2 == 0
            inverse = [None]*q
            for i, target in enumerate(pi):
                inverse[target] = i
            pi_cycles = len(cycles(pi))
            shifted_inverse_cycles = len(cycles([(inverse[i]+1) % q for i in range(q)]))
            assert f == pi_cycles+shifted_inverse_cycles
            genus = (q+1-f)//2
            assert 0 <= genus <= (q-1)//2
            if q % 2:
                assert (genus == (q-1)//2) == (pi_cycles == shifted_inverse_cycles == 1)
            group.update(face_cycles=components, f=f, genus=genus,
                         permutation_cycles=pi_cycles,
                         shifted_inverse_cycles=shifted_inverse_cycles)
            groups.append(group)
    assert len(selected) == 4*q*q
    return groups, specs


def insert_formally(c, groups, specs, order=None):
    if order is None:
        order = range(len(specs))
    for index in order:
        spec = specs[index]
        left, right = spec['banks']
        for bank in (left, right):
            assert c.mates[bank[0][0]][bank[0][1]] == bank[1]
            assert c.mates[bank[1][0]][bank[1][1]] == bank[0]
            for t, f in bank:
                c.mates[t][f] = None
        t = len(c.cells)
        c.cells.extend([spec['core']+spec['tips']]*2)
        c.mates.extend([[None]*4, [None]*4])
        c.attach((t, 3), left[0])
        c.attach((t+1, 3), left[1])
        c.attach((t, 2), right[1])
        c.attach((t+1, 2), right[0])
        c.attach((t, 0), (t+1, 0))
        c.attach((t, 1), (t+1, 1))
        groups[spec['group']]['new_cells'].extend((t, t+1))
    c.cached = None


def axis_groups(c, groups):
    roots = c.components()
    owner = {}
    for gi, group in enumerate(groups):
        u, v = group['core']
        by_root = defaultdict(set)
        for index, t in enumerate(group['sectors']):
            a, b = sorted((c.cells[t].index(u), c.cells[t].index(v)))
            by_root[roots[6*t+EDGE[a, b]]].add(index)
        assert {frozenset(x) for x in by_root.values()} == {
            frozenset(x) for x in group['face_cycles']}
        group['physical_roots'] = sorted(by_root)
        assert len(by_root) == group['f']
        degrees = Counter()
        for t in group['sectors']+group['new_cells']:
            assert t not in owner
            a, b = sorted((c.cells[t].index(u), c.cells[t].index(v)))
            root = roots[6*t+EDGE[a, b]]
            assert root in by_root
            degrees[root] += 1
            owner[t] = (gi, a, b, root)
        assert all(degrees[root] == 2*len(sectors) for root, sectors in by_root.items())
    assert len(owner) == len(c.cells)
    return owner


def subdivide_axes(c, groups, q):
    owner = axis_groups(c, groups)
    physical = sorted({entry[3] for entry in owner.values()})
    midpoints = {root: 2*q+q*q+i for i, root in enumerate(physical)}
    out = empty_model([])
    pieces = {}
    for t, word in enumerate(c.cells):
        gi, a, b, root = owner[t]
        midpoint = midpoints[root]
        first, second = list(word), list(word)
        first[b] = midpoint
        second[a] = midpoint
        out.cells.extend((tuple(first), tuple(second)))
        out.mates.extend([[None]*4, [None]*4])
        out.attach((2*t, a), (2*t+1, b))
        for f in range(4):
            pieces[t, f] = ([(2*t+1, f)] if f == a else
                            [(2*t, f)] if f == b else [(2*t, f), (2*t+1, f)])
    for t in range(len(c.cells)):
        for f, mate in enumerate(c.mates[t]):
            if (t, f) > mate:
                continue
            left, right = pieces[t, f], pieces[mate]
            assert len(left) == len(right)
            for a in left:
                face = {v for j, v in enumerate(out.cells[a[0]]) if j != a[1]}
                b, = [b for b in right if face == {
                    v for j, v in enumerate(out.cells[b[0]]) if j != b[1]}]
                out.attach(a, b)
    for group in groups:
        group['subdivided_cells'] = [j for t in group['sectors']+group['new_cells']
                                    for j in (2*t, 2*t+1)]
        group['midpoints'] = [midpoints[root] for root in group['physical_roots']]
    return out, midpoints


def ribbon_surface(c, group, q):
    """Extract the actual F from the u-side; verify the literal v-side double."""
    u, v = group['core']
    patch = set(group['subdivided_cells'])
    top = [t for t in sorted(patch) if u in c.cells[t]]
    assert len(top) == 4*q and len(patch) == 8*q
    surface = R.Triangulation2()
    index = {t: i for i, t in enumerate(top)}
    corners = {t: [j for j, name in enumerate(c.cells[t]) if name != u] for t in top}
    for _ in top:
        surface.newTriangle()
    rim = []
    for t in top:
        apex = c.cells[t].index(u)
        mate, other_apex = c.mates[t][apex]
        assert mate in patch and c.cells[mate][other_apex] == v
        assert sorted(c.cells[t][j] for j in corners[t]) == sorted(
            name for name in c.cells[mate] if name != v)
        for edge, f in enumerate(corners[t]):
            target, g = c.mates[t][f]
            # The other cone has the exact same inner edge gluing or rim map.
            opposite_f = c.cells[mate].index(c.cells[t][f])
            target_v, g_v = c.mates[mate][opposite_f]
            if target not in index:
                assert target not in patch and target_v not in patch
                rim.append(tuple(sorted(c.cells[t][j] for j in corners[t] if j != f)))
                continue
            assert target_v in patch and v in c.cells[target_v]
            target_apex = c.cells[target].index(u)
            assert c.mates[target][target_apex][0] == target_v
            if t > target:
                continue
            other = corners[target].index(g)
            perm = {edge: other}
            for a, old in enumerate(corners[t]):
                if a != edge:
                    perm[a] = corners[target].index(c.cells[target].index(c.cells[t][old]))
            surface.triangle(index[t]).join(edge, surface.triangle(index[target]),
                                           R.Perm3(*[perm[a] for a in range(3)]))
    expected_rim = Counter(tuple(sorted((group['rim'][i], group['rim'][(i+1) % (2*q)])))
                           for i in range(2*q))
    assert Counter(rim) == expected_rim
    assert surface.isValid() and surface.isOrientable() and surface.isConnected()
    assert surface.countBoundaryComponents() == 1 and surface.countBoundaryEdges() == 2*q
    assert surface.countVertices() == 2*q+group['f']
    assert surface.countEdges() == 7*q and surface.size() == 4*q
    assert surface.eulerChar() == 1-2*group['genus']
    return dict(vertices=surface.countVertices(), edges=surface.countEdges(),
                triangles=surface.size(), boundary_edges=surface.countBoundaryEdges(),
                boundary_components=surface.countBoundaryComponents(),
                genus=group['genus'], midpoint_vertices=group['f'],
                permutation_cycles=group['permutation_cycles'],
                shifted_inverse_cycles=group['shifted_inverse_cycles'])


def vertex_names(c, t):
    found = defaultdict(set)
    for i, word in enumerate(c.cells):
        for j, name in enumerate(word):
            found[name].add(t.tetrahedron(i).vertex(j).index())
    assert all(len(ids) == 1 for ids in found.values())
    result = {name: next(iter(ids)) for name, ids in found.items()}
    assert len(set(result.values())) == len(result) == t.countVertices()
    return result


def verify(q, seed, mode, native_planar=False):
    rng = random.Random(seed)
    if mode == 'noncrossing':
        rows = [[row[i] for i in range(q)] for row in [sample_row(q, rng) for _ in range(q)]]
        columns = [[row[i] for i in range(q)] for row in [sample_row(q, rng) for _ in range(q)]]
    elif mode == 'random':
        rows = [rng.sample(range(q), q) for _ in range(q)]
        columns = [rng.sample(range(q), q) for _ in range(q)]
    elif mode == 'one-crossing-row':
        rows = [list(range(q)) for _ in range(q)]
        columns = [list(range(q)) for _ in range(q)]
        rows[0] = [(i+2) % q for i in range(q)]
    elif mode == 'maximum-all-lines':
        assert q % 2 == 1
        rows = [[(i+2) % q for i in range(q)] for _ in range(q)]
        columns = [[(i+2) % q for i in range(q)] for _ in range(q)]
    else:
        raise ValueError(mode)
    c = initial_grid(q)
    initial = c.regina() if native_planar else None
    original_names = vertex_names(c, initial) if native_planar else None
    groups, specs = plan(c, q, rows, columns)
    # All page banks were selected before any changes; order may be arbitrary.
    order = list(range(len(specs)))
    rng.shuffle(order)
    insert_formally(c, groups, specs, order)
    assert len(c.cells) == 8*q*q
    raw = c.regina()
    assert raw.isValid() and raw.isOrientable() and raw.isConnected()
    raw_ids = vertex_names(c, raw)
    if native_planar:
        for index in order:
            spec = specs[index]
            native_pillow(initial, original_names, spec['core'], *spec['tips'])
        assert initial.isSphere() and raw.isoSig() == initial.isoSig()
    out, midpoints = subdivide_axes(c, groups, q)
    assert len(out.cells) == 16*q*q
    surfaces = [ribbon_surface(out, group, q) for group in groups]
    t = out.regina()
    assert t.isValid() and t.isOrientable() and t.isConnected()
    ids = vertex_names(out, t)
    row_g = [group['genus'] for group in groups[:q]]
    col_g = [group['genus'] for group in groups[q:]]
    genus = {}
    for name, index in ids.items():
        vertex = t.vertex(index)
        assert vertex.isLinkClosed() and vertex.isLinkOrientable()
        chi = vertex.linkEulerChar()
        assert chi <= 2 and chi % 2 == 0
        genus[name] = (2-chi)//2
        expected = (row_g[name-1]+row_g[name] if name < q else
                    col_g[name-q-1]+col_g[name-q] if name < 2*q else 0)
        assert genus[name] == expected
        if name in raw_ids:
            assert raw.vertex(raw_ids[name]).linkEulerChar() == chi
    assert len(ids) == q*q+2*q+sum(group['f'] for group in groups)
    by_token = defaultdict(list)
    inverse_names = {index: name for name, index in ids.items()}
    for edge in t.edges():
        a, b = [inverse_names[edge.vertex(j).index()] for j in (0, 1)]
        for token, other in [(a, b), (b, a)]:
            if 2*q <= token < 2*q+q*q:
                by_token[token].append((other, edge.degree()))
    parallel = 0
    for i in range(q):
        for j in range(q):
            token = 2*q+i*q+j
            entries = by_token[token]
            a = [(other, d) for other, d in entries if other < q]
            b = [(other, d) for other, d in entries if q <= other < 2*q]
            assert sorted(d for other, d in a) == [4, 6, 6]
            assert sorted(d for other, d in b) == [4, 6, 6]
            assert [other for other, d in a if d == 4] == [columns[j][i]]
            assert [other-q for other, d in b if d == 4] == [rows[i][j]]
            mids = [(other, d) for other, d in entries if other >= 2*q+q*q]
            assert len(mids) == 4 and all(d == 4 for other, d in mids)
            parallel += 6-len({other for other, d in a+b})
    spherical = not any(row_g+col_g)
    assert t.isSphere() == spherical
    return dict(q=q, seed=seed, mode=mode, raw_tetrahedra=raw.size(),
                subdivided_tetrahedra=t.size(), vertices=t.countVertices(),
                midpoint_vertices=len(midpoints), row_genera=row_g, column_genera=col_g,
                old_a_link_genera=[genus[i] for i in range(q)],
                old_b_link_genera=[genus[q+j] for j in range(q)],
                row_surfaces=surfaces[:q], column_surfaces=surfaces[q:],
                all_token_and_midpoint_links_spheres=True,
                target_degrees=[4, 6, 6], midpoint_degrees_per_token=[4]*4,
                parallel_token_target_edges=parallel,
                exact_face_cycle_components=True, exact_two_cone_faces=True,
                native_planar_comparison=native_planar, sphere=spherical)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output', type=Path)
    parser.add_argument('--large-q', type=int, default=16)
    args = parser.parse_args()
    trials = [(4, 119, 'noncrossing', True), (4, 0, 'one-crossing-row', False),
              (5, 0, 'maximum-all-lines', False),
              (7, 883, 'noncrossing', True), (8, 442, 'random', False),
              (args.large_q, 661, 'random', False)]
    result = {'checks': [verify(*trial) for trial in trials],
              'maximal_genus_calibration': [maximal_genus_calibration(q)
                                           for q in (3, 5, 7, 9)]}
    text = json.dumps(result, indent=2)+'\n'
    if args.output:
        args.output.write_text(text)
    print(text, end='')
