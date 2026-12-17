"""Verify the port monodromy and native rows of the 15-square table."""

from collections import Counter
from itertools import permutations
from random import Random

from verify_removed_exceptional_cycle import constellations, orbit_sets
from verify_ternary_square_triangle_test import compose, cycle, inverse, presentation

# Entries give the ordinary letter followed by its independent phase, if any.
TABLE = (
    (None, 0, 13), (8, 1, None), (10, (2,"B"), (6,"D")),
    (11, 3, 4), (None, 4, 10), (None, None, 3),
    (13, 6, 12), ((0,"A"), 7, 11), (1, None, 9),
    (9, None, 5), (2, 10, 8), (None, None, 7),
    (5, 12, None), (None, None, None), (None, None, 0),
)


def make(a,b,d):
    n = len(a)
    phases = {"A":a, "B":b, "D":d}
    groups = [[] for _ in range(14*n)]
    c = list(range(60*n))
    rows = []
    for square, table_row in enumerate(TABLE):
        for i in range(n):
            letters = []
            for t,entry in enumerate(table_row,1):
                if entry is None:
                    continue
                label, sheet = entry,i
                if isinstance(entry,tuple):
                    label,key = entry
                    sheet = phases[key][i]
                index = n*label+sheet
                groups[index].append((t,4*(n*square+i)+t))
                letters.append((index,1 if t==2 else -1,t))
            # The row is middle = left times right.
            order = {2:0,3:1,1:2}
            rows.append([(x,e) for x,e,t in sorted(letters,key=lambda q:order[q[2]])])
    for part in groups:
        cycle(c,[site for t,site in sorted(part)])
    return tuple(c),rows


def right_word(*maps):
    result=tuple(range(len(maps[0])))
    for f in maps:
        result=compose(f,result)
    return result


def check(a,b,d,check_group=True):
    n=len(a)
    c,rows=make(a,b,d)
    ports=tuple(i for i,x in enumerate(c) if i==x)
    u,v=[constellations(c,tuple(i^k for i in range(len(c))),ports) for k in (1,3)]
    assert u is not None and v is not None
    w=compose(inverse(u),v)
    ai,bi,di=map(inverse,(a,b,d))
    face_words=[[],[b],[right_word(di,b,a),right_word(bi,d,d),right_word(di,b,ai)]]
    for ret,words,base_count in zip((u,v,w),face_words,(14,15,5)):
        expected=(base_count-len(words))*n+sum(len(orbit_sets([f])) for f in words)
        assert len(orbit_sets([ret]))==expected
    k=right_word(di,a)
    h=right_word(di,b,d)
    s=right_word(d,inverse(h))
    assert len(orbit_sets([u,v]))==n+len(orbit_sets([k,h,right_word(s,s)]))
    if check_group:
        group=presentation(14*n,rows)
        group.simplify()
        lengths=[len(t) for t in orbit_sets([s])]
        assert group.countGenerators()==len(lengths)
        assert group.countRelations()==sum(e%2 for e in lengths)
        tor=set()
        for row in group.relations():
            assert row.countTerms()==1 and abs(row.term(0).exponent)==2
            tor.add(row.term(0).generator)
        assert len(tor)==group.countRelations()
    return len(orbit_sets([u]))+len(orbit_sets([v]))+len(orbit_sets([w]))-len(ports)==2*len(orbit_sets([u,v]))


if __name__=="__main__":
    for n in (1,2,3):
        perms=list(permutations(range(n)))
        for a in perms:
            for b in perms:
                for d in perms:
                    check(a,b,d)
    rng=Random(372)
    for n in (5,8,11,16):
        for _ in range(20):
            check(*(tuple(rng.sample(range(n),n)) for j in range(3)))
        seq=rng.sample(range(n),n)
        invol=list(range(n))
        for i,j in zip(seq[::2],seq[1::2]):
            cycle(invol,[i,j])
        clock=tuple((i+1)%n for i in range(n))
        assert check(right_word(invol,clock),tuple(range(n)),tuple(invol))
        print(f"Verified the exact group and the plane involution stock at degree {n}.")
