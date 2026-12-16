"""Check interval and forest conclusions on split spherical permutation triples."""
from itertools import combinations, pairwise, permutations

from regina import engine as regina
from verify_full_wreath_native_doubling import compose, cycles, inverse


def components(*maps):
    n = len(maps[0])
    labels = [-1]*n
    count = 0
    for start in range(n):
        if labels[start] >= 0:
            continue
        labels[start] = count
        queue = [start]
        for i in queue:
            for p in maps:
                if labels[p[i]] < 0:
                    labels[p[i]] = count
                    queue.append(p[i])
        count += 1
    return labels, count


def sphere(r, left, q):
    n = len(r)
    a = compose(r, inverse(left))
    b = compose(q, inverse(r))
    d = compose(a, inverse(r))
    banks = []
    for x, y in ((a, b), (q, d)):
        labels, count = components(x, y)
        if sum(len(list(cycles(p))) for p in (x, y, compose(x,y))) != n+2*count:
            return False
        banks.append((labels, count))
    (red, nr), (blue, nb) = banks
    uf = list(range(nr+nb))
    def root(i):
        while i != uf[i]:
            i = uf[i]
        return i
    edges = []
    rank = 0
    for i in range(n):
        u, v = root(red[i]), root(nr+blue[i])
        if u == v:
            edges.append(rank)
            rank += 1
        else:
            edges.append(None)
            uf[u] = v
    group = regina.GroupPresentation(rank)
    for i in range(n):
        word = regina.GroupExpression()
        for j, sign in ((a[i],1),(i,-1),(q[i],1),(r[i],-1)):
            if edges[j] is not None:
                word.addTermLast(edges[j],sign)
        group.addRelation(word)
    group.simplify()
    if group.countGenerators():
        assert not group.abelianisation().isTrivial()
        return False
    return True


def induced(p, subset):
    indices = {v:j for j,v in enumerate(subset)}
    result = []
    for i in subset:
        j = p[i]
        while j not in indices:
            j = p[j]
        result.append(indices[j])
    return tuple(result)


def check_gap_orbits(r, left, q, subset, a, b):
    ar, br, cr = (induced(p,subset) for p in (a,b,r))
    face = compose(br,ar)
    transfer = compose(inverse(ar),cr)
    retarget = list(range(len(r)))
    for i,j in enumerate(inverse(cr)):
        retarget[subset[i]] = subset[j]
    gap_labels, gap_count = components(left,q,compose(retarget,r))
    mark_labels, mark_count = components(face,transfer)
    assert gap_count == mark_count == 1+len(list(cycles(face)))-components(ar,br)[1]
    assert len({(gap_labels[j],mark_labels[i]) for i,j in enumerate(subset)}) == gap_count


def cap_faces(r, left, q, subset, a, b):
    ar, br, cr = (induced(p,subset) for p in (a,b,r))
    if components(ar,br)[1] != 1:
        return False
    fixed = compose(br,ar)
    d = compose(inverse(ar),cr)
    new_a = list(range(len(subset)))
    parent = list(range(len(subset)))
    for row in cycles(d):
        for i in row:
            parent[i] = row[0]

    def root(i):
        while parent[i] != i:
            i = parent[i]
        return i

    for face in cycles(fixed):
        assert all(d[j] in face for j in face)
        # Select adjacent links in the written face order via disjoint sets.
        selection = []
        for i,j in pairwise(face):
            u,v = root(i),root(j)
            if u != v:
                parent[u] = v
                selection.append((i,j))
        for i,j in selection:
            new_a[i],new_a[j] = new_a[j],new_a[i]
    tau = list(range(len(r)))
    for j,k in enumerate(compose(new_a,inverse(ar))):
        tau[subset[j]] = subset[k]
    rim = compose(tau,r)
    packets = list(cycles(rim))
    assert len(packets) == len(list(cycles(fixed)))
    assert sphere(rim,left,q)
    for block in packets:
        assert all(left[i] in block and q[i] in block for i in block)
        assert sphere(induced(rim,block),induced(left,block),induced(q,block))
    assert compose(inverse(tau),rim) == r
    return True


def check(degree):
    r = tuple((i+1)%degree for i in range(degree))
    stock = tuple(permutations(range(degree)))
    successes = tested = caps = gaps = 0
    for lmap in stock:
        a = compose(r,inverse(lmap))
        for q in stock:
            fixed = [i for i in range(degree) if q[i] == i]
            if not fixed or not sphere(r, lmap, q):
                continue
            successes += 1
            b = compose(q,inverse(r))
            if components(lmap,q)[1] == 1:
                small_a, small_b = induced(a,fixed), induced(b,fixed)
                assert (len(list(cycles(small_a)))+len(list(cycles(small_b)))
                        == len(fixed)+len(list(cycles(compose(small_b,small_a)))))
            for length in range(2,len(fixed)+1):
                for subset in combinations(fixed,length):
                    gaps += 1
                    check_gap_orbits(r, lmap, q, subset, a, b)
                    caps += cap_faces(r, lmap, q, subset, a, b)
                    ar, br = induced(a,subset), induced(b,subset)
                    if ar != inverse(br):
                        continue
                    tested += 1
                    perm = list(range(degree))
                    for i,j in enumerate(inverse(ar)):
                        perm[subset[i]] = subset[j]
                    split = compose(perm,r)
                    intervals = list(cycles(split))
                    assert len(intervals) == length-len(list(cycles(ar)))+1
                    for block in intervals:
                        assert all(lmap[i] in block and q[i] in block for i in block)
                        assert sphere(induced(split, block),induced(lmap,block),induced(q,block))
    print(degree, successes, 'successful fixed-port seeds,', tested, 'bundle subsets,', caps, 'connected submaps capped,', gaps, 'gap partitions')


if __name__ == '__main__':
    for size in range(2,6):
        check(size)
