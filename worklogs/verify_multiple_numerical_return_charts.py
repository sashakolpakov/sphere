"""Check direct tetrahedron tables with several numerical circles per anchor."""

from regina import engine as regina

from verify_permutation_cycle_splits import native_table
from verify_periodic_two_word_exchange import registers
from verify_wheel_registration_counts import compose, cycles, inverse


def based_group(lam, sigma, p, q, lifted_words, fill_faces=True):
    n = len(lam)
    rep = list(range(n))
    edge_number = {}

    def find(i):
        while i != rep[i]:
            rep[i] = rep[rep[i]]
            i = rep[i]
        return i

    for colour, matching in enumerate((lam, sigma)):
        for i, dest in enumerate(matching):
            old, new = find(i), find(dest)
            if old != new:
                rep[old] = new
            else:
                edge_number[colour*n+i] = len(edge_number)
    assert len({find(i) for i in range(n)}) == 1
    group = regina.GroupPresentation(len(edge_number))
    rows = [(p, lifted_words[:n]), (q, lifted_words[n:])]
    if fill_faces:
        rows.append((compose(q, p), [lifted_words[i]+lifted_words[n+p[i]] for i in range(n)]))
    for perm, word in rows:
        for orbit in cycles(perm):
            relator = regina.GroupExpression()
            for vertex in orbit:
                for edge in word[vertex]:
                    if edge in edge_number:
                        relator.addTermLast(edge_number[edge], 1)
            group.addRelation(relator)
    group.simplify()
    return group


def components(left, right):
    blocks = []
    seen = set()
    for i in range(len(left)):
        if i in seen:
            continue
        current = {i}
        for _ in range(len(left)):
            expanded = current | {row[k] for row in (left, right) for k in current}
            if current == expanded:
                break
            current = expanded
        seen.update(current)
        blocks.append(current)
    return blocks


def matching_rows(d, a, step, lam, sigma):
    n = len(lam)
    size = d*n
    k = [d*i+(z+1) % d for i in range(n) for z in range(d)]
    numerical = []
    for i in range(n):
        for z in range(d):
            new = (z+step) % d
            dest = (lam if new < a else sigma)[i]
            numerical.append(d*dest+new)
    starts = {d*i+z for i in range(n) for z in (0,a)}
    f = list(numerical)+list(range(size, 2*size))
    for start in starts:
        interval = [start]
        nxt = numerical[start]
        while nxt not in starts:
            interval.append(nxt)
            nxt = numerical[nxt]
        for j, site in enumerate(interval):
            f[size+site] = size+interval[j-1]
    anchor = list(range(size, 2*size))+list(range(size))
    for i in range(n):
        h, v = d*i, d*i+a
        anchor[h], anchor[v] = size+v, size+h
    compare = list(range(2*size))
    for root, target in enumerate(k):
        compare[root], compare[size+target] = size+target, root
    c = compose(f, anchor)
    b = compose(inverse(anchor), compare)
    return anchor, c, b


def check(d, a, step, lam, sigma):
    n = len(lam)
    (p,q), lifted = registers(d, a, step, lam, sigma)
    n_components = len(components(p, q))
    e = compose(q,p)
    n_faces = len(cycles(e))
    assert len(cycles(p))+len(cycles(q))+n_faces == n+2*n_components
    expected = based_group(lam,sigma,p,q,lifted)
    anchor, c, b = matching_rows(d,a,step,lam,sigma)
    assert len(components(anchor,c)) == n_components
    f = compose(c,inverse(anchor))
    assert len(cycles(anchor))+len(cycles(c))+len(cycles(f)) == 2*d*n+2*n_components
    reciprocal = inverse(c)
    table = native_table(reciprocal, compose(anchor,reciprocal), compose(c,b))
    assert table.isConnected() and table.size() == 4*d*n
    true_group = table.fundamentalGroup()
    assert true_group.abelianisation() == expected.abelianisation()
    assert (expected.countGenerators() == 0) == table.isSphere()
    return expected


def verify():
    from verify_interval_exchange_marked_orbits import presentation
    cases = [
        ((1,0),(0,1),1,2,False,True),
        ((1,2,0),(0,2,1),2,2,True,False),
        ((0,2,3,1),(1,0,3,2),2,2,False,False),
        ((0,2,3,1),(1,2,0,3),1,2,True,True),
        ((0,1,2,4,3),(1,2,3,4,0),2,5,False,True),
        ((0,2,1,4,3),(1,2,3,4,0),3,5,True,True),
        ((0,2,1,4,3),(1,3,0,4,2),3,5,True,False),
        ((0,2,3,4,1),(1,4,2,3,0),2,3,False,False),
        ((1,2,3,4,0),(2,4,0,1,3),1,2,False,False),
    ]
    for lam,sigma,n_comp,n_faces,passed,face_needed in cases:
        assert len(components(lam,sigma)) == 1
        (p,q), words = registers(9,4,2,lam,sigma)
        assert len(components(p,q)) == n_comp and len(cycles(compose(q,p))) == n_faces
        result = check(9,4,2,lam,sigma)
        assert (result.countGenerators() == 0) == passed
        without_faces = based_group(lam,sigma,p,q,words,False)
        assert (without_faces.abelianisation() != result.abelianisation()) == face_needed
        naive = presentation(2*len(lam),words)
        assert naive.abelianisation().rank() == result.abelianisation().rank()+n_comp-1
    print(f'{len(cases)} direct multiple-circle tables verified, including independent sphere recognition.')


if __name__ == '__main__':
    verify()
