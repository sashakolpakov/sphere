"""Verify a local seed-pair write; no repeated carrier or size bound asserted."""
from pathlib import Path
import json
import importlib.util,regina
spec=importlib.util.spec_from_file_location('blocks',str(Path(__file__).with_name('selected-seed-terminal-transfer-check.py')))
mod=importlib.util.module_from_spec(spec);spec.loader.exec_module(mod);Block=mod.Block

def build():
 q=Block(dict(LA='aVsu',LB='bVsu',RA='aVsv',RB='bVsv',A0='asup',B0='bsup',A1='aspq',B1='bspq',A2='asqv',B2='bsqv',MX0='bVsX',MX1='bVsX',MY0='bVsY',MY1='bVsY',QX0='bsXp',QX1='bsXp',QY0='bsYq',QY1='bsYq',Tin='VsXY',Tout='VsXY'))
 joins=[('LA','LB','Vsu'),('RA','RB','Vsv'),('LA','RA','aVs'),('LA','A0','asu'),('LB','B0','bsu'),('RA','A2','asv'),('RB','B2','bsv'),('A0','B0','sup'),('A1','B1','spq'),('A2','B2','sqv'),('A0','A1','asp'),('A1','A2','asq'),('LB','MX0','bVs'),('MX1','MY0','bVs'),('MY1','RB','bVs'),('MX0','QX0','bsX'),('MX1','QX1','bsX'),('MY0','QY0','bsY'),('MY1','QY1','bsY'),('QX0','QX1','sXp'),('QX0','QX1','bXp'),('QY0','QY1','sYq'),('QY0','QY1','bYq'),('QX0','B0','bsp'),('QX1','B1','bsp'),('QY0','B1','bsq'),('QY1','B2','bsq'),('Tin','MX1','VsX'),('Tin','MY0','VsY'),('Tout','MX0','VsX'),('Tout','MY1','VsY'),('Tin','Tout','VXY'),('Tin','Tout','sXY')]
 for l,r,f in joins:q.join(l,r,f)
 return q
if __name__ == '__main__':
 q = build()
 t = q.tri
 assert t.isValid() and t.isOrientable() and t.isBall()
 assert t.size() == 20 and t.countBoundaryTriangles() == 14
 rank = q.tets['Tin'].edge(regina.Edge3.edgeNumber[2][3])
 assert rank.degree() == 2 and not rank.isBoundary()
 before = {'tetrahedra': t.size(), 'iso_sig': t.isoSig(), 'ball': True}
 # This internal Pachner move fixes the complete triangulated boundary.
 assert t.pachner(q.tets['Tin'].triangle(1))
 assert t.isValid() and t.isOrientable() and t.isBall()
 assert t.size() == 21 and t.countBoundaryTriangles() == 14
 x = q.tets['QX0'].vertex(2).index()
 y = q.tets['QY0'].vertex(2).index()
 v = q.tets['LA'].vertex(1).index()
 a = q.tets['LA'].vertex(0).index()
 b = q.tets['LB'].vertex(0).index()
 ranks = [e for e in t.edges()
          if {e.vertex(0).index(), e.vertex(1).index()} == {x, y}]
 assert len(ranks) == 1 and ranks[0].degree() == 1
 assert not ranks[0].isBoundary()
 rank_tet = ranks[0].embedding(0).simplex()
 rank_vertices = [rank_tet.vertex(i).index() for i in range(4)]
 assert not set(rank_vertices).intersection({a, b, v})
 print(json.dumps({
     'scope': 'A local two-seed working ball, not a repeatable arbitrary-pair operator',
     'input': before,
     'folded_rank': {'tetrahedra': t.size(), 'iso_sig': t.isoSig(),
                     'ball': True, 'rank_degree': 1,
                     'rank_tetrahedron_omits_a_b_V': True},
 }, indent=2))
