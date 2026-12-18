"""Check the signed component test on native paired mother-group tables."""

from random import Random

from verify_permutation_cycle_splits import native_table, planar
from verify_planar_edge_fold_gate_criterion import classes
from verify_tree_shore_positive_cycles import cycles, inverse


def split_shore(rotation, mate):
    n = len(mate)
    vertex = classes(cycles(rotation), n)
    parts = {}
    loops = set()
    simple_edges = set()
    for i, j in enumerate(mate):
        left, right = vertex[i], vertex[j]
        if left == right:
            key = ("loop", min(i, j))
            loops.add(i)
        else:
            key = (left, right)
            simple_edges.add(tuple(sorted(key)))
        parts.setdefault(key, []).append(i)
    components = len(set(classes(cycles(rotation) + cycles(mate), n)))
    rank = len(simple_edges) - len(set(vertex)) + components
    return list(parts.values()), loops, rank


def verify(u, v, mate):
    n = len(mate)
    assert planar(u, inverse(v)) and planar(u, mate) and planar(v, mate)
    left, left_loops, left_rank = split_shore(u, mate)
    right, right_loops, right_rank = split_shore(v, mate)
    owner = classes(left + right, n)
    loop_components = {owner[i] for i in left_loops | right_loops}
    images = {owner[i]: owner[j] for i, j in enumerate(mate)}
    assert all(images[owner[i]] == owner[j] for i, j in enumerate(mate))
    pairs = sum(a != b for a, b in images.items()) // 2
    twisted = sum(a == b and a not in loop_components for a, b in images.items())
    homology = native_table(u, v, mate).homology()
    rank = left_rank + right_rank
    assert homology.rank() >= pairs - rank
    assert homology.rank() + homology.torsionRank(2) >= pairs + twisted - rank
    if rank == 0:
        assert homology.rank() == pairs and homology.countInvariantFactors() == twisted
        assert all(homology.invariantFactor(i).longValue() == 2 for i in range(twisted))
    return pairs, twisted


def fan(f):
    m = len(f)
    u = list(range(4*m))
    v = u.copy()
    eta = u.copy()
    for i, j in enumerate(f):
        assert f[j] == i
        following = (i + 1) % m
        p, q, z, y = range(4*i, 4*i+4)
        u[p], u[z], u[q], u[y] = z, 4*following, y, q
        v[p], v[y], v[q], v[z] = y, 4*following, z, q
        eta[p], eta[q], eta[z], eta[y] = 4*j+1, 4*j, 4*j+3, 4*j+2
    return tuple(u), tuple(v), tuple(eta)


def main():
    for f in [(0,), (1, 0), (2, 1, 0), (3, 4, 2, 0, 1), (4, 3, 5, 1, 0, 2)]:
        fixed = sum(i == j for i, j in enumerate(f))
        result = verify(*fan(f))
        assert result == ((len(f) - fixed)//2, fixed)
        print(f, result)
    rng = Random(331298)
    count = 0
    for n in (4, 6, 8):
        for _ in range(700):
            u, v, order = (tuple(rng.sample(range(n), n)) for _ in range(3))
            mate = [-1] * n
            for i, j in zip(order[::2], order[1::2]):
                mate[i], mate[j] = j, i
            if len(set(classes(cycles(u) + cycles(v), n))) > 1:
                continue
            if planar(u, inverse(v)) and planar(u, mate) and planar(v, mate):
                verify(u, v, tuple(mate))
                count += 1
    print("Other planar registrations checked:", count)


if __name__ == "__main__":
    main()
