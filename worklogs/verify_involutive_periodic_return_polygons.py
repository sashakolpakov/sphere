"""Check the directed polygon quotient and its sheet inverse for involutive P."""

from itertools import permutations

from verify_periodic_two_word_exchange import registers
from verify_short_marked_interval_returns import binary_nullity
from verify_wheel_registration_counts import compose, cycles, inverse


class Components:
    def __init__(self, n):
        self.parent = list(range(n))

    def owner(self, x):
        while self.parent[x] != x:
            self.parent[x] = self.parent[self.parent[x]]
            x = self.parent[x]
        return x

    def join(self, a, b):
        self.parent[self.owner(a)] = self.owner(b)

    def count(self):
        return len({self.owner(x) for x in range(len(self.parent))})


def check(p, sigma):
    n = len(p)
    lam = compose(inverse(sigma), p)
    (initial, q), words = registers(9, 4, 2, lam, sigma)
    assert initial == p
    if len(cycles(compose(q, p))) != 1 or len(cycles(p))+len(cycles(q)) != n+1:
        return None
    x = compose(inverse(sigma), compose(p, sigma))
    u = compose(p, sigma)
    r = compose(x, p)
    assert q == compose(r, compose(r, u))

    dihedral = Components(n)
    for i in range(n):
        dihedral.join(i, p[i])
        dihedral.join(i, x[i])
    owner = [dihedral.owner(i) for i in range(n)]

    # Each directed edge has one or two site occurrences as outgoing sides.
    blocks = cycles(x)
    edge_at = {i: edge for edge, orbit in enumerate(blocks) for i in orbit}
    edges = len(blocks)
    split = Components(2*edges)
    for i in range(n):
        split.join(2*edge_at[i]+1, 2*edge_at[q[i]])
        assert owner[u[i]] == owner[q[i]]
    split_index = sorted({split.owner(j) for j in range(2*edges)})
    surfaces = Components(len(split_index))
    for edge in range(edges):
        surfaces.join(split_index.index(split.owner(2*edge)),
                      split_index.index(split.owner(2*edge+1)))
    faces = [[edge_at[i] for i in cycle] for cycle in cycles(q)]
    boundary_rank = len(faces)-binary_nullity(faces)
    quotient_betti = edges-dihedral.count()+1-boundary_rank
    surface_betti = edges-len(split_index)+surfaces.count()-boundary_rank
    tree_rank = len(split_index)-surfaces.count()-dihedral.count()+1
    assert min(surface_betti, tree_rank) >= 0
    assert quotient_betti == surface_betti+tree_rank <= binary_nullity(words)

    end_owner = {}
    for i in range(n):
        for halfedge, d in ((2*edge_at[i], owner[i]), (2*edge_at[i]+1, owner[u[i]])):
            split_node = split.owner(halfedge)
            assert end_owner.setdefault(split_node, d) == d
    # Rename occurrences by traversing the unoriented list of directed faces.
    old_for_new = [i for face in reversed(cycles(q)) for i in face]
    new_for_old = inverse(old_for_new)
    def named(perm):
        return compose(new_for_old, compose(perm, old_for_new))

    read_q = [None]*n
    read_x = [None]*n
    on_edges = [[] for _ in blocks]
    on_vertices = {}
    at = 0
    for face in reversed(cycles(q)):
        for j, old in enumerate(face):
            new = at+j
            read_q[new] = at+(j+1) % len(face)
            edge = edge_at[old]
            on_edges[edge].append(new)
            d = end_owner[split.owner(2*edge)]
            on_vertices.setdefault(d, set()).add(new)
        at += len(face)
    for occurrence in on_edges:
        for j, i in enumerate(occurrence):
            read_x[i] = occurrence[-1-j]
    assert tuple(read_q) == named(q) and tuple(read_x) == named(x)
    cube = compose(read_q, compose(read_x, compose(inverse(read_q), read_x)))
    true_root = named(r)
    assert cube == compose(true_root, compose(true_root, true_root))
    for sites in on_vertices.values():
        assert all(true_root[i] in sites for i in sites)
        assert sum(c[0] in sites for c in cycles(cube)) <= 6
    read_p = compose(read_x, true_root)
    read_u = compose(inverse(true_root), compose(inverse(true_root), read_q))
    read_sigma = compose(read_p, read_u)
    assert read_sigma == named(sigma)
    assert compose(inverse(read_sigma), read_p) == named(lam)
    return quotient_betti, max(map(len, cycles(r))), int(any(len(c) == 1 for c in blocks))


def verify():
    checked = 0
    seen = set()
    for n in range(1, 7):
        for pairs in range(n//2+1):
            p = list(range(n))
            for i in range(0, 2*pairs, 2):
                p[i], p[i+1] = i+1, i
            for sigma in permutations(range(n)):
                result = check(tuple(p), sigma)
                if result is not None:
                    checked += 1
                    seen.add(result)
    assert any(b for b, _, _ in seen)
    assert any(r > 3 for _, r, _ in seen)
    assert {fix for _, _, fix in seen} == {0, 1}
    print(f'{checked} tree-return actions checked through six sheets.')


if __name__ == '__main__':
    verify()
