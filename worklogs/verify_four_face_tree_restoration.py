"""Native four-face restoration on one fixed path and one fixed fork."""
from collections import defaultdict
import regina as R
from verify_stellar_router_pooling import State, v, e, pick_edge, edge_faces, EN
from verify_local_archive_export import old_merge


def cut_cycle(t, at, faces):
    """Split at along a link cycle, matching physical radial directions."""
    pole = v(t, at)
    corners = [(i,a) for i,tet in enumerate(t.tetrahedra()) for a in range(4)
               if tet.vertex(a).index() == pole]
    records=[]; used=set()
    for i,f in faces:
        tet=t.tetrahedron(i)
        assert tet.triangle(f).index() not in used
        used.add(tet.triangle(f).index())
        a,=[j for j in range(4) if j!=f and tet.vertex(j).index()==pole]
        x,y=[j for j in range(4) if j not in (f,a)]
        records.append((i,f,a,x,y,tet.adjacentTetrahedron(f).index(),
                        tet.adjacentGluing(f),tet.edge(EN[a][x]).index(),
                        tet.edge(EN[a][y]).index()))
    for i,f,*_ in records:t.tetrahedron(i).unjoin(f)
    parts={v(t,ref) for ref in corners}
    assert len(parts)==2,parts
    lo,hi=sorted(parts); sides=defaultdict(list)
    banks={(i,f):0 if v(t,(i,a))==lo else 1 for i,f,a,*_ in records}
    for i,f,a,x,y,nei,perm,ex,ey in records:
        old=t.tetrahedron(i); bank=banks[i,f]
        k=t.size(); p=t.newTetrahedron()
        order=[None]*4
        order[bank]=a;order[1-bank]=f;order[2]=x;order[3]=y
        p.join(1-bank,old,R.Perm4(*order))
        other=[None]*4
        other[1-bank]=perm[a];other[bank]=perm[f]
        other[2]=perm[x];other[3]=perm[y]
        p.join(bank,t.tetrahedron(nei),R.Perm4(*other))
        sides[ex].append((k,3,2));sides[ey].append((k,2,3))
    for group in sides.values():
        assert len(group)==2,group
        (i,f,x),(j,g,y)=group
        perm=[0,1,None,None];perm[x]=y;perm[f]=g
        t.tetrahedron(i).join(f,t.tetrahedron(j),R.Perm4(*perm))
    assert t.isValid() and t.isClosed() and t.isOrientable()
    descendants={v(t,ref) for ref in corners}
    assert len(descendants)==2
    return descendants


def helper_circuit(s,helper):
    aid,rid,tid=[v(s.t,s.vr[z]) for z in ('A','T0',helper)]
    candidates=defaultdict(list)
    for face in s.t.triangles():
        ids=[face.vertex(j).index() for j in range(3)]
        if tid not in ids:continue
        for fixed,excluded in ((aid,rid),(rid,aid)):
            if fixed not in ids or excluded in ids:continue
            rest=[j for j in ids if j not in (fixed,tid)]
            if len(rest)!=1 or rest[0] not in s.working:continue
            em=face.embedding(0)
            candidates[rest[0]].append((em.simplex().index(),em.face()))
    full=[(u,fs) for u,fs in candidates.items() if len(fs)==4]
    assert len(full)==1,(helper,candidates)
    u,fs=full[0]; radials=defaultdict(int)
    for i,f in fs:
        tet=s.t.tetrahedron(i)
        a,=[j for j in range(4) if j!=f and tet.vertex(j).index()==u]
        for j in range(4):
            if j not in (a,f):radials[tet.edge(EN[a][j]).index()]+=1
    assert len(radials)==4 and set(radials.values())=={2}
    assert sum({s.t.edge(z).vertex(j).index() for j in (0,1)}=={u,tid}
               for z in radials)==2
    return u,fs


def fixture(edges,count,selected,return_state=False,initial=None):
    s=State(count) if initial is None else initial
    aid=v(s.t,s.vr['A']); initial_table={}
    for tet in s.t.tetrahedra():
        aa=[j for j in range(4) if tet.vertex(j).index()==aid]
        if aa:
            a,=aa
            initial_table[tet.index()]=(a,[(f,tet.adjacentTetrahedron(f).index(),
                tuple(tet.adjacentGluing(f)[j] for j in range(4))) for f in range(4) if f!=a])
    initial_nodes=sorted({z for pair in edges for z in pair})
    saved_names={}
    for z in ['A']+initial_nodes+[f'X{i}' for i in range(count)]:
        target=v(s.t,s.vr[z])
        saved_names[z]=next((tet.index(),j) for tet in s.t.tetrahedra() if any(tet.vertex(k).index()==aid for k in range(4)) for j in range(4) if tet.vertex(j).index()==target)
    merge_faces=[s.triangle(['A',left,right]) for left,right in edges]
    parents={i:s.triangle(['A',f'T{i}',f'X{i}']) for i in range(count) if f'T{i}' in initial_nodes}
    helper_names=[]
    for j,(i,cs) in enumerate(merge_faces):
        p,q=old_merge(s.t,s.t.tetrahedron(i),cs)
        name=f'helper{j}';helper_names.append(name);s.vr[name]=p.index(),3
        assert p.triangle(1)==p.triangle(2) and q.triangle(1)==q.triangle(2)
        assert p.triangle(1)!=q.triangle(1)
        assert p.edge(EN[1][3])==p.edge(EN[2][3])==q.edge(EN[1][3])
        assert p.edge(EN[0][3])!=q.edge(EN[0][3])
    aid,rid=v(s.t,s.vr['A']),v(s.t,s.vr['T0'])
    assert all(v(s.t,s.vr[z])==rid for z in initial_nodes)
    s.er['axis']=pick_edge(s.t,aid,rid)
    degree,surplus=s.star('axis','A','U')
    children,words=s.last_replacement
    original_heads={i:s.t.tetrahedron(children[i][0]) for i in initial_table}
    parents={i:(children[ii][0],words[children[ii][0]].index(f'm{cs[1]}')) for i,(ii,cs) in parents.items()}
    s.working={v(s.t,s.vr['U'])}
    for helper in helper_names:helper_circuit(s,helper)
    u,fs=helper_circuit(s,helper_names[0])
    rid=v(s.t,s.vr['T0'])
    for ii,ff in fs:
        tet=s.t.tetrahedron(ii)
        us=[j for j in range(4) if j!=ff and tet.vertex(j).index()==u]
        rs=[j for j in range(4) if j!=ff and tet.vertex(j).index()==rid]
        if us and rs:
            s.er['shadow']=(ii,us[0],rs[0]);break
    for i in selected:
        ii,f,(a,b,c)=edge_faces(s.t,e(s.t,s.er['shadow']),v(s.t,s.vr[f'X{i}']))[0]
        if s.t.tetrahedron(ii).vertex(a).index()!=v(s.t,s.vr['U']):a,b=b,a
        old_merge(s.t,s.t.tetrahedron(ii),[a,b,c])
        s.working={v(s.t,s.vr['U'])}
    for helper in helper_names:helper_circuit(s,helper)
    restorations=[];pending=list(helper_names)
    while pending:
        for helper in pending:
            u,fs=helper_circuit(s,helper)
            trial=R.Triangulation3(s.t)
            at=next((i,j) for i,tet in enumerate(trial.tetrahedra()) for j in range(4)
                    if tet.vertex(j).index()==u)
            reps={w:next((i,j) for i,tet in enumerate(trial.tetrahedra()) for j in range(4)
                         if tet.vertex(j).index()==w) for w in s.working if w!=u}
            old,old_work=s.t,s.working
            try:
                fresh=cut_cycle(trial,at,fs)
                s.t=trial;s.working=fresh|{v(trial,ref) for ref in reps.values()}
                for other in pending:
                    if other!=helper:helper_circuit(s,other)
            except AssertionError:
                s.t=old;s.working=old_work
                continue
            restorations.append(helper);pending.remove(helper)
            break
        else:raise AssertionError('No intact innermost restoration')
    assert s.t.isSphere()
    parent_tips=[v(s.t,ref) for ref in parents.values()]
    assert all(tip in s.working for tip in parent_tips)
    assert len(set(parent_tips))==len(parent_tips)
    assert len(s.working)==len(initial_nodes)
    assert all(v(s.t,s.vr[f'X{i}'])==v(s.t,s.vr['T0']) for i in selected)
    assert all(v(s.t,s.vr[f'X{i}'])!=v(s.t,s.vr['T0']) for i in range(count) if i not in selected)
    original_heads={i:s.t.tetrahedron(tet.index()) for i,tet in original_heads.items()}
    aid=v(s.t,s.vr['A'])
    binid=v(s.t,s.vr['T0'])
    stable_bin=next((tet,j) for tet in s.t.tetrahedra() if all(tet.vertex(k).index()!=aid for k in range(4)) for j in range(4) if tet.vertex(j).index()==binid)
    stable_helpers={}
    for helper in helper_names:
        tid=v(s.t,s.vr[helper])
        stable_helpers[helper]=next((tet,j) for tet in s.t.tetrahedra()
            if all(tet.vertex(k).index()!=aid for k in range(4))
            for j in range(4) if tet.vertex(j).index()==tid)
    root_i=next(iter(initial_table)); root_a=initial_table[root_i][0]
    root_tet=original_heads[root_i]
    stable_parents=[(s.t.tetrahedron(ref[0]),ref[1]) for ref in parents.values()]
    flat=0
    for helper in helper_names:
        ht,hj=stable_helpers[helper]
        for remaining in (2,1):
            aa,tt=root_tet.vertex(root_a).index(),ht.vertex(hj).index()
            matches=[ed for ed in s.t.edges()
                     if {ed.vertex(j).index() for j in (0,1)}=={aa,tt}]
            assert len(matches)==remaining
            assert all(ed.degree()==2 and s.t.has20(ed) for ed in matches)
            assert s.t.move20(matches[0]); flat+=1
            assert s.t.isSphere()
    remap={tet.index():i for i,tet in original_heads.items()}
    aid=root_tet.vertex(root_a).index()
    assert sum(tet.vertex(j).index()==aid for tet in s.t.tetrahedra() for j in range(4))==len(initial_table)
    for i,(a,faces) in initial_table.items():
        tet=original_heads[i]
        assert tet.vertex(a).index()==aid
        for f,oldnei,oldperm in faces:
            assert remap[tet.adjacentTetrahedron(f).index()]==oldnei,(i,f,oldnei)
            assert tuple(tet.adjacentGluing(f)[j] for j in range(4))==oldperm,(i,f)
    assert len({tet.vertex(j).index() for tet,j in stable_parents})==len(stable_parents)
    if return_state:
        work_edges=[(original_heads[ii],cs[1],cs[2]) for ii,cs in merge_faces]
        continuation=object.__new__(State)
        continuation.t=s.t
        continuation.vr={z:(original_heads[ii].index(),j) for z,(ii,j) in saved_names.items()}
        continuation.er={}
        return s.t,work_edges,stable_bin,stable_helpers,continuation
    return dict(tree=edges,selected=selected,axis_degree=degree,midpoint_surplus=surplus,
                restoration_order=restorations,working_daughters=len(s.working),flattened_helpers=flat,exact_A_link_table=True,size=s.t.size())


if __name__=='__main__':
    print(fixture([('T0','T1'),('T1','T2'),('T2','T3')],5,[0,2,3]))
    print(fixture([('T0','W'),('W','T2'),('W','T4')],6,[0,2,4]))
