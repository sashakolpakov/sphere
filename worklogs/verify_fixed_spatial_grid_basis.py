"""Read every rectangle in the fixed-site chart after three explicit basis changes."""
from collections import Counter
from itertools import groupby
from random import Random

from verify_dynamic_portal_packets import inverse, multiply
from verify_fixed_spatial_donor_orders import encode, windows


def grid_coordinates(depth, spacing, orders, *, verify=True):
    where = {i: (j, a) for (j, a), sites in orders.items() for i in sites}
    source = [(i, k) for i in range(1 << depth) for k in range(3 if i in where else 1)]
    perm = encode(depth, orders)
    rank = dict(zip(source, perm))
    nr = 1 << depth
    bottom = spacing.bit_length() - 1
    height_count = depth - bottom + 1
    labels = {}
    def unit(name):
        return (labels.setdefault(name, len(labels) + 1),)
    def base(i):
        return unit(('base',i)) if i >= 0 else ()
    def U(q,j):
        return unit(('cell',q,j)) if q >= 0 and j >= bottom else ()
    def X(q,j):
        return multiply(inverse(U(q-1,j)),U(q,j))
    raw = {}
    for i,k in source:
        if not k:
            raw[i,k] = multiply(inverse(base(i-1)),base(i))
            continue
        j,a=where[i]
        private=unit(('first',i))
        q=i//spacing
        Y=multiply(inverse(X(q,j-1)),X(q,j))
        local=private if k==1 else multiply(inverse(private),Y)
        raw[i,k]=multiply(inverse(base(i)),local,base(i))
    assert len(labels) == len(source)
    assert max(map(len,raw.values())) <= 7
    cost=runs=0
    rectangles = {}
    for index,(i,k) in enumerate(source):
        if verify:
            strict=multiply(*(raw[e] for e in source[:index] if rank[e]<rank[i,k]))
            inclusive=multiply(strict,raw[i,k])
        if not k:
            rectangles[i,k] = (), raw[i,k]
            if verify:
                assert (strict, inclusive) == rectangles[i,k]
            continue
        j,a=where[i]
        q0,q=a//spacing,i//spacing
        bit={}
        rho=j-bottom
        for r in range(q0,q):
            bit[r] = rank[r*spacing+rho,1] < rank[i,k]
        runword=()
        for value, group in groupby(range(q0,q), key=bit.__getitem__):
            cells=tuple(group)
            level=j-1+int(value)
            runword=multiply(runword,inverse(U(cells[0]-1,level)),U(cells[-1],level))
            runs+=1
        private=unit(('first',i))
        prefix=multiply(inverse(base(a-1)),runword,X(q,j-1))
        one=multiply(prefix,private,base(i))
        two=multiply(inverse(base(a-1)),runword,X(q,j),base(i))
        rectangles[i,k] = (multiply(prefix,base(i)), one) if k == 1 else (one, two)
        if verify:
            assert (strict,inclusive) == rectangles[i,k]
        for w in rectangles[i,k]:
            assert max(Counter(map(abs,w)).values(),default=0)<=2
        cost+=sum(map(len,rectangles[i,k]))
    assert cost<=10*len(source)+4*runs
    return source, perm, raw, rectangles, labels


def check(depth, spacing, rng):
    reserved = windows(depth,spacing)
    orders = {key: tuple(rng.sample(v, len(v))) for key, v in reserved.items()}
    source, *_ = grid_coordinates(depth,spacing,orders)
    return len(source)


if __name__=='__main__':
    rng=Random(678)
    cases=points=0
    for depth,spacing in ((4,4),(5,8),(6,8),(7,16),(8,16)):
        for _ in range(5):
            points+=check(depth,spacing,rng)
            cases+=1
    print(f"{cases} fixed-site schedules, {points} points checked in physical donor words")
