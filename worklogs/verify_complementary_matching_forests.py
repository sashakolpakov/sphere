"""Compare complementary forest pairs and loop contraction on small paired port tables."""

from itertools import combinations, permutations


def product(a, b):
    return tuple(a[i] for i in b)


def inverse(a):
    result = [0] * len(a)
    for i, j in enumerate(a):
        result[j] = i
    return tuple(result)


def orbit_labels(*perms):
    labels = [-1] * len(perms[0])
    for root in range(len(labels)):
        if labels[root] >= 0:
            continue
        queue = [root]
        labels[root] = root
        for i in queue:
            for p in perms:
                target = p[i]
                if labels[target] == -1:
                    labels[target] = root
                    queue.append(target)
    return labels


def number(*perms):
    return len(set(orbit_labels(*perms)))


def planar_data(p, matching):
    faces = number(p)
    corners = orbit_labels(product(p, matching))
    vertices = len(set(corners))
    components = number(p, matching)
    edges = [(corners[i], corners[i + 1]) for i in range(0, len(p), 2)]
    if faces - len(edges) + vertices == 2 * components:
        return faces, vertices, vertices - components, edges
    return None


def independent(edges, chosen):
    parent = list(range(2 * len(edges)))

    def root(u):
        while parent[u] != u:
            u = parent[u]
        return u

    for i in chosen:
        a, b = map(root, edges[i])
        if a == b:
            return False
        parent[a] = b
    return True


def loop_contraction(left, right):
    left, right = left[:], right[:]
    while left:
        for i, ((a, b), (u, v)) in enumerate(zip(left, right)):
            if a == b and u == v:
                return False
            if a == b or u == v:
                break
        else:
            return False
        del left[i]
        del right[i]
        if a == b:
            right = [(u if x == v else x, u if y == v else y) for x, y in right]
        else:
            left = [(a if x == b else x, a if y == b else y) for x, y in left]
    return True


def census(size):
    matching = tuple(i ^ 1 for i in range(size))
    edges = set(range(size // 2))
    charts = {}
    for p in permutations(range(size)):
        data = planar_data(p, matching)
        if data is not None:
            charts[p] = data
    counts = [0, 0, 0]
    for p, (cp, xp, rank, left) in charts.items():
        for rho, (cr, xr, _, right) in charts.items():
            if cp + cr != xp + xr:
                continue
            sigma = product(inverse(p), rho)
            if number(sigma) + cp + cr != size + 2 or number(p, rho) != 1:
                continue
            if number(sigma, product(inverse(rho), matching)) != 1:
                continue
            pairs = sum(
                independent(left, chosen) and independent(right, edges.difference(chosen))
                for chosen in combinations(edges, rank)
            )
            assert loop_contraction(left, right) == (pairs == 1)
            counts[min(2, pairs)] += 1
    return counts


if __name__ == "__main__":
    expected = {2: [0, 2, 0], 4: [8, 136, 2], 6: [6048, 39248, 1568]}
    for size, target in expected.items():
        result = census(size)
        assert result == target, (size, result)
        print(size, result)
