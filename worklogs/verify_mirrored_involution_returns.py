"""Check the mirrored-page criterion directly in the original two-word tower."""
from itertools import permutations

from regina import engine as regina
from verify_complementary_matching_forests import inverse, number, orbit_labels
from verify_six_sheet_three_page_returns import cycles, path


def groups(*perms):
    indexed = {}
    for i, label in enumerate(orbit_labels(*perms)):
        indexed.setdefault(label, []).append(i)
    return list(indexed.values())


def binary_rank(rows):
    basis = {}
    for row in rows:
        while row:
            key = row.bit_length()
            if key not in basis:
                basis[key] = row
                break
            row ^= basis[key]
    return len(basis)


def page_test(x, y):
    n = len(x)
    b = path(x,y,x)
    t = path(y,inverse(b))
    s = path(b,inverse(t))
    mirror = path(inverse(t),x)
    other = path(inverse(s),mirror,s)
    assert path(t,mirror) == x and path(t,s,t) == y
    assert path(mirror,s,mirror) == path(s,t,t,t)
    centre = groups(t,mirror)
    pages = groups(s,mirror)
    edges = groups(mirror,other)
    if len(centre) + len(pages) != len(edges)+1:
        return False
    col = {}
    width = 0
    for component in centre:
        if any(x[i] == i or mirror[i] == i for i in component):
            continue
        if len(component) % 6:
            return False
        for i in component:
            col[i] = width
        width += 1
    boundary_ids = orbit_labels(mirror,other)
    parent = list(range(n))

    def root(i):
        while i != parent[i]:
            i = parent[i]
        return i

    for i in range(n):
        if mirror[i] == i:
            a, b = root(boundary_ids[i]), root(boundary_ids[s[i]])
            parent[a] = b
    rows = []
    for page in pages:
        boundaries = {root(boundary_ids[i]) for i in page}
        free = {root(boundary_ids[i]) for i in page if mirror[i] == i}
        disks = len({min(cycle) for cycle in cycles(s) if cycle[0] in page})
        bands = sum(mirror[i] != i for i in page)//2
        if disks - bands + len(boundaries) != 2 or len(free) > 1:
            return False
        if not free:
            incident = {col[i] for i in page if i in col}
            rows.append(sum(1 << j for j in incident))
    return binary_rank(rows) == width


def original_group(x, y):
    d = len(x)
    labels = orbit_labels(x)
    parent = list(range(d))
    def root(i):
        while parent[i] != i:
            i = parent[i]
        return i
    names = []
    rank = 0
    for i in range(d):
        src, dst = root(labels[i]), root(labels[y[i]])
        if src == dst:
            rank += 1
            names.append(rank)
        else:
            parent[src] = dst
            names.append(0)
    group = regina.GroupPresentation(rank)
    w = path(x, y, y, x, inverse(y))
    for cycle in cycles(w):
        rel = regina.GroupExpression()
        for i in cycle:
            for p, exp in ((x[i],1),(y[x[i]],1),(w[i],-1)):
                if names[p]:
                    rel.addTermLast(names[p]-1, exp)
        group.addRelation(rel)
    return group


def main():
    for d in range(1, 8):
        transitive = count = 0
        for pairs in range(d//2+1):
            x = tuple(i ^ 1 if i < 2*pairs else i for i in range(d))
            for y in permutations(range(d)):
                if number(x,y) > 1:
                    continue
                transitive += 1
                good = page_test(x,y)
                group = original_group(x,y)
                assert group.abelianisation().isTrivial() == good
                if good:
                    group.simplify()
                    assert group.countGenerators() == 0
                    count += 1
        print(d, transitive, count)


if __name__ == '__main__':
    main()
