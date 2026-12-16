"""Verify the reversing involutions, the full native quotients and two prism inventories."""
from collections import Counter
from itertools import product
from math import factorial, gcd
from random import Random

from regina import engine as regina
from verify_full_wreath_native_doubling import compose, cycles, inverse, triangulation


def group_from_words(number, words):
    group = regina.GroupPresentation(number)
    for letters in words:
        word = regina.GroupExpression()
        for letter in letters:
            word.addTermLast(abs(letter) - 1, 1 if letter > 0 else -1)
        group.addRelation(word)
    group.simplify()
    return group


def make_base(faces):
    darts = {(face[j], face[(j+1) % 3]): 3*i+j
             for i, face in enumerate(faces) for j in range(3)}
    a = tuple(3*i+(j+1) % 3 for i in range(len(faces)) for j in range(3))
    b = tuple(darts[y,x] for x,y in darts)
    assert sum(len(list(cycles(p))) for p in (a,b,compose(inverse(a),b))) == len(a)+2
    return a,b


def prism(q):
    return ([(q,i,(i+1) % q) for i in range(q)] +
            [(q+1,(i+1) % q,i) for i in range(q)])


def all_reversions(polygons):
    if not polygons:
        yield []
        return
    first,*tail = polygons
    for phase in range(len(first)):
        for more in all_reversions(tail):
            yield [(first,first,phase), *more]
        for j,partner in enumerate(tail):
            if len(partner) == len(first):
                for more in all_reversions(tail[:j]+tail[j+1:]):
                    yield [(first,partner,phase), *more]


def assemble(a, specification):
    p = [-1]*len(a)
    labels = [0]*len(a)
    number = 0
    for first,second,phase in specification:
        if first != second:
            number += 1
            for x,y in zip(first,second):
                labels[x],labels[y] = number,-number
        for i,x in enumerate(first):
            y = second[(phase-i) % len(first)]
            p[x],p[y] = y,x
    p = tuple(p)
    assert p == inverse(p) and compose(p,compose(a,p)) == inverse(a)
    return p,labels,number


def signed_words(b,p,labels):
    return [[labels[i] for i in orbit if labels[i]]
            for orbit in cycles(compose(inverse(b),p))]


def verify(a,b,p,labels,number,expected_order=None):
    words = signed_words(b,p,labels)
    signed = group_from_words(number,words)
    positive = group_from_words(len(a),([i+1 for i in cycle] for perm in
        (p,compose(inverse(a),p),compose(inverse(b),p)) for cycle in cycles(perm)))
    native = triangulation((tuple(range(len(a))),a,b,p))
    native_group = regina.GroupPresentation(native.fundamentalGroup())
    native_group.simplify()
    assert signed.abelianisation() == positive.abelianisation() == native_group.abelianisation()
    if number <= 1:
        order = gcd(*(abs(sum(w)) for w in words)) if number else 1
        assert signed.identifyAbelian() and native.isSphere() == (order == 1)
        if expected_order is not None:
            assert order == expected_order
        if expected_order:
            assert native_group.identifyAbelian()
    elif signed.countGenerators() == 0:
        assert native.isSphere()
    elif not signed.abelianisation().isTrivial():
        assert not native.isSphere()
    return signed


def checked_matching_inventory(q):
    a,b = make_base(prism(q))
    faces = tuple(cycles(a))
    adj = [tuple((b[x]//3, (x%3+b[x]%3)%3) for x in face) for face in faces]
    total = 0

    def walk(free, spec, weight):
        nonlocal total
        if not free:
            p,labels,rank = assemble(a,spec)
            fixed = {abs(labels[i]) for i in range(len(a)) if b[p[i]] == i}
            assert set(range(1,rank+1)) <= fixed
            total += weight
            return
        i = min(free)
        other = free - {i}
        walk(other, [*spec,(faces[i],faces[i],0)], weight*3)
        for j,phase in adj[i]:
            if j in other:
                walk(other-{j}, [*spec,(faces[i],faces[j],phase)], weight)

    walk(set(range(2*q)), [], 1)
    matrix = ((10,3,3,1),(3,0,1,0),(3,1,0,0),(1,0,0,0))
    power = [[int(i==j) for j in range(4)] for i in range(4)]
    for _ in range(q):
        power = [[sum(power[i][k]*matrix[k][j] for k in range(4))
                  for j in range(4)] for i in range(4)]
    assert total == sum(power[i][i] for i in range(4))
    return total


def cyclic_prism(q, rng):
    a,b = make_base(prism(q))
    faces = tuple(cycles(a))
    ends = (0,q)
    fixed = {}
    for j in (1,q-1):
        for i,neighbours in ((j,(0,q+j)),(q+j,(q,j))):
            slots = [k for k in range(3) if b[3*i+k]//3 in neighbours]
            assert len(slots) == 2
            fixed[i] = sum(slots) % 3
    other = sorted(set(range(2*q)) - set(ends) - set(fixed))
    choices = product(range(3),repeat=len(other)) if q <= 5 else (
        [rng.randrange(3) for _ in other] for _ in range(12))
    n = 0
    for offsets in choices:
        reflected = {**fixed, **dict(zip(other,offsets))}
        spec = [(faces[i],faces[i],shift) for i,shift in reflected.items()]
        orders = []
        for phase in range(3):
            p,labels,number = assemble(a,[*spec,(faces[0],faces[q],phase)])
            words = signed_words(b,p,labels)
            order = gcd(*(abs(sum(w)) for w in words))
            if n < 3:
                verify(a,b,p,labels,number,order)
            orders.append(order)
        assert sorted(orders) == [1,3,3]
        n += 1
    return n


if __name__ == '__main__':
    boundary = [(1,2,3),(0,3,2),(0,1,3),(0,2,1)]
    a,b = make_base(boundary)
    orders = Counter()
    tested = Counter()
    for spec in all_reversions(list(cycles(a))):
        p,letters,rank = assemble(a,spec)
        group = verify(a,b,p,letters,rank)
        tested[rank] += 1
        if rank <= 1:
            orders[str(group.abelianisation())] += 1
    for k in range(3):
        assert tested[k] == factorial(4)*3**(4-k)//(factorial(4-2*k)*2**k*factorial(k))
    print("tetrahedral template", dict(tested), "at most one pair", dict(orders))

    rng = Random(501)
    for q in range(3,9):
        print("prism", q, checked_matching_inventory(q), cyclic_prism(q,rng))
