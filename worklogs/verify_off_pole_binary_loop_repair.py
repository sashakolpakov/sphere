"""A removable auxiliary loop does not restore a split lookup rail.

This checks one parameter move template, not a census. Initial private
vx edges are installed beside every source of C4*C_q. A binary gate is
externalized, one auxiliary gv daughter is collapsed, and the resulting
six-sector v-loop is removed by three 2->3 moves and one 3->2 move.
The output gate survives, but uv remains two physical edges.
"""
import json
from pathlib import Path
from collections import deque
from measure_multipole_permutation_slits import Complex,EDGE
from verify_star_edge_link_words import edge_words,audit_star,cyclic
from verify_interleaved_two_hub_reset import ed, new_pair

def edge_ref(c,i,a,b):
    return c.components()[6*i+EDGE[tuple(sorted((c.cells[i].index(a),c.cells[i].index(b))))]]

def pillow(c,axis,x,y):
    roots,words=edge_words(c); word=words[axis]
    a,b=sorted(word['ends']); assert len({a,b,x,y})==4
    ix=word['labels'].index(x);iy=word['labels'].index(y)
    assert word['labels'].count(x)==word['labels'].count(y)==1
    native=c.regina()
    i,ca,cb=word['occurrences'][0]
    points={name:next((t,cell.index(name)) for t,cell in enumerate(c.cells)
                      if name in cell) for name in (x,y)}
    new_pair(native,ed(native,i,ca,cb),points[x],points[y])
    px,py=word['pages'][ix],word['pages'][iy]
    bx=[px,c.mates[px[0]][px[1]]];by=[py,c.mates[py[0]][py[1]]]
    def bank(pair,t):return next(f for f in pair if f[0]==t)
    xcur=bank(bx,word['cells'][ix]);xprev=bank(bx,word['cells'][ix-1])
    ycur=bank(by,word['cells'][iy]);yprev=bank(by,word['cells'][iy-1])
    for i,f in bx+by:c.mates[i][f]=None
    t=len(c.cells)
    c.cells += [(a,b,x,y)]*2;c.mates += [[None]*4,[None]*4]
    c.attach((t,3),xcur);c.attach((t+1,3),xprev)
    c.attach((t,2),yprev);c.attach((t+1,2),ycur)
    c.attach((t,0),(t+1,0));c.attach((t,1),(t+1,1));c.cached=None
    assert c.regina().isoSig()==native.isoSig()
    return t

def check(q=8,parents=(0,4)):
    c=Complex(q);u,v,x=c.U,c.A,c.B
    vx={}
    for a in range(q):
        root=next(e for e,n in c.names(u).items() if n==a)
        vx[a]=pillow(c,root,v,x)
        assert c.regina().isSphere()
    a,b=parents
    root=next(e for e,n in c.names(v).items() if n==u)
    leaves=[edge_ref(c,vx[t],v,x) for t in parents]
    first=len(c.cells)
    g,_=audit_star(c,v,root,leaves,native=True)
    for t in parents:
        pillow(c,edge_ref(c,vx[t],v,x),t,g)
        assert c.regina().isSphere()
    names=c.names(g);graph=c.atlas()[2][g]
    start=next(e for e,n in names.items() if n==a)
    queue=deque([start]);prev={start:None};end=None
    while queue:
        t=queue.popleft()
        if names[t]==b:end=t;break
        for r,face in graph[t]:
            if r not in prev:
                prev[r]=(t,face);queue.append(r)
    assert end is not None
    tree=[]
    while prev[end] is not None:
        t,f=prev[end];tree.append((t,end,f));end=t
    tree=tree[::-1]
    path_names=[names[tree[0][0]]]+[names[t] for _,t,_ in tree]
    w=c.slit(g,tree,'binary-externalization')
    tri=c.regina();assert tri.isSphere()
    vg=ed(tri,first,c.cells[first].index(v),c.cells[first].index(g))
    removed={e.simplex().index() for e in vg.embeddings()}
    refs={}
    for t,cell in enumerate(c.cells):
        if t in removed:continue
        for j,name in enumerate(cell):refs.setdefault(name,(tri.tetrahedron(t),j))
    legal=tri.collapseEdge(vg,True,False)
    result=dict(q=q,parents=parents,path=path_names,added_before_collapse=len(c.cells)-6*q,
                vg_degree=vg.degree(),collapse_legal=legal)
    assert legal
    if legal:
        assert tri.collapseEdge(vg);assert tri.isSphere()
        result['after_tetrahedra']=tri.size()
        ids={name:tet.vertex(j).index() for name,(tet,j) in refs.items()}
        pair=lambda edge:frozenset(edge.vertex(i).index() for i in (0,1))
        rails={h:[e.index() for e in tri.edges() if pair(e)=={ids[u],ids[h]}] for h in (v,x)}
        result['rail_counts']={str(h):len(es) for h,es in rails.items()}
        result['w_has_surviving_cell']=w in ids
        assert w in ids
        result['w_neighbours']=[]
        for z in range(q):
            if w in ids and any(pair(e)=={ids[w],ids[z]} for e in tri.edges()):result['w_neighbours'].append(z)
        result['loops']=[dict(degree=e.degree(),can20=tri.has20(e)) for e in tri.edges() if pair(e)=={ids[v]}]
        assert result['loops']==[{'degree':6,'can20':False}]
        oldrefs={name:(tet,j) for name,(tet,j) in refs.items() if name<q+4}
        def points():
            old={name:tet.vertex(j).index() for name,(tet,j) in oldrefs.items()}
            other=set(range(tri.countVertices()))-set(old.values())
            assert len(other)==1
            old[w]=next(iter(other));return old
        ids=points()
        reverse={vertex:name for name,vertex in ids.items()}
        loop,=[e for e in tri.edges() if pair(e)=={ids[v]}]
        loop_word=[reverse[em.simplex().vertex(em.vertices()[2]).index()]
                   for em in loop.embeddings()]
        assert cyclic(loop_word)==cyclic((u,x,a,w,b,x))
        result['initial_loop_word']=loop_word
        moves=[]
        for target in (x,x,u):
            ids=points()
            loop,=[e for e in tri.edges() if pair(e)=={ids[v]}]
            chosen=None
            for f in tri.triangles():
                vv=[f.vertex(j).index() for j in range(3)]
                if sorted(vv)==sorted([ids[v],ids[v],ids[target]]) and tri.hasPachner(f):
                    assert all(ids[w] not in [em.simplex().vertex(j).index()
                               for j in range(4)] for em in f.embeddings())
                    chosen=f;break
            moves.append({'target':target,'loop_degree_before':loop.degree(),'legal':chosen is not None})
            assert chosen is not None
            assert tri.pachner(chosen);assert tri.isSphere()
        ids=points();loop,=[e for e in tri.edges() if pair(e)=={ids[v]}]
        moves.append({'last_loop_degree':loop.degree(),'loop_32_legal':tri.hasPachner(loop)})
        assert loop.degree()==3 and tri.hasPachner(loop)
        assert tri.pachner(loop) and tri.isSphere()
        ids=points();result['repair_moves']=moves
        result['repair_rail_counts']={str(h):sum(pair(e)=={ids[u],ids[h]} for e in tri.edges()) for h in(v,x)}
        result['repair_w_neighbours']=[z for z in range(q) if any(pair(e)=={ids[w],ids[z]} for e in tri.edges())]
        result['repair_size']=tri.size()
        assert result['repair_rail_counts']=={str(v):2,str(x):1}
        assert result['repair_w_neighbours']==list(parents)
        assert tri.size()==6*q+8
        assert not [e for e in tri.edges() if pair(e)=={ids[v]}]
        # The original ux rail remains one actual edge with every old
        # source lookup; repaired gate w has not been registered on it.
        rail,=[e for e in tri.edges() if pair(e)=={ids[u],ids[x]}]
        contacts=set()
        for f in tri.triangles():
            if any(f.edge(j).index()==rail.index() for j in range(3)):
                contacts.update(f.vertex(j).index() for j in range(3))
        assert {ids[z] for z in range(q)}<=contacts
        result['old_inputs_on_surviving_ux']=q
        result['new_gate_on_ux']=ids[w] in contacts
        assert not result['new_gate_on_ux']
    return result

if __name__=='__main__':
    import argparse
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output',type=Path)
    args=parser.parse_args()
    result=json.dumps([check()],indent=2)+'\n'
    if args.output:args.output.write_text(result)
    print(result,end='')
