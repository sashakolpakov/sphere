"""Check the universal cubic-action port directly on its native first returns."""

from itertools import permutations, product

from verify_mirrored_involution_returns import original_group


def multiply(a, b):
    i, j, k, l = a
    m, n, o, p = b
    return ((i*m+j*o) % 3, (i*n+j*p) % 3, (k*m+l*o) % 3, (k*n+l*p) % 3)


def inverse(a):
    i, j, k, l = a
    return (l, -j % 3, -k % 3, i)


def parent():
    elements = [g for g in product(range(3), repeat=4)
                if (g[0]*g[3]-g[1]*g[2]) % 3 == 1]
    t, y = (0, 2, 1, 0), (0, 2, 1, 1)
    x = multiply(multiply(inverse(y), t), inverse(y))
    return tuple(tuple(elements.index(multiply(g, h)) for g in elements) for h in (x, y))


def parent_port(x, y):
    vertex = [min(i, x[i], x[x[i]]) for i in range(24)]
    assert len(set(vertex)) == 8
    assert all(x[x[x[i]]] == i != x[i] and x[y[y[x[i]]]] == y[i] for i in range(24))
    faces = [(x[i]+1, y[x[i]]+1, -i-1) for i in range(24)]
    exterior = {i+1 for i in range(24) if vertex[i] != 0 and vertex[y[i]] != 0}
    parent_vertex = {v: v for v in set(vertex) if v}
    def root(v):
        while parent_vertex[v] != v:
            v = parent_vertex[v]
        return v
    tree = set()
    for e in sorted(exterior):
        a,b = root(vertex[e-1]), root(vertex[y[e-1]])
        if a != b:
            parent_vertex[a] = b
            tree.add(e)
    assert tree == {2,3,4,5,6,10}
    collapsed = tree.copy()
    hinges = []
    link = set()
    while True:
        changed = False
        for row, face in enumerate(faces, 1):
            if not all(abs(e) in exterior for e in face):
                continue
            left = [e for e in face if abs(e) not in collapsed]
            if len(left) == 1:
                collapsed.add(abs(left[0]))
                hinges.append((row, left[0]))
                changed = True
                break
        if not changed:
            break
    assert collapsed == exterior
    for face in faces:
        for i,e in enumerate(face):
            at_end = vertex[y[e-1]] if e > 0 else vertex[-e-1]
            if at_end == 0:
                link.add(frozenset((-e,face[(i+1) % 3])))
    lower = [-18,-21,-24]
    upper = [1,13,17]
    edges = list(zip(lower,upper))
    edges += [(triangle[i],triangle[(i+1) % 3]) for triangle in (lower,upper) for i in range(3)]
    assert link == set(map(frozenset,edges))
    return upper, hinges


def components(perms):
    n = len(perms[0])
    seen = {0}
    todo = [0]
    while todo:
        i = todo.pop()
        for p in perms:
            if p[i] not in seen:
                seen.add(p[i])
                todo.append(p[i])
    return len(seen) == n


def four_row_group(rows):
    from regina import engine as regina
    from verify_six_sheet_three_page_returns import cycles
    d = len(rows[0])
    parent = list(range(2*d))
    def root(v):
        while parent[v] != v:
            v = parent[v]
        return v
    edges = []
    rank = 0
    for row in rows:
        names = []
        for i,j in enumerate(row):
            a,b = root(i),root(j+d)
            if a == b:
                rank += 1
                names.append(rank)
            else:
                names.append(0)
                parent[a]=b
        edges.append(names)
    group = regina.GroupPresentation(rank)
    for h,q in enumerate(rows):
        for k,p in enumerate(rows[:h]):
            steps = tuple(p.index(v) for v in q)
            for cycle in cycles(steps):
                word = regina.GroupExpression()
                for i in cycle:
                    for e, sign in ((edges[h][i],1),(edges[k][steps[i]],-1)):
                        if e:
                            word.addTermLast(e-1,sign)
                group.addRelation(word)
    return group


def main():
    x,y=parent()
    upper,hinges=parent_port(x,y)
    print("Exterior pivots",hinges)
    for d in range(1,4):
        identity=tuple(range(d))
        tested=0
        for triple in product(permutations(range(d)), repeat=3):
            if not components(triple):
                continue
            local=dict(zip(upper,triple))
            xx=tuple(d*x[i]+j for i in range(24) for j in range(d))
            yy=tuple(d*y[i]+local.get(i+1,identity)[j] for i in range(24) for j in range(d))
            assert components((xx,yy))
            before = four_row_group((identity,*triple))
            after = original_group(xx,yy)
            assert before.abelianisation() == after.abelianisation()
            before.simplify()
            after.simplify()
            assert (before.countGenerators() == 0) == (after.countGenerators() == 0)
            tested += 1
        print(d,tested)


if __name__ == "__main__":
    main()
