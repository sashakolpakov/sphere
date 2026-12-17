"""Construct regular barbell lifts from a chosen face of the parent action."""

from collections import deque

from verify_four_comparisons_for_paired_doublets import compose, cycles, inverse
from verify_imprimitive_barbell_lifts import lifted_table


def rotations(z):
    b = len(z)
    return [s for s in range(b) if all(z[(i+s) % b] == (j+s) % b for i, j in enumerate(z))]


def face_tree(z):
    b = len(z)
    successor = [(i+1) % b for i in range(b)]
    white = cycles(compose(z, successor))
    black = cycles(z)
    assert len(white) + len(black) == b + 1
    black_of = {i: f for f, face in enumerate(black) for i in face}
    white_of = {i: f for f, face in enumerate(white, len(black)) for i in face}
    ends = [(black_of[i], white_of[(i-1) % b]) for i in range(b)]
    return black, ends, white_of[b-1]


def regular_page(z, k, target):
    b = len(z)
    black, ends, seam = face_tree(z)
    adjacency = [[] for _ in range(b+1)]
    for j, (u, v) in enumerate(ends):
        adjacency[u].append((v, j))
        adjacency[v].append((u, j))
    parents = {seam: None}
    queue = deque([seam])
    while queue:
        v = queue.popleft()
        for u, j in adjacency[v]:
            if u not in parents:
                parents[u] = v, j
                queue.append(u)
    assert len(parents) == b+1
    voltage = [0]*b
    v = target
    while v != seam:
        u, j = parents[v]
        voltage[j] = -1 if v < len(black) else 1
        v = u
    result = [z[i % b] + b*((i//b + voltage[i % b]) % k) for i in range(b*k)]
    x = [(i+1) % (b*k) for i in range(b*k)]
    assert len(cycles(result)) + len(cycles(compose(result, x))) == b*k+1
    return result


def separated(z):
    b = len(z)
    return all(z[i] == i or z[(i+1) % b] == (i+1) % b for i in range(b))


def canonical(z):
    b = len(z)
    return min(tuple((z[(i+s) % b] - s) % b for i in range(b)) for s in range(b))


def checked_sphere(z, use_regina=False):
    d = len(z)
    x = [(i+1) % d for i in range(d)]
    y = compose(inverse(x), compose(z, x))
    t = compose(inverse(x), y)
    assert compose(inverse(t), compose(y, t)) == z
    assert separated(y)
    if use_regina:
        from verify_native_auxiliary_fold_spheres import native
        tri = native(*lifted_table(y))
        assert tri.size() == 12*d and tri.isValid() and tri.isClosed() and tri.isSphere()


def main():
    parents = {canonical([2, 1, 0, 3])}
    for _ in range(3):
        children = set()
        for parent in parents:
            b = len(parent)
            assert len(rotations(parent)) == 2
            good = set()
            for f in range(b+1):
                child = regular_page(parent, 2, f)
                if not separated(child) or len(rotations(child)) != 2:
                    continue
                checked_sphere(child, b == 4)
                good.add(canonical(child))
            assert len(good)*6 >= b
            assert children.isdisjoint(good)
            children.update(good)
        print(f"degree {2*b}, distinct selected actions {len(children)}")
        parents = children
    for k in (3, 4, 5):
        parent = [2, 1, 0, 3]
        pages = {tuple(regular_page(parent, k, f)) for f in range(5)}
        assert len(pages) == 5
        for page in pages:
            if separated(page):
                checked_sphere(list(page))


if __name__ == "__main__":
    main()
