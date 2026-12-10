"""Verify the native lazy-gate compiler for arbitrary finite epoch lists.

For n >= 5, start with C4*C_n (4n tetrahedra). A singleton slit on
the OW face at site 0 creates the first gate E: initialization is 4n+2.
Each requested original site produces a fresh receipt Z by a singleton
slit on its ACTUAL OW lookup, costing two cells. Old lookup daughters
can be promoted to the newest gate; each promotion costs two cells.
The OW pillow at gate E,Z costs two, and closing an epoch of k receipts
by an E-centred star at W costs 2k. Thus, for R entries and M promotions,

                    N = 4n + 2 + 6R + 2M.

The epoch compiler alone, excluding private singleton production, costs
4R+2M. A pointer shortcut is counted as a promotion; no amortized bound
on M is asserted. The decoder reads unordered MULTISETS within epochs.
Singleton epochs therefore encode an arbitrary ordered sequence.

A SEPARATE validation below constructs a mixed-source, W-free batch.
Its seed has 10n+4 tetrahedra; k arbitrary source requests, allowing
repetitions, cost 8k including their common closing receipt. Four new
tetrahedra per request omit W. One two-cell bridge permits a SECOND
arbitrary batch on the original source tokens, again at eight cells per
request. No unlimited reset or asymptotic counting gain is asserted.

A third, separate check repeats the handoff indefinitely when each batch
selects from the COMPLETE PRECEDING OUTPUT LAYER. It uses a C5*C_n seed
of size 5n+4, costs 8R+2(b-1) for b nonempty layers, and reads exactly a
layered parent forest. It does not preserve an independent sibling order
or provide two independent parents for each output.

In a Python environment with Regina installed, run
    python -B worklogs/verify_epoch_receipt_promotions.py

The verifier also folds the actual opposite-W pairs and checks the
two-batch construction that writes source incidences away from W.
The finite checks complement the general geometric argument.
"""

from collections import Counter, defaultdict
import argparse
import json
import random

from measure_multipole_permutation_slits import Complex, EDGE, PAIRS
from measure_time_ordered_directory import pillow
from verify_interleaved_two_hub_reset import occurrence_split, R


def edge_ref(c, tet, ends):
    return tet, c.cells[tet].index(ends[0]), c.cells[tet].index(ends[1])


def physical_root(c, ref):
    t, a, b = ref
    return c.atlas()[0][6*t + EDGE[tuple(sorted((a, b)))]]


def pages(c, ref):
    """One actual face occurrence per opposite name on one physical edge."""
    t, a, b = ref
    ends = {c.cells[t][a], c.cells[t][b]}
    wanted = physical_root(c, ref)
    out = {}
    for i, vertices in enumerate(c.cells):
        if not ends <= set(vertices):
            continue
        candidate = edge_ref(c, i, tuple(ends))
        if physical_root(c, candidate) != wanted:
            continue
        for f in range(4):
            face = {v for j, v in enumerate(vertices) if j != f}
            if ends <= face:
                opposite, = face - ends
                out.setdefault(opposite, (i, f))
    return out


def native_star(c, pole, tree):
    """Compare the model with the independent native occurrence splitter."""
    assert tree
    tri = c.regina()
    frames = c.frames(pole, tree)
    at = tree[0][2][0]
    pref = at, c.cells[at].index(pole)
    old_size = len(c.cells)
    result = c.slit(pole, tree, "epoch-star")
    occurrence_split(tri, [], pref, face_frames=frames)
    assert tri.isoSig() == c.regina().isoSig()
    assert tri.isSphere()
    assert len(c.cells) == old_size + 2*len(tree)
    return result


class EpochCompiler:
    def __init__(self, sites, shortcut=False):
        assert sites >= 5
        self.c = Complex(sites)
        self.O, self.W = self.c.U, self.c.A
        self.index = self.c.link_table(self.c.V)
        self.initial_exterior = tuple(
            (i, cell, tuple(self.c.mates[i]))
            for i, cell in enumerate(self.c.cells) if self.W not in cell)
        self.gate = native_star(self.c, self.O,
                               self.c.star(self.O, self.W, [0]))
        self.gates = [self.gate]
        self.data = []
        self.birth_edges = []
        self.promotions = 0
        self.shortcuts = 0
        self.entries = 0
        self.epochs = 0
        self.shortcut = shortcut
        assert len(self.c.cells) == 4*sites + 2
        self.check_invariants()

    def later(self, names, gate):
        candidates = [g for g in self.gates
                      if g in names and self.gates.index(g) > self.gates.index(gate)]
        assert candidates, "A retired physical gate rail lost its later contact"
        return max(candidates, key=self.gates.index)

    def check_invariants(self):
        c = self.c
        assert c.link_table(c.V) == self.index
        assert tuple((i, cell, tuple(c.mates[i]))
                     for i, cell in enumerate(c.cells) if self.W not in cell
                     ) == self.initial_exterior
        roots, ends, graphs = c.atlas()
        graph, names = graphs[self.W], c.names(self.W)
        current = [r for r in graph if names[r] == self.gate]
        assert len(current) == 1, "Newest gate-W collector must be physical and unique"
        reachable = set(current)
        birth = {g: i for i, g in enumerate(self.gates)}
        for gate in reversed(self.gates[:-1]):
            for r in graph:
                if names[r] == gate and any(
                        v in reachable and names[v] in birth
                        and birth[names[v]] > birth[gate] for v, _ in graph[r]):
                    reachable.add(r)
        for r in graph:
            if names[r] != self.O:
                continue
            if any(names[v] < c.sites for v, _ in graph[r]):
                assert any(v in reachable for v, _ in graph[r]), (
                    "Original-site OW lookup has no increasing actual gate route", r)
        for occurrences in self.birth_edges:
            assert len({roots[6*t + EDGE[tuple(sorted((a, b)))]]
                        for t, a, b in occurrences}) == 1
        assert all(len(set(cell)) == 4 for cell in c.cells)

    def promote(self, lookup):
        """Promote one actual OW; optional jumps compress older gate rails."""
        c = self.c
        choices = pages(c, lookup)
        old = max((g for g in self.gates if g in choices), key=self.gates.index)
        while old != self.gate:
            old_page = pages(c, lookup)[old]
            rail = edge_ref(c, old_page[0], (old, self.W))
            parent_pages = pages(c, rail)
            parent = self.later(parent_pages, old)
            if self.shortcut and parent != self.gate:
                # EWH and HWJ -> EWJ, leaving this physical EW intact.
                junction = parent_pages[parent]
                parent_rail = edge_ref(c, junction[0], (parent, self.W))
                higher_pages = pages(c, parent_rail)
                higher = self.later(higher_pages, parent)
                pillow(c, parent_rail, junction, higher_pages[higher], native=True)
                self.shortcuts += 1
            else:
                # OWE and EWH -> OWH; the old OW edge is unchanged.
                pillow(c, rail, old_page, parent_pages[parent], native=True)
                old = parent
            self.promotions += 1
        assert self.gate in pages(c, lookup)

    def epoch(self, values):
        assert values and all(0 <= x < self.c.sites for x in values)
        c, zs = self.c, []
        for value in values:
            tree = c.star(self.O, self.W, [value])
            assert tree is not None
            lookup = edge_ref(c, tree[0][2][0], (self.O, self.W))
            before = len(c.cells)
            z = native_star(c, self.O, tree)
            assert len(c.cells) == before + 2
            assert z in pages(c, lookup)  # Singleton leaves this edge unsplit.
            self.promote(lookup)
            contacts = pages(c, lookup)
            pillow(c, lookup, contacts[self.gate], contacts[z], native=True)
            zs.append(z)
            self.data.append(z)
            self.entries += 1
            self.check_invariants()
        old_gate = self.gate
        tree = c.star(old_gate, self.W, zs)
        assert tree is not None
        self.gate = native_star(c, old_gate, tree)
        self.gates.append(self.gate)
        # Mark the actual birth edge, not all edges with these true endpoints.
        roots = c.atlas()[0]
        occurrences = [(i, a, b) for i, cell in enumerate(c.cells)
                       for a, b in PAIRS
                       if {cell[a], cell[b]} == {old_gate, self.gate}]
        assert occurrences and len({roots[6*i + EDGE[a, b]]
                                    for i, a, b in occurrences}) == 1
        self.birth_edges.append(occurrences)
        self.epochs += 1
        self.check_invariants()
        assert len(c.cells) == 4*c.sites + 2 + 6*self.entries + 2*self.promotions

    def snapshot(self, seed):
        """Final marked incidences, with independently shuffled vertex/edge IDs."""
        c, rng = self.c, random.Random(seed)
        vertices = list(range(c.next_vertex))
        renamed = vertices[:]
        rng.shuffle(renamed)
        rename = dict(zip(vertices, renamed))
        roots, ends, _ = c.atlas()
        edge_ids = list(ends)
        shuffled = list(range(len(edge_ids)))
        rng.shuffle(shuffled)
        eid = dict(zip(edge_ids, shuffled))
        triangles = [tuple(rename[v] for j, v in enumerate(cell) if j != f)
                     for i, cell in enumerate(c.cells) for f in range(4)
                     if (i, f) < c.mates[i][f]]
        rng.shuffle(triangles)
        marked_edges = set()
        for occurrences in self.birth_edges:
            t, a, b = occurrences[0]
            marked_edges.add(eid[roots[6*t + EDGE[a, b]]])
        return dict(triangles=triangles,
                    edges={eid[r]: tuple(rename[v] for v in pair) for r, pair in ends.items()},
                    birth_edges=marked_edges,
                    gates={rename[g] for g in self.gates},
                    data={rename[z] for z in self.data},
                    index=rename[c.V], origin=rename[0], successor=rename[1],
                    first_gate=rename[self.gates[0]])


def decode(snapshot):
    """No execution history, numerical gate names, or within-epoch order."""
    link = defaultdict(set)
    for triangle in snapshot["triangles"]:
        if snapshot["index"] in triangle:
            a, b = [v for v in triangle if v != snapshot["index"]]
            link[a].add(b)
            link[b].add(a)
    n = len(link) - 2
    hubs = {v for v in link if len(link[v]) == n}
    assert n >= 5 and len(hubs) == 2
    sites = set(link) - hubs
    assert len(sites) == n and all(len(link[v] & sites) == 2 for v in sites)
    order = [snapshot["origin"], snapshot["successor"]]
    assert order[1] in link[order[0]] & sites
    while True:
        nxt, = (link[order[-1]] & sites) - {order[-2]}
        if nxt == order[0]:
            break
        assert nxt not in order
        order.append(nxt)
    assert set(order) == sites
    site_number = {v: i for i, v in enumerate(order)}
    path_graph = defaultdict(set)
    for e in snapshot["birth_edges"]:
        a, b = snapshot["edges"][e]
        assert a in snapshot["gates"] and b in snapshot["gates"]
        path_graph[a].add(b)
        path_graph[b].add(a)
    gate_order = [snapshot["first_gate"]]
    assert len(path_graph[gate_order[0]]) == 1
    previous = None
    while True:
        choices = path_graph[gate_order[-1]] - {previous}
        if not choices:
            break
        nxt, = choices
        previous = gate_order[-1]
        assert nxt not in gate_order
        gate_order.append(nxt)
    assert set(gate_order) == snapshot["gates"]
    gate_number = {v: i for i, v in enumerate(gate_order)}
    neighbours = defaultdict(set)
    for a, b in snapshot["edges"].values():
        neighbours[a].add(b)
        neighbours[b].add(a)
    result = [Counter() for _ in gate_order[:-1]]
    for z in snapshot["data"]:
        site, = neighbours[z] & sites
        left, right = sorted(gate_number[g] for g in neighbours[z] & snapshot["gates"])
        assert right == left + 1
        result[left][site_number[site]] += 1
    assert all(result)
    return result


def reverse_fold_check(compiler, policy):
    """Recover opposite-W pairings from the final abstract parameter cone.

    No construction move is undone. First copy only W-containing cells and
    their faces containing W. This is the abstract cone on the actual W link.
    Its boundary faces opposite W have the prescribed final pairing. Fold
    a prescribed pair exactly when its affine gluing fixes a shared current
    boundary edge pointwise. Round order may temporarily pinch vertices;
    those intermediate quotients are NOT asserted to be manifolds or balls.

    Reverse order selects the newest eligible pair (by cell birth indices).
    Its intermediate ball statuses are tested separately, not used to choose
    a pair. Both orders must recover every pair and the original frontier.
    """
    assert policy in ("rounds", "reverse")
    c, w = compiler.c, compiler.W
    star = [i for i, cell in enumerate(c.cells) if w in cell]
    cone = R.Triangulation3()
    tets = {i: cone.newTetrahedron() for i in star}

    def gluing(i, f, j, g):
        return R.Perm4(*[g if k == f else c.cells[j].index(c.cells[i][k])
                         for k in range(4)])

    intended, frontier = [], []
    for i in star:
        opposite = c.cells[i].index(w)
        for f in range(4):
            j, g = c.mates[i][f]
            if f == opposite:
                if j in tets:
                    assert g == c.cells[j].index(w)
                    if (i, f) < (j, g):
                        intended.append((i, f, j, g))
                else:
                    frontier.append((i, f, j, g))
            else:
                assert j in tets
                if (i, f) < (j, g):
                    tets[i].join(f, tets[j], gluing(i, f, j, g))
    assert cone.isValid() and cone.isBall()
    assert len(frontier) == 2*c.sites
    assert len(intended) == 1 + 3*compiler.entries + compiler.promotions
    assert len(star) == 2*c.sites + 2*len(intended)

    def hinges(pair):
        i, f, j, g = pair
        assert tets[i].adjacentTetrahedron(f) is None
        assert tets[j].adjacentTetrahedron(g) is None
        p, result = gluing(i, f, j, g), []
        for a, b in PAIRS:
            if f in (a, b):
                continue
            one = tets[i].edge(EDGE[a, b])
            two = tets[j].edge(EDGE[tuple(sorted((p[a], p[b])))])
            if (one == two and one.isBoundary()
                    and tets[i].vertex(a) == tets[j].vertex(p[a])
                    and tets[i].vertex(b) == tets[j].vertex(p[b])):
                result.append(one.index())
        return result

    pending = sorted(intended)
    round_sizes = []
    invalid_stages = valid_nonball_stages = multiple_hinges = 0
    while pending:
        available = [pair for pair in pending if hinges(pair)]
        assert available, ("No permitted side-link fold", policy, len(pending))
        if policy == "reverse":
            # Do not search backwards past a blocked newest pair: this checks
            # the literal reverse birth/leaf order independently of rounds.
            assert available[-1] == pending[-1]
            available = [available[-1]]
        round_sizes.append(len(available))
        for pair in available:
            fixed = hinges(pair)  # Recheck even within a simultaneous round.
            assert fixed
            multiple_hinges += len(fixed) > 1
            i, f, j, g = pair
            tets[i].join(f, tets[j], gluing(i, f, j, g))
            pending.remove(pair)
            if not cone.isValid():
                invalid_stages += 1
            elif not cone.isBall():
                valid_nonball_stages += 1
    assert cone.isValid() and cone.isBall()
    if policy == "reverse":
        assert invalid_stages == valid_nonball_stages == 0
    exposed = {(i, f) for i in star for f in range(4)
               if tets[i].adjacentTetrahedron(f) is None}
    assert exposed == {(i, f) for i, f, _, _ in frontier}
    assert cone.countBoundaryTriangles() == 2*c.sites
    # All internal face maps agree with the actual final table.
    for i in star:
        for f in range(4):
            j, g = c.mates[i][f]
            if j in tets:
                assert tets[i].adjacentTetrahedron(f) == tets[j]
                assert tets[i].adjacentGluing(f) == gluing(i, f, j, g)

    # Attach precisely the original, unchanged exterior, including all its
    # physical face maps. Compare the entire table, not just its topology.
    exterior = [i for i, cell in enumerate(c.cells) if w not in cell]
    assert tuple((i, c.cells[i], tuple(c.mates[i])) for i in exterior
                 ) == compiler.initial_exterior
    for i in exterior:
        tets[i] = cone.newTetrahedron()
    for i in exterior:
        for f in range(4):
            j, g = c.mates[i][f]
            if j in star or (i, f) < (j, g):
                tets[i].join(f, tets[j], gluing(i, f, j, g))
    for i in range(len(c.cells)):
        for f in range(4):
            j, g = c.mates[i][f]
            assert tets[i].adjacentTetrahedron(f) == tets[j]
            assert tets[i].adjacentGluing(f) == gluing(i, f, j, g)
    assert cone.isSphere() and cone.isoSig() == c.regina().isoSig()
    return dict(policy=policy, recovered_pairs=len(intended),
                original_frontier_faces=len(frontier), rounds=len(round_sizes),
                round_sizes=round_sizes,
                intermediate_invalid_stages=invalid_stages,
                intermediate_valid_nonball_stages=valid_nonball_stages,
                folds_with_multiple_fixed_hinges=multiple_hinges,
                final_folded_core_is_ball=True, exact_reattached_table=True)


def run_fixture(sites, batches, shortcut):
    compiler = EpochCompiler(sites, shortcut)
    for batch in batches:
        compiler.epoch(batch)
    for seed in (0, 7, 103):
        assert decode(compiler.snapshot(seed)) == [Counter(batch) for batch in batches]
    assert compiler.c.regina().isSphere()
    folds = [reverse_fold_check(compiler, policy) for policy in ("rounds", "reverse")]
    return dict(sites=sites, epochs=len(batches), entries=compiler.entries,
                promotions=compiler.promotions, shortcuts=compiler.shortcuts,
                tetrahedra=len(compiler.c.cells), native_sphere=True,
                renumbered_inverse_checks=3, batches=batches, reverse_face_folds=folds)


def mixed_source_batch_check(sites, requests, second_requests=None):
    """A separate two-rail batch; no W-cone fold conclusion is assumed.

    Seed: run one ordinary epoch on all sites, obtaining private tokens Z_x
    and consecutive gates E,F. This costs 10n+2. Promote one original OW
    lookup to F, costing two more. There is one physical OE containing all
    Z_x and F. The OEF and OWF faces use the same physical OF.

    A request x first inserts Y in an actual OEZ_x face (+2). The OE pillow
    at Y,F (+2) produces OFY on an OF with W. The OF pillow at W,Y (+2)
    puts Y on the same physical WF used by every request. Both OE daughters
    retain F; both OF daughters retain W. Thus repeated source choices and
    unused sources remain available. The first four cells omit W.

    Close using the F-centred W-star on the fresh Y vertices (+2k). The
    finite-role inverse reads the source through x--Z_x--Y and the batch
    through its closing receipt. It does not recover within-batch order.

    For a second batch, let G be the first closing receipt. The first OE
    pillow's FY edge survives both OF(W,Y) and the closure, carrying EFY
    and FGY. A pillow FY(E,G) costs two and places EFG on intact EF and FG.
    The same lemma now has (A,B,C,D)=(F,E,G,W), with source bank EF, gate G,
    and one physical GW collector. Both batches still use the original Z_x.
    """
    assert sites >= 5 and requests
    assert all(0 <= x < sites for x in requests)
    if second_requests is not None:
        assert second_requests and all(0 <= x < sites for x in second_requests)
    seed = EpochCompiler(sites)
    seed.epoch(list(range(sites)))
    c, o, w = seed.c, seed.O, seed.W
    e, f = seed.gates
    assert seed.promotions == 0 and len(c.cells) == 10*sites + 2
    lookup = edge_ref(c, c.star(o, w, [0])[0][2][0], (o, w))
    seed.promote(lookup)
    assert seed.promotions == 1 and len(c.cells) == 10*sites + 4
    seed_size = len(c.cells)
    sources = seed.data[:]

    def actual_edges(a, b):
        refs = [edge_ref(c, i, (a, b)) for i, cell in enumerate(c.cells)
                if {a, b} <= set(cell)]
        return {physical_root(c, ref): ref for ref in refs}

    original_source_refs = {}
    for x, z in enumerate(sources):
        refs = [edge_ref(c, i, (x, z)) for i, cell in enumerate(c.cells)
                if {x, z} <= set(cell)]
        assert refs and len({physical_root(c, ref) for ref in refs}) == 1
        original_source_refs[x] = refs
    assert len(actual_edges(o, e)) == 1
    first_bank = next(iter(actual_edges(o, e).values()))
    assert set(sources + [f]) <= pages(c, first_bank).keys()

    def run_batch(a, b, gate, collector, values):
        outputs, collector_refs, gate_output_refs = [], [], []
        start = len(c.cells)
        for x in values:
            z = sources[x]
            bank = next(ref for ref in actual_edges(a, b).values()
                        if z in pages(c, ref))
            assert gate in pages(c, bank)
            face = pages(c, bank)[z]
            t, _ = face
            edge_b = physical_root(c, edge_ref(c, t, (a, b)))
            edge_z = physical_root(c, edge_ref(c, t, (a, z)))
            before = len(c.cells)
            y = native_star(c, a, [(edge_b, edge_z, face)])
            assert all(w not in cell for cell in c.cells[before:])
            t = pillow(c, bank, pages(c, bank)[y], pages(c, bank)[gate],
                       native=True)
            assert all(w not in cell for cell in c.cells[t:])
            gate_output = edge_ref(c, t, (gate, y))
            gate_output_refs.append(gate_output)
            assert b in pages(c, gate_output)
            ac = edge_ref(c, t, (a, gate))
            assert {collector, y} <= pages(c, ac).keys()
            old_dc = edge_ref(c, pages(c, ac)[collector][0], (collector, gate))
            t = pillow(c, ac, pages(c, ac)[collector], pages(c, ac)[y], native=True)
            collector_refs.append(edge_ref(c, t, (collector, gate)))
            # Recompute roots: representative numbers can change after a move.
            assert physical_root(c, collector_refs[-1]) == physical_root(c, old_dc)
            assert len({physical_root(c, ref) for ref in collector_refs}) == 1
            assert y in pages(c, collector_refs[-1])
            assert physical_root(c, gate_output) == physical_root(
                c, edge_ref(c, t, (gate, y)))
            assert b in pages(c, gate_output)
            outputs.append(y)
            assert len(c.cells) == before + 6

            banks = actual_edges(a, b).values()
            assert all(gate in pages(c, ref) for ref in banks)
            assert all(any(z0 in pages(c, ref) for ref in banks) for z0 in sources)
            assert c.link_table(c.V) == seed.index
            for refs in original_source_refs.values():
                assert len({physical_root(c, ref) for ref in refs}) == 1
        assert len(c.cells) == start + 6*len(values)
        tree = c.star(gate, collector, outputs)
        assert tree is not None
        closing = native_star(c, gate, tree)
        assert len(c.cells) == start + 8*len(values)
        for ref in gate_output_refs:
            assert {b, closing} <= pages(c, ref).keys()
        return outputs, closing, gate_output_refs

    first_outputs, first_closing, first_fy = run_batch(o, e, f, w, requests)
    assert len(c.cells) == seed_size + 8*len(requests)
    batches = [(requests, first_outputs, first_closing)]
    bridge_cost = 0
    if second_requests is not None:
        assert len(actual_edges(e, f)) == 1
        ef = next(iter(actual_edges(e, f).values()))
        assert set(sources) <= pages(c, ef).keys()
        fy = first_fy[0]
        assert {e, first_closing} <= pages(c, fy).keys()
        before = len(c.cells)
        t = pillow(c, fy, pages(c, fy)[e], pages(c, fy)[first_closing], native=True)
        bridge_cost = 2
        assert len(c.cells) == before + bridge_cost
        assert physical_root(c, ef) == physical_root(c, edge_ref(c, t, (e, f)))
        fg = edge_ref(c, t, (f, first_closing))
        assert {e, w} <= pages(c, fg).keys()
        assert set(sources + [first_closing]) <= pages(c, ef).keys()
        assert len(actual_edges(w, first_closing)) == 1
        second_outputs, second_closing, _ = run_batch(
            f, e, first_closing, w, second_requests)
        batches.append((second_requests, second_outputs, second_closing))
    total_reads = sum(len(values) for values, _, _ in batches)
    assert len(c.cells) == seed_size + bridge_cost + 8*total_reads
    assert c.link_table(c.V) == seed.index and c.regina().isSphere()

    # Read only the final simple graph, finite vertex roles, and the immutable
    # rooted V-link. Independently rename all true vertices before each decode.
    for shuffle_seed in (0, 7, 103):
        names = list(range(c.next_vertex))
        random.Random(shuffle_seed).shuffle(names)
        rename = dict(enumerate(names))
        snapshot = seed.snapshot(shuffle_seed)
        # snapshot uses the same deterministic vertex renaming above.
        neighbours = defaultdict(set)
        for a, b in snapshot["edges"].values():
            neighbours[a].add(b)
            neighbours[b].add(a)
        index_link = defaultdict(set)
        for triangle in snapshot["triangles"]:
            if snapshot["index"] in triangle:
                a, b = [v for v in triangle if v != snapshot["index"]]
                index_link[a].add(b)
                index_link[b].add(a)
        hubs = {v for v in index_link if len(index_link[v]) == sites}
        site_set = set(index_link) - hubs
        order = [snapshot["origin"], snapshot["successor"]]
        while len(order) < sites:
            nxt, = (index_link[order[-1]] & site_set) - {order[-2]}
            assert nxt not in order
            order.append(nxt)
        assert order[0] in index_link[order[-1]] and set(order) == site_set
        source_roles = {rename[z] for z in sources}
        output_roles = {rename[y] for _, outputs, _ in batches for y in outputs}
        closing_order = [rename[closing] for _, _, closing in batches]
        if len(closing_order) == 2:
            assert closing_order[1] in neighbours[closing_order[0]]
        numbered = {v: i for i, v in enumerate(order)}
        recovered = [Counter() for _ in batches]
        for y in output_roles:
            z, = neighbours[y] & source_roles
            x, = neighbours[z] & site_set
            # Second-batch outputs also touch the first closing gate; use
            # the last closing gate incident with this actual output.
            epoch = max(i for i, gate in enumerate(closing_order) if gate in neighbours[y])
            recovered[epoch][numbered[x]] += 1
        assert recovered == [Counter(values) for values, _, _ in batches]
    return dict(sites=sites, requests=requests, seed_tetrahedra=seed_size,
                second_requests=second_requests, bridge_tetrahedra=bridge_cost,
                batch_tetrahedra=8*total_reads, tetrahedra=len(c.cells),
                new_tetrahedra_omitting_W=4*total_reads + bridge_cost, native_sphere=True,
                one_physical_collector_per_batch=True, immutable_V_link=True,
                all_source_choices_remain_available=True,
                renumbered_source_path_inverse_checks=3,
                scope="at most two batches; no unlimited reset asserted")


def prior_layer_handoff_check(sites, selections):
    """Parameterised native checker for the all-size preceding-layer rule.

    A,C change after each batch; B,D and the index pole Q remain fixed.
    Each selection is an index into the PRECEDING output list (the original
    sites for the first layer). These lists supply test inputs, not an
    intrinsically recovered ordering of siblings. The final inverse reads
    the parent forest and layers from finite roles and the unchanged Q link.
    """
    assert sites >= 5 and selections and all(selections)
    c = Complex(sites, extra_working_pole=True)
    a, b, gate, d, q = c.U, c.A, c.C, c.B, c.V
    index = c.link_table(q)

    def actual_edges(u, v):
        refs = [edge_ref(c, i, (u, v)) for i, cell in enumerate(c.cells)
                if {u, v} <= set(cell)]
        return {physical_root(c, ref): ref for ref in refs}

    # Two native pillows initialise ABC and ACD without touching the Q star.
    bx = next(iter(actual_edges(b, 0).values()))
    t = pillow(c, bx, pages(c, bx)[a], pages(c, bx)[gate], native=True)
    cx = edge_ref(c, t, (gate, 0))
    t = pillow(c, cx, pages(c, cx)[a], pages(c, cx)[d], native=True)
    assert len(c.cells) == 5*sites + 4
    assert d in pages(c, edge_ref(c, t, (a, gate)))
    assert c.link_table(q) == index
    parents = list(range(sites))
    gates, records = [gate], []
    for layer, choices in enumerate(selections):
        assert all(0 <= i < len(parents) for i in choices)
        outputs, gate_output_refs, collector_refs = [], [], []
        start = len(c.cells)
        assert len(actual_edges(a, b)) == 1
        source_bank = next(iter(actual_edges(a, b).values()))
        assert set(parents + [gate]) <= pages(c, source_bank).keys()
        for i in choices:
            parent = parents[i]
            bank = next(ref for ref in actual_edges(a, b).values()
                        if parent in pages(c, ref))
            face = pages(c, bank)[parent]
            t, _ = face
            rb = physical_root(c, edge_ref(c, t, (a, b)))
            rp = physical_root(c, edge_ref(c, t, (a, parent)))
            child = native_star(c, a, [(rb, rp, face)])
            t = pillow(c, bank, pages(c, bank)[child], pages(c, bank)[gate], native=True)
            gate_output_refs.append(edge_ref(c, t, (gate, child)))
            ac = edge_ref(c, t, (a, gate))
            assert d in pages(c, ac)
            t = pillow(c, ac, pages(c, ac)[d], pages(c, ac)[child], native=True)
            collector_refs.append(edge_ref(c, t, (d, gate)))
            assert len({physical_root(c, ref) for ref in collector_refs}) == 1
            outputs.append(child)
            records.append((parent, child))
            assert all(gate in pages(c, ref) for ref in actual_edges(a, b).values())
            assert all(any(z in pages(c, ref) for ref in actual_edges(a, b).values())
                       for z in parents)
        closing = native_star(c, gate, c.star(gate, d, outputs))
        assert len(c.cells) == start + 8*len(choices)
        assert len(actual_edges(b, gate)) == 1
        next_bank = next(iter(actual_edges(b, gate).values()))
        assert set(outputs) <= pages(c, next_bank).keys()
        for ref in gate_output_refs:
            assert {b, closing} <= pages(c, ref).keys()
        gates.append(closing)
        if layer+1 < len(selections):
            # A leaf's old CY survives, so this uses the ACTUAL two faces.
            cy = gate_output_refs[-1]
            t = pillow(c, cy, pages(c, cy)[b], pages(c, cy)[closing], native=True)
            assert physical_root(c, next_bank) == physical_root(c, edge_ref(c, t, (b, gate)))
            assert {b, d} <= pages(c, edge_ref(c, t, (gate, closing))).keys()
            assert closing in pages(c, next_bank)
            a, gate, parents = gate, closing, outputs
        assert c.link_table(q) == index

    entries = sum(map(len, selections))
    expected = 5*sites + 4 + 8*entries + 2*(len(selections)-1)
    assert len(c.cells) == expected and c.regina().isSphere()
    outputs = {y for _, y in records}
    data = set(range(sites)) | outputs
    actual_data_edges = {frozenset((u, v)) for cell in c.cells for u, v in
                         ((cell[i], cell[j]) for i, j in PAIRS)
                         if u in data and v in data}
    rim = {frozenset((i, (i+1) % sites)) for i in range(sites)}
    assert actual_data_edges == rim | {frozenset(pair) for pair in records}

    for shuffle_seed in (0, 7, 103):
        names = list(range(c.next_vertex))
        random.Random(shuffle_seed).shuffle(names)
        rename = dict(enumerate(names))
        neighbours, index_link = defaultdict(set), defaultdict(set)
        for cell in c.cells:
            for i, j in PAIRS:
                u, v = rename[cell[i]], rename[cell[j]]
                neighbours[u].add(v)
                neighbours[v].add(u)
            if q in cell:
                others = [rename[x] for x in cell if x != q]
                for i in range(3):
                    for j in range(i):
                        index_link[others[i]].add(others[j])
                        index_link[others[j]].add(others[i])
        hubs = {v for v in index_link if len(index_link[v]) == sites}
        roots = set(index_link) - hubs
        root_order = [rename[0], rename[1]]
        while len(root_order) < sites:
            nxt, = (index_link[root_order[-1]] & roots) - {root_order[-2]}
            assert nxt not in root_order
            root_order.append(nxt)
        assert set(root_order) == roots and root_order[0] in index_link[root_order[-1]]
        gate_roles = {rename[g] for g in gates}
        gate_path = [rename[gates[0]]]
        while len(gate_path) < len(gates):
            candidates = neighbours[gate_path[-1]] & gate_roles
            if len(gate_path) > 1:
                candidates -= {gate_path[-2]}
            nxt, = candidates
            assert nxt not in gate_path
            gate_path.append(nxt)
        assert gate_path == [rename[g] for g in gates]
        gate_number = {g: i for i, g in enumerate(gate_path)}
        output_roles = {rename[y] for y in outputs}
        level = {x: 0 for x in roots}
        for y in output_roles:
            level[y] = max(gate_number[g] for g in neighbours[y] & gate_roles)
        recovered = set()
        for y in output_roles:
            parent, = {z for z in neighbours[y] & (roots | output_roles)
                       if level[z] == level[y]-1}
            recovered.add((parent, y))
        assert recovered == {(rename[x], rename[y]) for x, y in records}
    return dict(sites=sites, layer_widths=list(map(len, selections)), entries=entries,
                seed_tetrahedra=5*sites+4, handoff_tetrahedra=2*(len(selections)-1),
                tetrahedra=expected, native_sphere=True, immutable_index_link=True,
                exact_induced_parent_forest=True, renumbered_forest_inverse_checks=3,
                scope="previous-layer parents; no sibling order or second independent parent")


def main():
    if not __debug__:
        raise RuntimeError("Run without -O: this verifier requires assertions")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", help="Optional JSON result path")
    args = parser.parse_args()
    fixtures = []
    for n, epochs, width, shortcut in ((6, 4, 2, False), (8, 6, 3, False),
                                       (12, 8, 3, True)):
        rng = random.Random(31+n)
        batches = [[rng.randrange(n) for _ in range(width)] for _ in range(epochs)]
        fixtures.append(run_fixture(n, batches, shortcut))
    fixtures.append(run_fixture(5, [[0], [4], [1], [4], [3], [0]], True))
    assert sum(f["shortcuts"] for f in fixtures) > 0
    mixed_batches = [mixed_source_batch_check(n, requests, second) for n, requests, second in
                     ((5, [3], [0, 4, 3, 0]),
                      (7, [6, 1, 6, 3, 0, 4, 2, 5, 1], [5, 0, 6, 5, 2, 1]),
                      (8, [0, 7, 0, 6, 1, 5, 2, 4, 3, 7, 6, 0], [3, 3, 7, 0, 6]))]
    prior_layers = [prior_layer_handoff_check(n, selections) for n, selections in
                    ((5, [[4, 0, 2], [1, 0, 2, 1, 1], [4, 0], [1, 0, 1, 0], [3, 1, 0]]),
                     (6, [[5, 1], [1], [0, 0, 0], [2, 0]]),
                     (5, [[0, 4, 0, 3]]))]
    result = dict(status="PASS", scope="finite native checks; no bound on promotions",
                  initialization="4n+2", private_production="2 cells per entry",
                  epoch_compiler="4R+2M", total="4n+2+6R+2M", fixtures=fixtures,
                  separate_W_free_mixed_source_batches=mixed_batches,
                  repeatable_previous_layer_handoffs=prior_layers)
    encoded = json.dumps(result, indent=2)
    if args.output:
        with open(args.output, "w") as stream:
            stream.write(encoded + "\n")
    print(encoded)


if __name__ == "__main__":
    main()
