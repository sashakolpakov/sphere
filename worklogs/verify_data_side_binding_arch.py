"""Compare fresh A-Q collapse arches at data-side physical C-w edges."""
from pathlib import Path

# Retain the verified local construction immediately before its fresh arch.
prefix = Path(__file__).with_name('verify_shared_binding_tag.py').read_text().split("s=p[1][-1];chosen=None")[0]
exec(compile(prefix, 'verify_shared_binding_tag.py:prefix', 'exec'))

base = R.Triangulation3(tri)
base_rows = [row[:] for row in rs]
data_tri = None
data_arch_options = []
tested = 0
for edge_id, edge in edge_choices(base, base_rows, 'C', w).items():
    ports = list(edge.embeddings())
    tips = [base_rows[e.simplex().index()][e.vertices()[2]] for e in ports]
    for ia, tip_a in enumerate(tips):
        if tip_a != 'A':
            continue
        for iq, tip_q in enumerate(tips):
            if tip_q != qn:
                continue
            trial = R.Triangulation3(base)
            count = trial.size()
            candidates = [(e.simplex().index(), tuple(e.vertices()[j] for j in range(4)))
                          for e in ports]
            ta, pa = candidates[ia]
            tq, pq = candidates[iq]
            assert trial.zeroTwoMove(trial.edge(edge_id), ia, iq)
            ends = {trial.tetrahedron(ta).vertex(pa[2]).index(),
                    trial.tetrahedron(tq).vertex(pq[2]).index()}
            new_cell = trial.tetrahedron(count)
            fresh, = [new_cell.edge(k) for k in range(6)
                      if {new_cell.edge(k).vertex(j).index() for j in (0, 1)} == ends]
            can = trial.hasCollapseEdge(fresh)
            result = dict(edge=edge_id, tips=tips, ports=(ia, iq), collapsible=can)
            if can:
                assert trial.collapseEdge(fresh)
                assert trial.size() == count and trial.isSphere()
                result['tetrahedra'] = trial.size()
                def directions(a, b, roles):
                    return sorted({physical_edge(trial, base_rows, t, a, b).index()
                                   for t, row in enumerate(base_rows) if {a, b, *roles} <= set(row)})
                result['Aw_active'] = directions('A', w, ['U+', r])
                result['Aw_H'] = directions('A', w, ['H'+w])
                result['Qw'] = directions(qn, w, [])
                result['Cw_active'] = directions('C', w, ['U-', r])
                result['Cw_H'] = directions('C', w, ['H'+w])
                result['AC_H'] = directions('A', 'C', ['H'+w])
                result['QC_tag'] = directions(qn, 'C', [])
                result['QC_tag_degree'] = trial.edge(result['QC_tag'][0]).degree()
                result['loops'] = [(e.index(), e.degree())
                                   for e in edge_choices(trial, base_rows, qn, 'A').values()
                                   if e.isLoop()]
                assert result['Aw_active'] == result['Aw_H'] == result['Qw']
                assert len(result['Aw_active']) == 1
                assert result['Cw_active'] == result['Cw_H']
                assert len(result['Cw_active']) == 1
                assert len(result['AC_H']) == len(result['QC_tag']) == 1
                assert result['AC_H'] != result['QC_tag']
                assert result['QC_tag_degree'] == (8 if ia < iq else 7)
                assert len(result['loops']) == 1 and result['loops'][0][1] == 7
                data_arch_options.append((R.Triangulation3(trial), [row[:] for row in base_rows]))
                if data_tri is None:
                    data_tri = trial
                    data_rows = [row[:] for row in base_rows]
                    data_arch = result.copy()
                tested += 1
            print(result, flush=True)
assert tested == 2 and data_tri is not None
