"""Verify the sheet changes in the periodic-phase square construction."""

from verify_coincident_ternary_port_returns import literal_table
from verify_removed_exceptional_cycle import orbit_sets
from verify_ternary_square_triangle_test import compose, inverse, presentation


def construct(tau,pi):
    width,blocks=len(tau),len(pi[0])
    n=width*blocks
    clock=tuple((i+1)%n for i in range(n))
    left=tuple(width*pi[r][j]+tau[r] for j in range(blocks) for r in range(width))
    li,ci=inverse(left),inverse(clock)
    physical=compose(li,compose(ci,compose(left,compose(clock,left))))
    ti=inverse(tau)
    omega=[]
    block=[]
    for r in range(width):
        k=(tau[r]+1)%width
        s=ti[(tau[k]-1)%width]
        omega.append(s)
        block.append(compose(inverse(pi[s]),compose(pi[k],pi[r])))
    predicted=tuple(width*block[r][j]+omega[r] for j in range(blocks) for r in range(width))
    assert predicted==physical
    plane=len(orbit_sets([physical]))+len(orbit_sets([compose(ci,physical)]))==n+1
    _,rows=literal_table(left,clock)
    group=presentation(n,rows)
    group.simplify()
    return block,plane,group


def perms_from_cycles(n,cycles):
    result=list(range(n))
    for row in cycles:
        for i,j in zip(row,row[1:]+row[:1]):
            result[i]=j
    return tuple(result)


if __name__=="__main__":
    n=11
    identity=tuple(range(n))
    invol=perms_from_cycles(n,[(1,8),(2,9),(4,7),(5,10)])
    z,plane,group=construct((0,2,1),[identity,invol,invol])
    assert plane and all(p==identity for p in z)
    assert (group.countGenerators(),group.countRelations())==(7,3)
    third=perms_from_cycles(n,[(1,6,3),(7,10,9),(0,2,8)])
    z,plane,group=construct((0,3,4,1,2),[identity,third,inverse(third),inverse(third),third])
    assert plane and all(p==identity for p in z)
    assert (group.countGenerators(),group.countRelations())==(8,2)
    for m in range(1,30,2):
        fixed=tuple(range(m))
        clock=tuple((i+1)%m for i in fixed)
        half=tuple((i+(m+1)//2)%m for i in fixed)
        z,plane,group=construct((0,2,1),[fixed,half,half])
        assert plane and z==[fixed,fixed,clock]
        assert group.countGenerators()==group.countRelations()==1
        assert abs(group.relation(0).term(0).exponent)==2
    print("Checked exact involution and order-three inventories, and finite full-clock returns at all odd degrees through 29.")
