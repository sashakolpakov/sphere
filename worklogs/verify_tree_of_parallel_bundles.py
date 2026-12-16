"""Compare the forest and quotient-tree tests to the literal signed port group."""

from itertools import combinations
from math import factorial, prod

from verify_complementary_matching_forests import inverse, number, orbit_labels, product
from verify_perfect_arc_matching_transfer import pair_group


def vertex_rotation(rows, size):
    result = list(range(size))
    for row in rows.values():
        for i, j in zip(row, row[1:] + row[:1]):
            result[i] = j
    return tuple(result)


def substrate(bundles):
    alpha, beta, types = {}, {}, []
    for index, (a, b, mult) in enumerate(bundles):
        darts = list(range(len(types), len(types) + mult))
        alpha.setdefault(a, []).extend(darts)
        beta.setdefault(b, []).extend(darts)
        types.extend([index] * mult)
    return vertex_rotation(alpha, len(types)), vertex_rotation(beta, len(types)), types


def pairings(sites):
    if not sites:
        yield ()
        return
    first = sites[0]
    for k in range(1, len(sites)):
        for remaining in pairings(sites[1:k] + sites[k + 1:]):
            yield ((first, sites[k]),) + remaining


def prufer_count(weights):
    def partitions(remaining):
        if not remaining:
            return 1
        total = 0
        index, *others = remaining
        for n in range(1, len(others) + 1):
            for subset in combinations(others, n):
                block = {index, *subset}
                if sum(weights[j] for j in block) == 2 * n:
                    total += factorial(n - 1) * partitions([j for j in others if j not in block])
        return total

    return prod(weights) * partitions(list(range(len(weights))))


def traversal(start, *perms):
    order, seen = [start], {start}
    for i in order:
        for perm in perms:
            target = perm[i]
            if target not in seen:
                order.append(target)
                seen.add(target)
    return order


def restricted_rotation(rot, types):
    result = []
    for i, typ in enumerate(types):
        j = rot[i]
        while types[j] != typ:
            j = rot[j]
        result.append(j)
    return tuple(result)


def encode_tree(p, rho, j, types):
    split = restricted_rotation(p, types)
    assert split == restricted_rotation(rho, types)
    types_tree = orbit_labels(split, j)
    records = []

    def visit(shore, root, incoming):
        rotation = (p, rho)[shore]
        order = traversal(root, rotation, j)
        index = {dart: k for k, dart in enumerate(order)}
        # The local vertex partition and the local rotation together give "split".
        records.append(tuple(tuple(index[perm[d]] for d in order) for perm in (rotation, j, split)))
        seen = {incoming}
        for d in order:
            marker = types_tree[d]
            if marker not in seen:
                seen.add(marker)
                visit(1 - shore, d, marker)

    visit(0, 0, None)
    return records


def decode_tree(records):
    tables = [{}, {}]
    partners = {}
    splits = {}
    iterator = iter(records)
    next_id = 0

    def visit(shore, root):
        nonlocal next_id
        rotation, j, split = next(iterator)
        used = set()
        identification = {}
        if root is not None:
            used.update(traversal(0, split, j))
            local = traversal(0, split, j)
            recovered = traversal(root, splits, partners)
            assert len(local) == len(recovered)
            identification.update(zip(local, recovered))
        for i in range(len(j)):
            if i not in identification:
                identification[i] = next_id
                next_id += 1
        for i, name in identification.items():
            tables[shore][name] = identification[rotation[i]]
            partners[name] = identification[j[i]]
            splits[name] = identification[split[i]]
        for i in range(len(j)):
            if i not in used:
                used.update(traversal(i, split, j))
                visit(1 - shore, identification[i])

    visit(0, None)
    assert next(iterator, None) is None
    return tuple(tuple(p[i] for i in range(next_id)) for p in [*tables, partners])


def rooted_record(*perms):
    order = traversal(0, *perms)
    index = {d: i for i, d in enumerate(order)}
    return tuple(tuple(index[p[d]] for d in order) for p in perms)


def test(bundles):
    p, rho, types = substrate(bundles)
    size = len(types)
    sigma = product(inverse(p), rho)
    assert number(p) + number(rho) + number(sigma) == size + 2
    assert number(p, rho) == 1
    forest_count = sphere_count = 0
    for pairs in pairings(tuple(range(size))):
        j = list(range(size))
        component = list(range(len(bundles)))
        for i, k in pairs:
            j[i], j[k] = k, i
            a, b = component[types[i]], component[types[k]]
            component = [a if t == b else t for t in component]
        h = len(set(component))
        rank = len(pairs) - len(bundles) + h
        group = pair_group(p, rho, j)
        assert group.abelianisation().rank() == rank
        if rank:
            continue
        assert group.countGenerators() == 0
        forest_count += 1
        blue = product(inverse(rho), j)
        assert number(blue, sigma) == 1
        direct = number(blue) + number(product(sigma, blue)) + number(sigma) == size + 2
        projected = []
        for rot in (p, rho):
            components = len(set(orbit_labels(rot, j)))
            twice_genus = 2 * components - number(rot) + len(pairs) - number(product(rot, j))
            projected.append((components, twice_genus))
        assert direct == (sum(v for v, _ in projected) == h + 1 and all(not g for _, g in projected))
        if direct:
            records = encode_tree(p, rho, j, types)
            assert rooted_record(*decode_tree(records)) == rooted_record(p, rho, j)
        sphere_count += direct
    assert forest_count == prufer_count([weight for _, _, weight in bundles])
    return forest_count, sphere_count


if __name__ == '__main__':
    path = [(0, 0), (1, 0), (1, 1), (2, 1), (2, 2)]
    star = [(0, i) for i in range(5)]
    fork = [(0, 0), (0, 1), (0, 2), (1, 2), (1, 3)]
    tests = [
        (path, (1, 2, 2, 2, 1)),
        (star, (1, 2, 2, 2, 1)),
        (fork, (1, 2, 2, 2, 1)),
        (path + [(3, 2)], (1, 1, 1, 2, 2, 1)),
        (fork, (1, 1, 2, 3, 1)),
    ]
    for shape, weights in tests:
        print(test([(a, b, w) for (a, b), w in zip(shape, weights)]))
