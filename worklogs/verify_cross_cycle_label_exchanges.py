"""Exhaust cross-cycle exchange schedules; compare actual words with the predicted group."""

from collections import Counter
from functools import lru_cache
from itertools import permutations, product, combinations
from math import gcd, prod

from verify_batched_rotation_faces import UnionFind, cyclic_reduce
from verify_clock_cycle_substitution import cycles


def inv(p):
    answer = [0] * len(p)
    for i, j in enumerate(p):
        answer[j] = i
    return tuple(answer)


def compose(p, q):
    return tuple(p[i] for i in q)


def swap(p, a, b):
    q = list(p)
    q[a], q[b] = q[b], q[a]
    return tuple(q)


def owners(parts):
    return {v: j for j, part in enumerate(parts) for v in part}


def smith(matrix):
    """Use elementary integer row/column operations; return positive Smith diagonal."""
    a = [list(row) for row in matrix]
    h, w = len(a), len(a[0])
    diagonal = []
    for i in range(min(h, w)):
        loc = next(((j,k) for j in range(i,h) for k in range(i,w) if a[j][k]), None)
        if loc is None:
            break
        j, k = loc
        a[i], a[j] = a[j], a[i]
        for row in a:
            row[i], row[k] = row[k], row[i]
        while True:
            j = next((j for j in range(i+1,h) if a[j][i]), None)
            if j is not None:
                multiple = a[j][i] // a[i][i]
                a[j] = [v - multiple*u for v,u in zip(a[j],a[i])]
                if a[j][i]:
                    a[i], a[j] = a[j], a[i]
                continue
            k = next((k for k in range(i+1,w) if a[i][k]), None)
            if k is not None:
                multiple = a[i][k] // a[i][i]
                for row in a:
                    row[k] -= multiple * row[i]
                if a[i][k]:
                    for row in a:
                        row[k], row[i] = row[i], row[k]
                continue
            bad = next((j for j in range(i+1,h) if any(x % a[i][i] for x in a[j][i+1:])), None)
            if bad is None:
                break
            a[i] = [u+v for u,v in zip(a[i],a[bad])]
        diagonal.append(abs(a[i][i]))
    assert all(b % a == 0 for a,b in zip(diagonal,diagonal[1:]))
    return diagonal


def reduced_group(generators, words):
    """Tietze simplification on the actual signed cyclic words."""
    active = set(range(1,generators+1))
    words = [cyclic_reduce(word) for word in words if word]
    while True:
        pivot = next(((w,j) for w in sorted(words,key=len) for j,letter in enumerate(w)
                      if sum(abs(x)==abs(letter) for x in w)==1),None)
        if pivot is None:
            break
        w,j = pivot
        x = w[j]
        tail = w[j+1:]+w[:j]
        change = {x:tuple(-v for v in reversed(tail)), -x:tail}
        active.remove(abs(x))
        words = [cyclic_reduce(y for z in row for y in change.get(z,(z,)))
                 for row in words if row!=w]
    return sorted(active), [row for row in words if row]


S3 = tuple(permutations(range(3)))
MULT = [[S3.index(compose(a,b)) for b in S3] for a in S3]
INV = [S3.index(inv(a)) for a in S3]


def s3_homs(active, rows):
    total = 0
    for images in product(range(6),repeat=len(active)):
        phi = dict(zip(active,images))
        for row in rows:
            value = 0
            for letter in row:
                entry = phi[abs(letter)]
                value = MULT[value][entry if letter>0 else INV[entry]]
            if value:
                break
        else:
            total += 1
    return total


def separated_factors(active, rows):
    powers = {}
    for row in rows:
        if not row:
            continue
        x = abs(row[0])
        if any(abs(v) != x for v in row):
            return None
        powers[x] = gcd(powers.get(x, 0), abs(sum(1 if v > 0 else -1 for v in row)))
    rank = len(active) - len(powers)
    return rank, tuple(sorted(v for v in powers.values() if v > 1))


def classify_reduced(active, rows):
    """Prove the free product from the actual simplified presentation on these fixtures."""
    direct = separated_factors(active, rows)
    if direct is not None:
        return direct
    # Elementary Nielsen changes of free basis suffice on the extra mixed-power fixture.
    for x, y in permutations(active, 2):
        for sign in (1, -1):
            for replacement in ((x, sign*y), (sign*y, x)):
                change = {x: replacement, -x: tuple(-v for v in reversed(replacement))}
                changed = [cyclic_reduce(v for a in row for v in change.get(a, (a,)))
                           for row in rows]
                classified = separated_factors(active, changed)
                if classified is not None:
                    return classified
    raise AssertionError('could not separate the native cyclic factors')


@lru_cache(maxsize=None)
def native_invariants(m, rows):
    matrix = [[row.count(i+1) for i in range(m)] for row in rows]
    diag = smith(matrix)
    active, reduced = reduced_group(m, rows)
    return (m-len(diag), tuple(d for d in diag if d>1), s3_homs(active, reduced),
            classify_reduced(active, reduced))


def check(p, schedule, K):
    m = len(p)
    identity = tuple(range(m))
    p_inv = inv(p)
    w = identity
    actual = p
    initial = cycles(p)
    bins = owners(initial)
    native = UnionFind(m)
    position = UnionFind(m)
    rows = [tuple(i+1 for i in word) for word in initial]
    for a,b in schedule:
        assert bins[a] != bins[b]
        x, y = w[a], w[b]
        position.join(a,b)
        before = inv(actual)
        c, d = before[x], before[y]
        native.join(c,d)
        native.join(x,y)
        actual = swap(swap(actual,c,d),x,y)
        w = swap(w,a,b)
        assert actual == compose(w,compose(p,inv(w)))
        affected = [row for row in cycles(actual) if x in row or y in row]
        assert len(affected)==2
        chosen = min(affected,key=lambda row: (len(row), row))
        rows.append(tuple(i+1 for i in chosen))
    assert actual == p and w == K
    root = [position.root(i) for i in range(m)]
    blocks = sorted(set(root))
    b = [blocks.index(r) for r in root]
    k = len(blocks)
    bars = cycles(K)
    bar = owners(bars)
    bar_p = tuple(bar[p[c[0]]] for c in bars)
    jgraph = UnionFind(2*k)
    for j,c in enumerate(bars):
        assert {bar[p[v]] for v in c} == {bar_p[j]}
        assert len({b[v] for v in c})==1
        jgraph.join(b[c[0]],k+b[p[c[0]]])
    # Compare the entire partition on original sites, including disconnected cases.
    generated = UnionFind(m)
    for a, d in schedule:
        generated.join(a,d)
        generated.join(p_inv[a],p_inv[d])
    for i,j in combinations(range(m),2):
        assert (native.root(i)==native.root(j)) == (generated.root(i)==generated.root(j))
        assert (native.root(i)==native.root(j)) == (jgraph.root(b[i])==jgraph.root(b[j]))
    if any(native.root(i)!=native.root(0) for i in range(1,m)):
        return None
    assert len(bars)==2*k-1
    factors = []
    for orbit in cycles(bar_p):
        c = bars[orbit[0]]
        v = c[0]
        for _ in orbit:
            v = p[v]
        factors.append(len(c)//gcd(len(c),c.index(v)))
    rank = k-len(factors)
    assert rank >= 0
    # Compute the invariant factors of the abelianized predicted free product.
    diagonal = [[f if i==j else 0 for j in range(len(factors))] for i,f in enumerate(factors)]
    expected = tuple(d for d in smith(diagonal) if d>1)
    canonical = tuple(sorted(min(row[j:]+row[:j] for j in range(len(row))) for row in rows))
    raw_rank, raw_factors, homs, actual_factors = native_invariants(m,canonical)
    assert (rank,expected)==(raw_rank,raw_factors)
    assert actual_factors == (rank, tuple(sorted(d for d in factors if d>1)))
    # In S3, the three transpositions have order two and the two 3-cycles order three.
    assert homs == 6**rank * prod(1+3*(d%2==0)+2*(d%3==0) for d in factors)
    return rank, tuple(sorted(d for d in factors if d>1)), expected, homs


def exhaustive(m):
    identity = tuple(range(m))
    perms = list(permutations(range(m)))
    bins = {p:owners(cycles(p)) for p in perms}
    commute = {K:[p for p in perms if compose(p,K)==compose(K,p)] for K in perms}
    counts = Counter()
    classes = Counter()
    for order in product(combinations(range(m),2),repeat=m-1):
        K = identity
        for a,b in order:
            K = swap(K,a,b)
        for p in commute[K]:
            if any(bins[p][a]==bins[p][b] for a,b in order):
                continue
            counts['closed']+=1
            result = check(p,order,K)
            if result is not None:
                counts['transitive']+=1
                classes[result[:2]]+=1
    return dict(counts), dict(classes)


def cycles_to_perm(parts):
    p = list(range(sum(map(len,parts))))
    for part in parts:
        for u,v in zip(part,part[1:]+part[:1]):
            p[u] = v
    return tuple(p)


def mixed_cycle_factors(k, bins):
    """Factor one nontrivial mixed cycle by peeling fixed points."""
    parts = [row for row in cycles(k) if len(row)>1]
    if not parts:
        return []
    row, = parts
    for i,a in enumerate(row):
        b = row[i-1]
        if bins[a]==bins[b]:
            continue
        remaining = [v for v in row if v!=a]
        if len(remaining)>1 and len({bins[v] for v in remaining})==1:
            continue
        return mixed_cycle_factors(swap(k,a,b),bins)+[(a,b)]
    raise AssertionError('nontrivial monochrome cycle')


def mixed_torsion():
    # K has cycle sizes 3,4,4. P exchanges the two four-cycles with shift two.
    U, V, W = list(range(3)),list(range(3,7)),list(range(7,11))
    K = cycles_to_perm([U,V,W])
    p = list(K)
    for i in range(4):
        p[V[i]],p[W[i]] = W[i],V[(i+2)%4]
    p = tuple(p)
    bins = owners(cycles(p))
    bridge = (U[-1],V[0])
    uv = cycles_to_perm([U,V]+[[j] for j in W])
    swaps = mixed_cycle_factors(swap(uv,*bridge),bins)+[bridge]
    swaps.extend(zip(W[:-1],W[1:]))
    assert len(swaps)==10
    assert check(p,swaps,K)==(0,(2,3),(6,),12)
    return 12


if __name__ == '__main__':
    for m in (2,3,4,5):
        print(m, exhaustive(m), flush=True)
    print('Homomorphisms to S3 for the C2*C3 fixture:', mixed_torsion())
