"""Construct neutral switches from supplied full-clock matchings to two caps."""

from verify_two_stem_rotation_transfers import circuits


def inverse_defect(x):
    n = len(x)
    dual = tuple((j-1) % n for j in x)
    return sum(1 for _ in circuits(x)) + sum(1 for _ in circuits(dual))


class StripPath:
    def __init__(self, matching):
        self.x = list(matching)
        self.n = len(matching)
        self.defect = inverse_defect(matching)
        self.steps = 0
        assert all(self.x[j] == i for i, j in enumerate(self.x))

    def switch(self, a, b):
        assert a != b
        self.x[a], self.x[b] = self.x[b], self.x[a]
        self.steps += 1
        assert inverse_defect(self.x) == self.defect

    def collapse_tree(self):
        while True:
            dual = tuple((j-1) % self.n for j in self.x)
            component = {x: i for i, cycle in enumerate(circuits(dual)) for x in cycle}
            if max(component.values()) == 0:
                break
            a = next(i for i, j in enumerate(self.x) if component[i] != component[j])
            self.switch(a, self.x[a])
        self.mates = self.x.copy()
        self.slots = [None if j == i else i for i, j in enumerate(self.x)]
        assert None in self.slots

    def active(self):
        return [j for j in self.slots if j is not None]

    def adjacent(self, endpoint, delta):
        order = self.active()
        return order[(order.index(endpoint)+delta) % len(order)]

    def jump(self, endpoint, hole):
        a = self.slots.index(endpoint)
        c = self.x[a]
        assert self.slots[hole] is None and hole == self.x[hole]
        self.switch(a, hole)
        self.switch(a, c)
        self.slots[a], self.slots[hole] = None, endpoint
        assert self.x[hole] == c and self.x[a] == a

    def move_before(self, endpoint, target):
        if self.adjacent(target, -1) == endpoint:
            return
        b = self.slots.index(target)
        hole = (b-1) % self.n
        while self.slots[hole] is not None:
            hole = (hole-1) % self.n
        while (hole+1) % self.n != b:
            nxt = (hole+1) % self.n
            self.jump(self.slots[nxt], hole)
            hole = nxt
        self.jump(endpoint, hole)

    def move_after(self, endpoint, target):
        if self.adjacent(target, 1) != endpoint:
            self.move_before(endpoint, self.adjacent(target, 1))

    def normalize(self):
        self.collapse_tree()
        parked = []
        while len(parked) < len(self.active()):
            order = self.active()
            if parked:
                i = order.index(parked[0])
                order = order[i:]+order[:i]
                assert order[:len(parked)] == parked
                order = order[len(parked):]
            a, b, c, d = next(
                (a, b, self.mates[a], self.mates[b])
                for i, a in enumerate(order)
                for b in order[i+1:order.index(self.mates[a])]
                if order.index(self.mates[b]) > order.index(self.mates[a]))
            while self.adjacent(b, -1) != a:
                self.move_after(self.adjacent(b, -1), d)
            while self.adjacent(b, 1) != c:
                self.move_before(self.adjacent(b, 1), d)
            while self.adjacent(c, 1) != d:
                self.move_before(self.adjacent(c, 1), a)
            if parked:
                while self.adjacent(parked[-1], 1) != a:
                    self.move_after(self.adjacent(a, -1), d)
            parked.extend((a, b, c, d))
        if parked:
            order = self.active()
            i = order.index(parked[0])
            assert order[i:]+order[:i] == parked
        return self.steps


def verify(pairs, n):
    x = list(range(n))
    for a, b in pairs:
        assert x[a] == a and x[b] == b and a != b
        x[a], x[b] = b, a
    return StripPath(x).normalize()


if __name__ == '__main__':
    examples = [
        (12, [(0, 6), (1, 8), (2, 11), (3, 5), (4, 7), (9, 10)]),
        (17, [(0, 8), (1, 12), (2, 14), (3, 10), (4, 15), (5, 11), (6, 13), (7, 9)]),
        (24, [(0, 13), (1, 8), (2, 19), (3, 14), (4, 6), (5, 21), (7, 11),
              (9, 16), (10, 18), (12, 17), (15, 22), (20, 23)]),
    ]
    print('Verified every individual switch in paths of lengths',
          [verify(pairs, n) for n, pairs in examples])
