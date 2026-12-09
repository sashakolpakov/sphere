"""Check fixed-anchor cross-weld histories and the split/rejoin component tests.

Example: python3 worklogs/verify_schreier_cross_welds.py 5 7 9 --B 1 4 7 --C 2 5 8 --regina
The subsequences use one-based positions. Regina is optional.
"""

import argparse


def inverse(row):
    inv = [None] * len(row)
    for a, b in enumerate(row):
        inv[b] = a
    return inv


def cycle_at(perm, start):
    cycle = [start]
    x = perm[start]
    while x != start:
        cycle.append(x)
        x = perm[x]
    return cycle


def ret(rows, i, j):
    inv = inverse(rows[i])
    return [inv[w] for w in rows[j]]


def orbit(perms, start):
    seen = {start}
    stack = [start]
    while stack:
        x = stack.pop()
        for perm in perms:
            y = perm[x]
            if y not in seen:
                seen.add(y)
                stack.append(y)
    return seen


def grow(rows, cuts):
    x = len(rows[0])
    for row, a in zip(rows, cuts):
        row.append(x)
        if a is not None:
            row[a], row[x] = row[x], row[a]
    return x


def sphere(rows):
    import regina
    size = len(rows[0])
    t = regina.Triangulation3()
    tets = [t.newTetrahedron() for _ in range(2*size)]
    for i, row in enumerate(rows):
        for v, w in enumerate(row):
            tets[v].join(i, tets[size+w], regina.Perm4())
    assert t.isSphere()


def check(lengths, B, C, recognize=False):
    if min(lengths)<1 or len(B)!=len(C):
        raise ValueError('use three positive arm lengths and equal numbers of choices')
    for seq, bound in zip((B,C),lengths[1:]):
        if list(seq)!=sorted(set(seq)) or any(x<1 or x>bound for x in seq):
            raise ValueError('each selection must increase through one-based arm positions')
    q=1+sum(lengths)
    rows=[list(range(q)) for _ in range(4)]
    arms=[]
    lo=1
    for i, count in enumerate(lengths):
        arms.append(list(range(lo,lo+count)))
        old=[0]+arms[-1]
        for z,w in zip(old,old[1:]+[0]):
            rows[i][z]=w
        lo+=count
    rows[3]=list(range(1,q))+[0]
    old_fourth=rows[3].copy()
    a,c,d=arms[0][-1],arms[1][-1],0
    past=[]
    if recognize:
        sphere(rows)
    for u,v in zip(B,C):
        p,b=arms[1][u-1],arms[2][v-1]
        F,G,H=[ret(rows,i,3) for i in range(3)]
        active=cycle_at(F,a)
        assert active.index(p)<active.index(b)
        assert b in cycle_at(G,c) and p in cycle_at(H,d)
        assert c in cycle_at(ret(rows,0,1),a) and d in cycle_at(ret(rows,0,2),a)
        x=grow(rows,(a,c,None,b))
        if recognize:
            sphere(rows)
        F1,G1,H1=[ret(rows,i,3) for i in range(3)]
        assert p in cycle_at(H1,d) and p not in orbit((F1,G1),x)
        assert d in cycle_at(ret(rows,0,2),x)
        y=grow(rows,(x,None,d,p))
        if recognize:
            sphere(rows)
        active2=cycle_at(ret(rows,0,3),y)
        assert set(active2)==set(active)|{x,y}
        expected=arms[1][u:]+arms[2][v:]
        assert [z for z in active2 if z in expected]==expected
        assert [z for z in cycle_at(ret(rows,1,3),x) if z in arms[2][v:]]==arms[2][v:]
        assert [z for z in cycle_at(ret(rows,2,3),y) if z in arms[1][u:]]==arms[1][u:]
        past.extend((b,p))
        a,c,d=y,x,y
    backward=rows[3].copy()
    for target in reversed(past):
        x=len(backward)-1
        pred=backward.index(x)
        assert pred==target
        backward[pred]=backward.pop()
    assert backward==old_fourth
    return rows


if __name__ == '__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('lengths',nargs=3,type=int)
    parser.add_argument('--B',nargs='*',type=int,required=True)
    parser.add_argument('--C',nargs='*',type=int,required=True)
    parser.add_argument('--regina',action='store_true')
    args=parser.parse_args()
    rows=check(args.lengths,args.B,args.C,args.regina)
    print(f'{len(args.B)} cross-welds decoded on {2*len(rows[0])} tetrahedra')
