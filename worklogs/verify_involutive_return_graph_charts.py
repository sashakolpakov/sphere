"""Compare the actual native vertices with the A,D and A,W chart quotient."""

from itertools import permutations

from verify_two_involutive_return_phases import compose, inverse


class Classes:
    def __init__(self, size):
        self.parent = list(range(size))

    def root(self, index):
        while self.parent[index] != index:
            self.parent[index] = self.parent[self.parent[index]]
            index = self.parent[index]
        return index

    def merge(self, left, right):
        self.parent[self.root(left)] = self.root(right)


def canonical(items):
    names = {}
    return tuple(names.setdefault(x, len(names)) for x in items)


def physical(a, t):
    count = len(a)
    sets = Classes(4 * count)
    for f, pairing, move in ((0, (1, 0, 2, 3), a), (2, (1, 2, 3, 0), t)):
        for i, j in enumerate(move):
            for v in range(4):
                if f != v:
                    sets.merge(4 * i + v, 4 * j + pairing[v])
    return canonical(sets.root(i) for i in range(4 * count))


def recovered(a, t):
    count = len(a)
    d = compose(inverse(t), compose(a, t))
    w = compose(t, compose(a, d))
    sets = Classes(3 * count)
    for i in range(count):
        for move, action in ((a, (1, 0, 2)), (d, (2, 1, 0)), (w, (0, 1))):
            for x, y in enumerate(action):
                sets.merge(3 * i + x, 3 * move[i] + y)
    winv = inverse(w)
    corners = []
    for i in range(count):
        corners.extend((3 * i, 3 * i + 1, 3 * winv[i] + 2, 3 * i + 2))
    return canonical(sets.root(i) for i in corners)


if __name__ == "__main__":
    checked = 0
    for count in range(1, 7):
        for pairs in range(count // 2 + 1):
            a = tuple(i ^ 1 if i < 2 * pairs else i for i in range(count))
            for t in permutations(range(count)):
                assert physical(a, t) == recovered(a, t)
                checked += 1
    print("Physical corner partitions and chart partitions agree on", checked, "tables.")
