"""Certify a planar chart that reads all voltages on the ten-site fifth-order base."""

from collections import defaultdict


A = (1, 3, 4, 2, 0, 6, 8, 9, 7, 5)
P = (5, 4, 3, 6, 2, 9, 8, 0, 7, 1)
F = (0, 1, 2, 3, 4, 0, 5, 6, 7, 8)
PAIRS = (
    (3, 11), (23, 26), (6, 24), (20, 13), (12, 19), (27, 5),
    (14, 21), (25, 4), (0, 7), (18, 30), (2, 16), (29, 9),
    (8, 28), (31, 1), (10, 22), (17, 15),
)


def inverse(word):
    return tuple(-x for x in reversed(word))


def cycles(perm):
    used = set()
    for start in range(len(perm)):
        if start in used:
            continue
        block = []
        i = start
        while i not in used:
            used.add(i)
            block.append(i)
            i = perm[i]
        yield block


def peripheral_words(seam):
    pinv = tuple(P.index(i) for i in range(10))
    words = []
    for dirn in (P, pinv):
        for orbit in cycles(tuple(A[j] for j in dirn)):
            word = []
            for i in orbit:
                j = dirn[i]
                if seam and dirn == P and j == 0:
                    word.append(9)
                if seam and dirn == pinv and i == 0:
                    word.append(-9)
                word.extend(n for n in (-F[j], F[A[j]]) if n)
            words.append(tuple(word))
    return words + ([(-9,), (9,)] if seam else [])


class Partition:
    def __init__(self, n):
        self.parent = list(range(n))

    def root(self, i):
        while self.parent[i] != i:
            self.parent[i] = self.parent[self.parent[i]]
            i = self.parent[i]
        return i

    def join(self, i, j):
        i = self.root(i)
        j = self.root(j)
        if i == j:
            return False
        self.parent[j] = i
        return True


def loop_words(edges):
    steps = defaultdict(list)
    for i, j, x in edges:
        steps[i].append((j, x))
        steps[j].append((i, -x))
    root = min(steps)
    path = {root: ()}
    todo = [root]
    while todo:
        i = todo.pop()
        for j, x in steps[i]:
            if j not in path:
                path[j] = path[i] + (x,)
                todo.append(j)
    assert len(path) == len(steps)
    return [path[i] + (x,) + inverse(path[j]) for i, j, x in edges]


def generates(words, rank):
    # Fold paths spelling the generators, with all their endpoints at 0.
    edges = []
    size = 1
    for w in words:
        i = 0
        for j, x in enumerate(w):
            target = 0 if j + 1 == len(w) else size
            if target:
                size += 1
            edges.extend(((i, x, target), (target, -x, i)))
            i = target
    part = Partition(size)
    while True:
        seen = {}
        for i, x, j in edges:
            key = part.root(i), x
            value = part.root(j)
            if key in seen and part.join(value, seen[key]):
                break
            seen[key] = value
        else:
            root = part.root(0)
            return all(seen.get((root, x)) == root for x in range(1, rank + 1))


def verify(seam):
    faces = peripheral_words(seam)
    labels = [x for w in faces for x in w]
    old = [i for i, x in enumerate(labels) if abs(x) != 9]
    pairs = [(old[i], old[j]) for i, j in PAIRS]
    if seam:
        for target in (-2, -1):
            j = len(labels) + target
            i = next(i for i, x in enumerate(labels[:-2]) if x == -labels[j])
            pairs.append((i, j))
    vertices = Partition(len(labels))
    polygons = Partition(len(faces))
    successor = []
    belongs = []
    for j, w in enumerate(faces):
        i = len(successor)
        successor.extend(i + (s + 1) % len(w) for s in range(len(w)))
        belongs.extend([j] * len(w))
    assert sorted(k for pair in pairs for k in pair) == list(range(len(labels)))
    for i, j in pairs:
        assert labels[i] == -labels[j]
        vertices.join(i, successor[j])
        vertices.join(successor[i], j)
        polygons.join(belongs[i], belongs[j])
    assert len({polygons.root(j) for j in range(len(faces))}) == 1
    assert len({vertices.root(i) for i in range(len(labels))}) == 8
    assert 8 - len(pairs) + len(faces) == 2
    edges = [(vertices.root(i), vertices.root(successor[i]), labels[i]) for i, j in pairs]
    assert generates(loop_words(edges), 8 + int(seam))


if __name__ == "__main__":
    verify(False)
    verify(True)
    print("Certified both planar charts and generation of F8 and F9.")
