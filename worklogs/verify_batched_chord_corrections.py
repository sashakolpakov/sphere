"""Check the integer matvec from the batched chord-correction proof."""

from collections import defaultdict
from itertools import permutations
from random import Random


class Correction:
    def __init__(self, closing_rank, fanout):
        self.rank = closing_rank
        self.fanout = fanout
        self.grids = []
        self.types = defaultdict(list)
        self.partition(list(range(len(closing_rank))))

    def register(self, points, order):
        self.types[tuple(order)].append(tuple(points))

    def partition(self, points):
        size = len(points)
        by_closing = sorted(range(size), key=lambda j: self.rank[points[j]])
        if size <= self.fanout:
            self.register(points, by_closing)
            return

        # floor(j * fanout / size) gives balanced consecutive closing slabs.
        slabs = [[] for _ in range(self.fanout)]
        slot = [0] * size
        for j, position in enumerate(by_closing):
            slot[position] = j * self.fanout // size
        cells = []
        for j, point in enumerate(points):
            slabs[slot[j]].append(point)
            cells.append((point, j // self.fanout, slot[j]))
        rows = (size + self.fanout - 1) // self.fanout
        self.grids.append((rows, cells))

        for start in range(0, size, self.fanout):
            batch = points[start:start + self.fanout]
            order = sorted(range(len(batch)), key=lambda j: (slot[start + j], -j))
            self.register(batch, order)
        for slab in slabs:
            self.partition(slab)

    def apply(self, values):
        result = [0] * len(values)
        width = self.fanout
        for rows, cells in self.grids:
            sums = [[0] * (width + 1) for _ in range(rows + 1)]
            for point, row, col in cells:
                sums[row][col] += values[point]
            for row in range(rows):
                for col in reversed(range(width)):
                    sums[row][col] += sums[row][col + 1]
            for row in reversed(range(rows)):
                for col in range(width):
                    sums[row][col] += sums[row + 1][col]
            for point, row, col in cells:
                result[point] += sums[row + 1][col + 1]

        for order, occurrences in self.types.items():
            size = len(order)
            total = [sum(values[points[j]] for points in occurrences)
                     for j in range(size)]
            rank = [0] * size
            for j, position in enumerate(order):
                rank[position] = j
            # One triangular half applied to the sum of all these occurrences.
            shared = [sum(total[j] for j in range(i + 1, size) if rank[i] < rank[j])
                      for i in range(size)]
            suffix = [0] * size
            for points in reversed(occurrences):
                full = [0] * size
                acc = 0
                for j in reversed(order):
                    full[j] = acc
                    acc += suffix[j]
                acc = 0
                for j, point in enumerate(points):
                    full[j] -= acc
                    acc += suffix[j]
                    result[point] += shared[j] - full[j]
                for j, point in enumerate(points):
                    suffix[j] += values[point]
        return result


def check(chords, fanout):
    # Chords are oriented toward the later endpoint and sorted by opening.
    size = len(chords)
    diagram = Correction([b for _, b in chords], fanout)
    columns = []
    for j in range(size):
        basis = [int(i == j) for i in range(size)]
        column = diagram.apply(basis)
        # Subtract the interspersed-endpoint correction X, on this basis column.
        columns.append([v - int(a < chords[j][1]) for v, (a, _) in zip(column, chords)])
    for i, (a, b) in enumerate(chords):
        for j, (c, d) in enumerate(chords):
            expected = int(a < c < b < d) - int(c < a < d < b)
            assert columns[j][i] - columns[i][j] == expected, (chords, fanout, i, j)


def matchings(points):
    if not points:
        yield []
        return
    for j in range(1, len(points)):
        for rest in matchings(points[1:j] + points[j + 1:]):
            yield [(points[0], points[j]), *rest]


def main():
    permutations_checked = 0
    for size in range(1, 8):
        for perm in permutations(range(size)):
            chords = [(i, size + value) for i, value in enumerate(perm)]
            for fanout in (2, 3):
                check(chords, fanout)
                permutations_checked += 1
    chord_checks = 0
    for size in range(1, 6):
        for chords in matchings(list(range(2 * size))):
            check(chords, 2)
            chord_checks += 1
    rng = Random(1807)
    for size in (12, 25, 48):
        for fanout in (2, 3, 5):
            points = list(range(2 * size))
            rng.shuffle(points)
            chords = sorted(tuple(sorted(pair)) for pair in zip(points[::2], points[1::2]))
            check(chords, fanout)
            chord_checks += 1
    print(f"Verified {permutations_checked} permutation/fanout cases and "
          f"{chord_checks} general chord cases by exact integer matvecs.")


if __name__ == "__main__":
    main()
