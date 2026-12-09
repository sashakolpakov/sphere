"""Check the whole-bank transfer; this does not merge internal rails."""
from collections import defaultdict
from itertools import combinations
from pathlib import Path
import importlib.util
import json
import regina

spec = importlib.util.spec_from_file_location('blocks', Path(__file__).with_name('selected-seed-terminal-transfer-check.py'))
blocks = importlib.util.module_from_spec(spec)
spec.loader.exec_module(blocks)
Block = blocks.Block

def build(n, output=False):
    labels = dict(R='12XY', KX='V12X', KY='V12Y', M0='bV1X', M1='bV2X', M2='bV2Y', M3='bV1Y')
    joins = [('R','R','1XY','2XY'), ('R','KX','12X','12X'), ('R','KY','12Y','12Y'), ('KX','KY','V12','V12'), ('M0','M1','b1X','b2X'), ('M2','M3','b2Y','b1Y')]
    for i,s,x in [(0,'1','X'),(1,'2','X'),(2,'2','Y'),(3,'1','Y')]:
        joins.append(('M'+str(i),'K'+x,'V'+s+x,'V'+s+x))
    prev = 'M1'
    tags = 'ABCDEFGHIJKLMNOPQRSTWZ'
    assert 0 <= n <= len(tags)
    for i,z in enumerate(tags[:n]):
        l,r = 'L'+str(i),'T'+str(i)
        labels[l] = labels[r] = 'bV2'+z
        joins.extend([(l,r,'b2'+z,'b2'+z),(l,r,'V2'+z,'V2'+z),(prev,l,'bV2','bV2')])
        prev = r
    joins.append((prev,'M2','bV2','bV2'))
    rename = str.maketrans('12','34') if output else {}
    q = Block({k:v.translate(rename) for k,v in labels.items()})
    for l,r,f,g in joins:
        q.join(l,r,f.translate(rename),g.translate(rename))
    q.add({'H':'bV13'})
    q.join('H','M3' if output else 'M0','bV3' if output else 'bV1')
    return q

def boundary(q):
    faces, verts, dirs = {}, defaultdict(set), defaultdict(set)
    for name,t in q.tets.items():
        c = q.labels[name]
        for opp in range(4):
            if t.adjacentTetrahedron(opp) is not None: continue
            ids = [i for i in range(4) if i != opp]
            f = ''.join(sorted(c[i] for i in ids))
            role = {'3Vb':'left','1Vb':'right'}.get(f, 'helper-'+f if name == 'H' else 'owner-'+name)
            assert role not in faces
            faces[role] = f
            for i in ids: verts[t.vertex(i).index()].add((role,c[i]))
            for i,j in combinations(ids,2):
                k = regina.Edge3.edgeNumber[i][j]
                e,p = t.edge(k).index(),t.edgeMapping(k)
                x,y = c[p[0]],c[p[1]]
                dirs[e,0].add((role,x+y)); dirs[e,1].add((role,y+x))
    return faces, frozenset(map(frozenset,verts.values())), frozenset(map(frozenset,dirs.values()))

def check(n):
    p,q = build(n),build(n,True)
    for x in [p,q]:
        assert x.tri.isValid() and x.tri.isOrientable() and x.tri.isBall()
        e = x.tets['R'].edge(regina.Edge3.edgeNumber[2][3])
        assert e.degree() == 1 and not e.isBoundary()
        assert {e.vertex(i).index() for i in range(2)} == {x.tets['M0'].vertex(3).index(),x.tets['M2'].vertex(3).index()}
    assert p.tri.size() == q.tri.size() == 8+2*n
    assert boundary(p) == boundary(q)
    return {'live_cards':n,'tetrahedra_each':p.tri.size(),'boundary_matches':True,'rank_preserved':True,'input':p.tri.isoSig(),'output':q.tri.isoSig()}

if __name__ == '__main__':
    print(json.dumps({'scope':'Whole-bank apex transfer, no rail merger','checks':[check(n) for n in (0,1,2,5,10)]},indent=2))
