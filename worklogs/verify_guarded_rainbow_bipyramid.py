"""Encode and peel two-choice Pachner pairs relative to a five-vertex bipyramid."""

from itertools import combinations, product

from verify_negative_cost_socket_words import Perm4, Triangulation3, framed_ball_key


class Ball:
    def __init__(self):
        self.cells = {}
        self.neighbours = {}
        self.serial = 0
        first = self.cell((0, 1, 2, 3))
        second = self.cell((0, 1, 2, 4))
        self.pair(first, second, frozenset((0, 1, 2)))
        self.active = first, second

    def cell(self, names):
        i = self.serial
        self.serial += 1
        self.cells[i] = tuple(sorted(names))
        return i

    def pair(self, i, j, face):
        self.neighbours[i, face] = j
        self.neighbours[j, face] = i

    def faces(self, i):
        return [frozenset(f) for f in combinations(self.cells[i], 3)]

    def move(self, kept):
        i, j = self.active
        rim = frozenset(self.cells[i]) & frozenset(self.cells[j])
        assert self.neighbours[i, rim] == j and kept in rim
        tips = (set(self.cells[i]) | set(self.cells[j])) - rim
        outside = {}
        for old in (i, j):
            for f in self.faces(old):
                mate = self.neighbours.pop((old, f), None)
                if f != rim:
                    outside[f] = mate
            del self.cells[old]
        new = {missing: self.cell((rim - {missing}) | tips) for missing in rim}
        for missing, t in new.items():
            for f in self.faces(t):
                if f in outside:
                    if outside[f] is not None:
                        self.pair(t, outside[f], f)
                else:
                    (opposite,) = rim - {missing} - f
                    self.pair(t, new[opposite], f)
        self.active = tuple(t for missing, t in new.items() if missing != kept)

    def boundary(self, region):
        return {
            f: i
            for i in region
            for f in self.faces(i)
            if self.neighbours.get((i, f)) not in region
        }

    def native_key(self):
        tri = Triangulation3()
        rep = {i: tri.newTetrahedron() for i in self.cells}
        for (i, face), j in self.neighbours.items():
            if i >= j:
                continue
            near, far = self.cells[i], self.cells[j]
            (left,) = set(near) - face
            (right,) = set(far) - face
            p = Perm4(*(far.index(right if a == left else a) for a in near))
            rep[i].join(near.index(left), rep[j], p)
        outer = self.boundary(set(self.cells))
        frames = []
        for face in ((0, 1, 3), (0, 1, 4)):
            i = outer[frozenset(face)]
            order = self.cells[i]
            (last,) = set(order) - set(face)
            frames.append(
                (rep[i].index(), tuple(order.index(a) for a in (*face, last)))
            )
        assert tri.isBall() and tri.countVertices() == 5
        return framed_ball_key(tri, frames)


def local_chart(x, y, s, a, t):
    return {
        h: (frozenset((other, s, a)), frozenset((other, s, t)))
        for h, other in ((x, y), (y, x))
    }


def check(word, extra):
    ball = Ball()
    x, y, s, a, t = 0, 1, 2, 3, 4
    for bit in word:
        kept, other = (y, x) if bit else (x, y)
        ball.move(kept)
        ball.move(a)
        x, y, a = a, other, kept
    if extra:
        ball.move(x)
    key = ball.native_key()
    inside = set(ball.cells)
    x, y, s, a, t = 0, 1, 2, 3, 4
    recovered = []
    for _ in word:
        outer = ball.boundary(inside)
        options = {
            h: outer[f]
            for h, (f, g) in local_chart(x, y, s, a, t).items()
            if outer[f] == outer[g]
        }
        assert len(options) == 1
        (kept,) = options
        other = y if kept == x else x
        recovered.append(int(kept == y))
        inside.remove(options[kept])
        outer = ball.boundary(inside)
        f, g = local_chart(kept, a, t, other, s)[a]
        assert outer[f] == outer[g]
        inside.remove(outer[f])
        x, y, a = a, other, kept
    assert recovered == list(word)
    return key


def main():
    total = 0
    for length in range(8):
        for extra in (False, True):
            keys = {check(w, extra) for w in product((0, 1), repeat=length)}
            assert len(keys) == 2**length
            total += len(keys)
    print(
        f"{total} native ball charts distinguished and decoded, including odd and even move lengths."
    )


if __name__ == "__main__":
    main()
