"""Check the factorial tree register and its reusable dual word on native darts."""
from itertools import pairwise

from regina import engine as regina

from verify_repeated_colour_rim_cancellations import cancellation_table
from verify_reversing_cycle_registrations import compose, cycles


def tree_register(edges):
    m=len(edges)
    number=m+1
    at_corner=[[] for _ in range(number)]
    for i,(v,w) in enumerate(edges):
        at_corner[v].append(2*(number+i))
        at_corner[w].append(2*(number+i)+1)
    upper=[slot for i in range(number) for slot in (2*i,*at_corner[i])]
    lower=[2*i+1 for i in reversed(range(number))]
    rotation=[-1]*(4*m+2)
    for orbit in (upper,lower):
        for u,v in pairwise([*orbit,orbit[0]]):
            rotation[u]=v
    involution=[i^1 for i in range(len(rotation))]
    assert len(list(cycles(compose(rotation,involution))))==1
    primal=[[1,-2,2*i+2,-(2*i+1)] for i in reversed(range(1,number))]
    return rotation,involution,primal


def verify(edges):
    rotation,involution,primal=tree_register(edges)
    n,raw,pins,rows,_=cancellation_table(None,None,common_closing=True,anchors=True,
                          rotations=(rotation,involution),primal_cycles=primal)
    original=regina.GroupPresentation(n)
    for row in (*raw,*pins,*rows):
        word=regina.GroupExpression()
        for x in row:
            word.addTermLast(abs(x)-1,1 if x>0 else -1)
        original.addRelation(word)
    substitution=original.simplify()
    m=len(edges)
    assert original.countGenerators()==m and original.countRelations()==0
    start=9*len(rotation)
    for i in range(2*(m+1),len(rotation)):
        image=substitution.evaluate(start+i)
        image.simplify()
        assert image.countTerms()==0
    word=regina.GroupExpression()
    for i in range(m+1):
        word.addTermLast(start+2*i,1)
    image=substitution.evaluate(word)
    image.simplify()
    assert image.countTerms()==0
    print(f"{m} handles, {m}-generator native free group, {m} unit bands and one shared product.")


if __name__=='__main__':
    verify([(0,2),(1,3),(0,3),(1,4)])
    verify([(0,3),(0,5),(3,2),(5,1),(5,4)])
