"""Check the exact tree rank and the neutral cycle-rank inequality."""

from itertools import permutations

from verify_neutral_component_formula_at_fixed_sites import orbit_count, rank
from verify_positive_tree_branch_extension import cycles, inverse, product


def planar(x,y):
    o=orbit_count(x,y)
    return len(cycles(x))+len(cycles(y))+len(cycles(product(inverse(x),y)))==len(x)+2*o


if __name__=="__main__":
    tree_checks=general_checks=0
    for h in range(2,7):
        b0=tuple(range(1,h))+(0,)
        perms=list(permutations(range(h)))
        # One labeled full clock for the tree counts; variable separate seed for the
        # connected non-tree three-row inequalites.
        configs=[(b,product(b,inverse(b0))) for b in perms]
        if h<=5:
            configs.extend((b0,c) for c in perms)
        for b,c in configs:
            obc=orbit_count(b,c)
            if obc!=1 or not planar(b,c):
                continue
            beta=h+obc-len(cycles(b))-len(cycles(c))
            for a in perms:
                if not planar(a,b) or not planar(a,c):
                    continue
                oab=orbit_count(a,b)
                oac=orbit_count(a,c)
                rows=[sum(1<<i for i in row)
                      for p in (a,product(inverse(b),a),product(inverse(c),a))
                      for row in cycles(p)]
                b1=h-rank(rows)
                r=1+len(cycles(a))-oab-oac
                assert 0<=r and b1>=r-beta
                if beta==0:
                    assert b1==r
                    tree_checks+=1
                else:
                    general_checks+=1
    print("Tree ranks and positive-cycle-rank checks:", tree_checks,general_checks)
