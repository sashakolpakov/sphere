"""Actual cap conversion, partial-wall fusion, and trivial closed-row deletion."""
from verify_stellar_router_pooling import State,v,e,pick_edge,EN
from verify_cloned_shadow_tree_pooling import triangle,collapse
from verify_local_archive_export import close_strip


def mutate(s,doomed,action,drop=()):
    vr={}
    for z,ref in s.vr.items():
        target=v(s.t,ref)
        vr[z]=next((tet,j) for tet in s.t.tetrahedra() if tet.index() not in doomed
                   for j in range(4) if tet.vertex(j).index()==target)
    er={}
    for z,ref in s.er.items():
        if z in drop:continue
        ed=e(s.t,ref)
        em=next(em for em in ed.embeddings() if em.simplex().index() not in doomed)
        er[z]=em.simplex(),em.vertices()[0],em.vertices()[1]
    assert action()
    s.vr={z:(tet.index(),j) for z,(tet,j) in vr.items()}
    s.er={z:(tet.index(),a,b) for z,(tet,a,b) in er.items()}
    assert s.t.isValid() and s.t.isSphere()


def convert(s,names,key):
    i,cs=triangle(s.t,[v(s.t,s.vr[z]) for z in names])
    f,=set(range(4))-set(cs)
    face=s.t.tetrahedron(i).triangle(f)
    doomed={em.simplex().index() for em in face.embeddings()}
    assert len(doomed)==2 and s.t.hasPachner(face)
    mutate(s,doomed,lambda:s.t.pachner(face))
    tet=s.t.tetrahedron(s.t.size()-1)
    s.er[key]=(tet.index(),0,1)
    assert {tet.vertex(j).index() for j in (0,1)}=={v(s.t,s.vr['l']),v(s.t,s.vr['r'])}


def flat(s,key):
    edge=e(s.t,s.er[key]);degree=edge.degree();allowed=s.t.has20(edge)
    print('FLATTEN',key,degree,allowed)
    assert degree==2 and allowed
    doomed={em.simplex().index() for em in edge.embeddings()}
    mutate(s,doomed,lambda:s.t.move20(edge),drop=(key,))


def initialise():
    t,rows,_=close_strip([3,1,4])
    s=object.__new__(State);s.t=t;s.vr={};s.er={}
    for i,row in enumerate(rows):
        for j,z in enumerate(row):s.vr.setdefault(z,(i,j))
    for z,old in [('A','P'),('X','W'),('Y','W0'),('Q','T'),('l','v0'),('r','v3')]:
        s.vr[z]=s.vr[old]
    convert(s,['Q','X','Y'],'wall')
    i,cs=triangle(s.t,[v(s.t,s.vr[z]) for z in ('A','X','Y')])
    s.er['live']=(i,cs[1],cs[2])
    assert e(s.t,s.er['live']).degree()==3
    assert e(s.t,s.er['wall']).degree()==3
    return s


def clone(s,name,new):
    s.er['radial']=pick_edge(s.t,v(s.t,s.vr['A']),v(s.t,s.vr[name]))
    s.star('radial','A',new)
    del s.er['radial']


def partial(s,k):
    s.er['shadow']=s.er['live'];del s.er['live']
    s.vr[f'R{k}']=s.vr['X']
    clone(s,'X',f'X{k}')
    convert(s,[f'R{k}',f'X{k}','Y'],'newwall')
    assert e(s.t,s.er['wall'])!=e(s.t,s.er['newwall'])
    flat(s,'shadow')
    assert e(s.t,s.er['wall'])==e(s.t,s.er['newwall'])
    del s.er['newwall']
    s.vr['X']=s.vr[f'X{k}']
    i,cs=triangle(s.t,[v(s.t,s.vr[z]) for z in ('A','X','Y')])
    s.er['live']=(i,cs[1],cs[2])
    assert e(s.t,s.er['live']).degree()==3
    print('PARTIAL',k,'wall_degree',e(s.t,s.er['wall']).degree(),'guard_axis_collapsible',s.t.hasCollapseEdge(e(s.t,s.er['wall'])),'size',s.t.size())


def full(s,k):
    s.er['shadow']=s.er['live'];del s.er['live']
    s.vr[f'R{k}']=s.vr['X']
    clone(s,'X',f'X{k}');clone(s,'Y',f'Y{k}')
    print('FULL_SHADOW',e(s.t,s.er['shadow']).degree(),s.t.hasCollapseEdge(e(s.t,s.er['shadow'])))
    collapse(s,'shadow')
    assert v(s.t,s.vr['X'])==v(s.t,s.vr['Y'])
    convert(s,[f'R{k}',f'X{k}',f'Y{k}'],'newwall')
    old=e(s.t,s.er['wall'])
    print('CLOSED_ROW',old.degree(),s.t.has20(old),'new_distinct',old!=e(s.t,s.er['newwall']))
    if old.degree()==2:flat(s,'wall')
    else:
        assert not s.t.has20(old)
        s.er[f'closed{k}']=s.er.pop('wall')
    s.er['wall']=s.er.pop('newwall')
    s.vr['X']=s.vr[f'X{k}'];s.vr['Y']=s.vr[f'Y{k}']
    i,cs=triangle(s.t,[v(s.t,s.vr[z]) for z in ('A','X','Y')])
    s.er['live']=(i,cs[1],cs[2])
    assert e(s.t,s.er['live']).degree()==3 and e(s.t,s.er['wall']).degree()==3
    print('FULL_DONE',k,'guard_axis_collapsible',s.t.hasCollapseEdge(e(s.t,s.er['wall'])),'size',s.t.size())


if __name__=='__main__':
    s=initialise();full(s,1);full(s,2)
    s=initialise();partial(s,1);partial(s,2);full(s,3);full(s,4)
