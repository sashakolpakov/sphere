"""Check the native signed relations and the tree-complement pins on the prism."""
from collections import Counter
from itertools import product
from random import Random

from verify_reversing_cycle_registrations import (
    assemble,
    cycles,
    group_from_words,
    make_base,
    prism,
    signed_words,
    triangulation,
)


def inverse(p):
    return tuple(p.index(i) for i in range(len(p)))


def signature(word):
    w = tuple(word)
    backwards = tuple(-i for i in reversed(w))
    return min(v[k:] + v[:k] for v in (w, backwards) for k in range(len(v)))


def random_map(genus, rng):
    n = 12*genus - 6
    sigma = tuple(3*(i//3)+(i+1)%3 for i in range(n))
    back = inverse(sigma)
    while True:
        darts = list(range(n))
        rng.shuffle(darts)
        edge = [None]*n
        for i,j in zip(darts[::2], darts[1::2]):
            edge[i],edge[j] = j,i
        face = tuple(back[edge[i]] for i in range(n))
        contours = list(cycles(face))
        if len(contours) == 1:
            names = contours[0]
            return tuple(names.index(sigma[i]) for i in names)


def tree_complement(sigma,edge):
    owner = {i:k for k,v in enumerate(cycles(sigma)) for i in v}
    parent = list(range(len(set(owner.values()))))

    def root(k):
        while parent[k] != k:
            k = parent[k]
        return k

    pins = []
    for i,j in enumerate(edge):
        if i < j:
            left,right = root(owner[i]),root(owner[j])
            if left == right:
                pins.append(i)
            else:
                parent[left] = right
    return pins


def table(a,b,sigma,phases):
    n = len(sigma)
    faces = list(cycles(a))
    spec = [(faces[i], faces[n+sigma[i]], phases[i]) for i in range(n)]
    p,labels,_ = assemble(a,spec)
    return p,signed_words(b,p,labels)


def verify_map(genus, sigma):
    n = len(sigma)
    a,b = make_base(prism(n))
    edge = tuple(sigma[(i+1)%n] for i in range(n))
    assert all(edge[edge[i]] == i != edge[i] for i in range(n))
    p,raw = table(a,b,sigma,[0]*n)
    rels = [(sigma[i]+1, -((i+1)%n+1), i+1) for i in range(n)]
    assert Counter(map(signature,raw)) == Counter({k:2*v for k,v in Counter(map(signature,rels)).items()})
    old = group_from_words(n,rels)
    assert old.abelianisation().rank() == 2*genus
    assert old.abelianisation().countInvariantFactors() == int(genus > 1)
    if genus > 1:
        assert int(str(old.abelianisation().invariantFactor(0))) == 2*genus-1
    if genus <= 2:
        native = triangulation((tuple(range(6*n)),a,b,p))
        assert native.isValid() and native.isClosed()
        assert old.abelianisation() == native.homology()
    back = inverse(sigma)
    pins = tree_complement(sigma,edge)
    assert len(pins) == 2*genus
    pinned = [*rels, *((back[i]+1,) for i in pins)]
    cyclic = group_from_words(n,pinned)
    assert cyclic.identifyAbelian()
    if genus > 1:
        assert int(str(cyclic.abelianisation().invariantFactor(0))) == 2*genus-1
    else:
        assert cyclic.abelianisation().isTrivial()
    assert group_from_words(n,[*pinned,(back[edge[pins[0]]]+1,)]).countGenerators() == 0


def switching_bound(sigma, phases):
    n = len(sigma)
    active = {i for i,v in enumerate(phases) if v}
    rows = [{i,sigma[i],(i+1)%n} for i in range(n)]
    hit = [row & active for row in rows if row & active]
    unseen = set(active)
    components = 0
    while unseen:
        component = {next(iter(unseen))}
        while True:
            expanded = component.union(*(row for row in hit if row & component))
            if expanded == component:
                break
            component = expanded
        components += 1
        unseen -= component
    return n + 2*(len(active) - len(hit) + components)


def check_phases():
    sigma = (2,3,4,5,0,1)
    n = len(sigma)
    a,b = make_base(prism(n))
    integer_homology = Counter()
    for phases in product(range(3), repeat=n):
        _,rows = table(a,b,sigma,phases)
        assert len(rows)//2 <= switching_bound(sigma,phases)
        if len(rows) >= 2*n:
            full = group_from_words(n,rows)
            integer_homology[str(full.abelianisation())] += 1
            if full.abelianisation().str() == 'Z_3':
                assert full.countGenerators() == 1 and phases == (2,)*n
    assert sum(integer_homology.values()) == 14
    print("Six-site phases meeting the necessary relation count:", dict(integer_homology))


if __name__ == '__main__':
    rng = Random(337291)
    for genus in range(1,9):
        for _ in range(4):
            verify_map(genus,random_map(genus,rng))
    print("Verified the exact prism words and both sets of pins for 32 maps through genus eight.")
    check_phases()
