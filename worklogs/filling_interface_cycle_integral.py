"""Build the maximum-weight forest of actual shared bank intervals and apply its relative refill."""
from collections import Counter, defaultdict
from dataclasses import dataclass
from itertools import groupby

import regina as R

from fan_archive_compression import Certificate, recone_certificate
from slit_boundary_tools import extract


class Components:
    def __init__(self, vertices):
        self.parent = {v: v for v in vertices}

    def root(self, u):
        while self.parent[u] != u:
            self.parent[u] = self.parent[self.parent[u]]
            u = self.parent[u]
        return u

    def join(self, u, v):
        a, b = self.root(u), self.root(v)
        if a == b:
            return False
        self.parent[b] = a
        return True


@dataclass(frozen=True)
class SectorChart:
    row: int
    position: int
    red: tuple
    blue: tuple


@dataclass
class BankRunSystem:
    cells: set
    charts: dict
    row_cells: list
    row_stages: list
    runs: list
    initial_cuts: set
    exterior_banks: int
    closed_rows: int
    max_blue_multiplicity: int


def bank_run_system(tri, archive=None, pole=None):
    """Read actual open or circular mixed rows in an original one-pole archive.

    Protected chord sectors stay outside. Corner positions are transported through
    the actual two-red maps; inserted chord cells need not use red corners 0,1.
    Runs are triples (row, other_row, paired actual facet occurrences).
    """
    if archive is None:
        cells = {t.index() for t in tri.tetrahedra()
                 if t.description() == 'fill-fan'
                 or (t.description().startswith('chord-stage|')
                     and not t.description().endswith('|protected'))}
    else:
        cells = set(archive)
    if not cells:
        raise ValueError('The selected mixed archive is empty')
    if pole is None:
        candidates = None
        for i in sorted(cells):
            tet = tri.tetrahedron(i)
            repeated = {v for v, n in Counter(tet.vertex(k).index() for k in range(4)).items()
                        if n == 2}
            candidates = repeated if candidates is None else candidates & repeated
        if len(candidates) != 1:
            raise ValueError('Supply the true red pole for this mixed archive')
        pole, = candidates
    colours = {}
    for i in cells:
        tet = tri.tetrahedron(i)
        red = tuple(k for k in range(4) if tet.vertex(k).index() == pole)
        assert len(red) == 2
        colours[i] = red, tuple(k for k in range(4) if k not in red)

    def mate(i, f):
        t = tri.tetrahedron(i)
        assert t.adjacentTetrahedron(f) is not None
        return t.adjacentTetrahedron(f).index(), t.adjacentGluing(f)[f]

    charts, cut, rows, row_stages, closed_rows = {}, set(), [], [], 0
    for i in sorted(cells):
        if i in charts:
            continue
        component, todo, ends = set(), [i], []
        while todo:
            t = todo.pop()
            if t in component:
                continue
            component.add(t)
            for f in colours[t][1]:
                u, g = mate(t, f)
                if u in cells:
                    assert g in colours[u][1]
                    todo.append(u)
                else:
                    ends.append((t, f))
        assert len(ends) in (0, 2)
        closed_rows += int(not ends)
        start, first_incoming = min(ends) if ends else (i, colours[i][1][-1])
        if not ends:
            cut.update(((start, first_incoming), mate(start, first_incoming)))
        row, ordered = len(rows), []
        t, incoming, red = start, first_incoming, colours[start][0]
        while t not in charts:
            assert t in component and incoming in colours[t][1]
            assert set(red) == set(colours[t][0])
            outgoing, = set(colours[t][1]) - {incoming}
            charts[t] = SectorChart(row, len(ordered), red, (outgoing, incoming))
            ordered.append(t)
            gl = tri.tetrahedron(t).adjacentGluing(outgoing)
            red = tuple(gl[k] for k in red)
            t, incoming = mate(t, outgoing)
            if t not in cells:
                assert ends
                break
        if not ends:
            assert (t, incoming, red) == (start, first_incoming, colours[start][0])
        assert set(ordered) == component
        stages = {tri.tetrahedron(t).description().split('|')[1] for t in ordered
                  if tri.tetrahedron(t).description().startswith('chord-stage|')}
        assert len(stages) <= 1
        row_stages.append(int(next(iter(stages))) if stages else None)
        rows.append(ordered)

    groups = defaultdict(list)
    runs = []
    exterior = 0
    for t, chart in charts.items():
        row, pos, blue0 = chart.row, chart.position, chart.blue[0]
        for bank, f in enumerate(chart.red):
            u, g = mate(t, f)
            if u not in charts:
                exterior += 1
                continue
            if (t, f) > (u, g):
                continue
            assert (t, f) != (u, g)
            other = charts[u]
            row2, pos2, blue1 = other.row, other.position, other.blue[0]
            gl = tri.tetrahedron(t).adjacentGluing(f)
            assert g in other.red
            other_bank = other.red.index(g)
            assert gl[chart.red[1-bank]] == other.red[1-other_bank]
            assert {gl[p] for p in chart.blue} == set(other.blue)
            sign = 1 if gl[blue0] == blue1 else -1
            first, second = (row, bank), (row2, other_bank)
            occurrence = ((t, f), (u, g))
            if first == second:
                # No need to aggregate loops: their total unmatched weight is exact.
                runs.append((row, row, [occurrence]))
                continue
            if first > second:
                first, second = second, first
                j, k = pos2, pos
            else:
                j, k = pos, pos2
            groups[first, second, sign, k-sign*j].append((j, occurrence))

    for (first, second, _, _), entries in groups.items():
        ordered = sorted(entries)
        for _, group in groupby(enumerate(ordered), key=lambda item: item[1][0]-item[0]):
            runs.append((first[0], second[0], [item[1][1] for item in group]))

    multiplicity = 0
    for ordered in rows:
        counts = Counter(tri.tetrahedron(t).edge(R.Edge3.edgeNumber[charts[t].blue[0]]
                                                                  [charts[t].blue[1]]).index()
                         for t in ordered)
        multiplicity = max(multiplicity, max(counts.values()))
    assert 2*len(cells) == exterior + 2*sum(len(occ) for _, _, occ in runs)
    return BankRunSystem(cells, charts, rows, row_stages, runs, cut, exterior,
                         closed_rows, multiplicity)


def cycle_certificate(tri, archive=None, pole=None):
    """Certify a forest refill; profiles use run LENGTH as the threshold weight."""
    system = bank_run_system(tri, archive, pole)
    cells, runs, cut = system.cells, system.runs, set(system.initial_cuts)
    row_ids = list(range(len(system.row_cells)))
    exterior = system.exterior_banks

    forest = Components(row_ids)
    residual = 0
    for u, v, occ in sorted(runs, key=lambda run: len(run[2]), reverse=True):
        if not forest.join(u, v):
            residual += len(occ)
            for both in occ:
                cut.update(both)
    levels, cycle_integral, component_profiles = [], 0, []
    for threshold in range(1, max((len(occ) for _, _, occ in runs), default=0)+1):
        connected = Components(row_ids)
        heavy = [(u, v) for u, v, occ in runs if len(occ) >= threshold]
        surplus = sum(not connected.join(u, v) for u, v in heavy)
        levels.append(surplus)
        cycle_integral += surplus
        vertex_counts, edge_counts = defaultdict(int), defaultdict(int)
        for v in row_ids:
            vertex_counts[connected.root(v)] += 1
        for u, v in heavy:
            assert connected.root(u) == connected.root(v)
            edge_counts[connected.root(u)] += 1
        ranks = {c: edge_counts[c] - count + 1 for c, count in vertex_counts.items()}
        assert min(ranks.values(), default=0) >= 0 and sum(ranks.values()) == surplus
        component_profiles.append(dict(
            threshold=threshold, heavy_runs=len(heavy),
            max_component_cycle_rank=max(ranks.values(), default=0),
            row_rank_cost=sum(count*(ranks[c]+1) for c, count in vertex_counts.items())))
    assert cycle_integral == residual
    boundary = exterior + 2*len(row_ids) + 2*residual
    block, _ = extract(tri, cells, cut)
    parts = block.triangulateComponents()
    assert len(parts) == len({forest.root(v) for v in row_ids})
    assert all(p.isBall() for p in parts)
    assert block.countBoundaryTriangles() == boundary
    before, _ = extract(tri, cells, set())
    original_boundary = before.countBoundaryTriangles()
    assert original_boundary == exterior + 2*(len(row_ids)-system.closed_rows)
    cert = Certificate(cells, cut, [], True, 'maximum-weight interface forest',
                       original_boundary, boundary)
    return cert, dict(rows=len(row_ids), sectors=len(cells), runs=len(runs), exterior=exterior,
                      open_rows=len(row_ids)-system.closed_rows,
                      max_blue_multiplicity=system.max_blue_multiplicity,
                      components=len(parts), cycle_ranks=levels, cycle_integral=cycle_integral,
                      component_rank_profiles=component_profiles,
                      cone_tetrahedra=boundary)


def verify():
    from iterated_owner_resets import Carrier, advance
    schedule = [(0, 13), (2, 16), (5, 18), (1, 14), (3, 15),
                (6, 17), (4, 12), (7, 19), (8, 10), (9, 11)]
    carrier = Carrier.initial(20)
    for pair in schedule:
        carrier, _ = advance(carrier, *pair)
    cert, stats = cycle_certificate(carrier.tri)
    new, kept = recone_certificate(carrier.tri, cert)
    carrier.transport(new, lambda old: kept[old.index()]).audit()
    return stats


def verify_sparse(count=24, seed=1729):
    from iterated_owner_resets import Carrier, vertex
    from maintained_owner_routes import forward_write
    from sparse_sentinel_routes import audit

    plan = audit(count, seed, small_degree=1, dual_rank=True)
    carrier, tree = Carrier.initial(2*count), set()
    targets = [count + key for key in plan['order']]
    for source, target in enumerate(targets):
        carrier, tree, *_ = forward_write(
            carrier, tree, source, target, list(range(source+1, count)),
            targets[source+1:], source, plan['schedule'][source])
    carrier.audit()
    cert, stats = cycle_certificate(carrier.tri, pole=vertex(carrier.v))
    assert stats['open_rows'] and stats['max_blue_multiplicity'] <= 4
    new, kept = recone_certificate(carrier.tri, cert)
    carrier.transport(new, lambda old: kept[old.index()]).audit()
    stats.update(keys=count, seed=seed, policy='dual-rank sparse sentinel',
                 original_fan_length=plan['totals']['fan'],
                 internal_chords=plan['totals']['chords'],
                 fixed_tetrahedra=carrier.tri.size()-len(cert.archive))
    return stats


if __name__ == '__main__':
    import argparse, json
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--sparse', action='store_true')
    args = parser.parse_args()
    print(json.dumps(verify_sparse() if args.sparse else verify(), indent=2))
