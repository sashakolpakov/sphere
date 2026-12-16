"""Check the signed turn rotations of three consecutive prefix-register cuts."""

from itertools import permutations

from verify_four_pivot_packet_clock import check


def orbit_count(darts, maps):
    unseen = set(darts)
    count = 0
    while unseen:
        count += 1
        stack = [unseen.pop()]
        while stack:
            dart = stack.pop()
            for perm in maps:
                other = perm[dart]
                if other in unseen:
                    unseen.remove(other)
                    stack.append(other)
    return count


class SignedArray:
    def __init__(self, data):
        self.rows = [list(row) for row in data.rows]
        self.names = {s: data.names[s] + 1 for row in self.rows for s in row}
        self.rings = {x + 1: slots.copy() for x, slots in data.orders.items()}
        self.next_site = max(self.names) + 1

    def new_site(self, name):
        site = self.next_site
        self.next_site += 1
        self.names[site] = name
        return site

    def word(self, row):
        return [self.names[s] for s in self.rows[row]]

    def geometry(self):
        across, rotate, pole = {}, {}, {}
        for row in self.rows:
            for s, u in zip(row, row[1:] + row[:1]):
                left, right = (s, 1), (u, 0)
                across[left], across[right] = right, left
        for name, slots in self.rings.items():
            for side in (0, 1):
                rotation = [(s, int(side == (self.names[s] > 0))) for s in slots]
                if side == 0:
                    rotation.reverse()
                for left, right in zip(rotation, rotation[1:] + rotation[:1]):
                    rotate[left], pole[left] = right, (name, side)
        assert set(across) == set(rotate)
        return across, rotate, pole

    def check_plane(self):
        across, rotate, _ = self.geometry()
        faces = {d: rotate[across[d]] for d in across}
        components = orbit_count(across, (across, rotate))
        assert (
            2 * len(self.rings) - len(across) // 2 + orbit_count(across, (faces,))
            == 2 * components
        )

    def cut(self, multiplier, shore):
        across, rotate, pole = self.geometry()
        assert (multiplier, 0) not in shore and (multiplier, 1) in shore
        ends, signs = {}, {}
        for departure, arrival in across.items():
            if departure[1] != 1:
                continue
            source_on_shore = pole[departure] in shore
            if source_on_shore == (pole[arrival] in shore):
                continue
            zero_end = arrival if source_on_shore else departure
            site = departure[0]
            ends[zero_end] = site
            signs[site] = multiplier if source_on_shore else -multiplier

        def boundary(start):
            circuit, visited = [], set()
            dart = start
            while dart not in visited:
                circuit.append(dart)
                visited.add(dart)
                dart = rotate[dart]
                while (pole[dart] in shore) == (pole[across[dart]] in shore):
                    dart = rotate[across[dart]]
            assert dart == start
            return circuit

        if not ends:
            return None
        zero = boundary(next(iter(ends)))
        if len(zero) != len(ends):
            return None
        if boundary(across[zero[0]]) != [across[d] for d in zero[:1] + zero[:0:-1]]:
            return None

        degree = len(self.rings[multiplier])
        new = {s: self.new_site(name) for s, name in signs.items()}
        self.rings[multiplier] = [new[ends[d]] for d in reversed(zero)]
        for h, row in enumerate(self.rows):
            revised = []
            for s in row:
                if abs(self.names[s]) != multiplier:
                    revised.append(s)
                if s in new:
                    revised.append(new[s])
            self.rows[h] = revised
        self.check_plane()
        return degree, len(ends)

    def triangle_clock(self, row_number):
        row = self.rows[row_number]
        first_gap = max(self.rings) + 1
        gaps = [first_gap + i for i in range(len(row))]
        incoming = [self.new_site(name) for name in gaps]
        outgoing = [self.new_site(-name) for name in gaps]
        cells = {}
        for i, site in enumerate(row):
            triangle = [incoming[i - 1], site, outgoing[i]]
            h = len(self.rows) if i else row_number
            if i:
                self.rows.append(triangle)
            else:
                self.rows[h] = triangle
            self.rings[gaps[i]] = [incoming[i], outgoing[i]]
            cells[self.names[site]] = (gaps[i - 1], gaps[i], h)
        root_pin = self.new_site(gaps[-1])
        self.rows.append([root_pin])
        self.rings[gaps[-1]].append(root_pin)
        self.check_plane()
        return cells

    def linear_clock(self, row_number, first):
        row = self.rows[row_number]
        at = next(i for i, site in enumerate(row) if self.names[site] == first)
        row = row[at:] + row[:at]
        start = max(self.rings) + 1
        gaps = [start + i for i in range(len(row))]
        negative = [self.new_site(-name) for name in gaps]
        positive = [self.new_site(name) for name in gaps]
        cells = []
        for i, site in enumerate(row):
            entry = [positive[i - 1]] if i else []
            triangle = entry + [site, negative[i]]
            if i:
                cells.append(len(self.rows))
                self.rows.append(triangle)
            else:
                cells.append(row_number)
                self.rows[row_number] = triangle
            self.rings[gaps[i]] = [negative[i], positive[i]]
        terminal = len(self.rows)
        self.rows.append([positive[-1]])
        self.check_plane()
        return gaps, [self.names[s] for s in row], cells, terminal

    def split(self, h, first, length):
        row = self.rows[h]
        start = next(i for i, s in enumerate(row) if self.names[s] == first)
        row = row[start:] + row[:start]
        name = max(self.rings) + 1
        positive, negative = self.new_site(name), self.new_site(-name)
        self.rows[h] = [positive] + row[length:]
        definition = len(self.rows)
        self.rows.append(row[:length] + [negative])
        self.rings[name] = [positive, negative]
        self.check_plane()
        return name, definition

    def make_positive(self):
        # A separate positive letter and a bigon for every negative occurrence.
        for x, ring in list(self.rings.items()):
            for i, s in enumerate(ring):
                if self.names[s] > 0:
                    continue
                inverse = max(self.rings) + 1
                forward, backward = self.new_site(x), self.new_site(inverse)
                self.rows.append([forward, backward])
                self.names[s] = inverse
                self.rings[x][i] = forward
                self.rings[inverse] = [s, backward]
        assert all(s > 0 for h in range(len(self.rows)) for s in self.word(h))
        self.check_plane()


def cyclically_equal(left, right):
    if len(left) != len(right):
        return False
    return not left or any(left[i:] + left[:i] == right for i in range(len(left)))


def check_intervals(k):
    g = 4 * k + 1
    bins = [list(range(i, g, 4)) for i in range(4)]
    bins[1].reverse()
    bins[3].reverse()
    costs = []

    def inspect(data, back, begin, w):
        for start in range(k - 1):
            for end in range(start + 1, k):
                array = SignedArray(data)
                gaps = array.triangle_clock(1)
                clock = [w(i) + 1 for i in bins[2][start:end]]
                label = bins[2][end]
                b = w(label) + 1
                a = gaps[clock[0]][0]
                last = gaps[clock[-1]][1]
                after, row_b = gaps[b][1:]
                ends = {gaps[x][1] for x in clock}
                all_poles = {(x, side) for x in array.rings for side in (0, 1)}
                gauge = array.cut(a, all_poles - {(x, 0) for x in ends | {a}})
                assert gauge == (2, 2)
                assert cyclically_equal(array.word(row_b), [a, last, b, -after])
                packet = {
                    (last, 1),
                    (b, 0),
                    (b, 1),
                    (1 + label, 0),
                    (1 + g + (label - 1) % g, 1),
                }
                transfer = array.cut(last, packet)
                assert transfer and cyclically_equal(
                    array.word(row_b), [a, b, last, -after]
                )
                new, moved = array.split(row_b, a, 2)
                regauge = array.cut(new, {(new, 1)} | {(x, 0) for x in ends})
                assert regauge
                assert cyclically_equal(array.word(moved), [a, b, -new])
                for j, x in enumerate(clock):
                    left, right, row = gaps[x]
                    assert cyclically_equal(
                        array.word(row), [left if j else new, x, -right]
                    )
                assert cyclically_equal(array.word(row_b), [last, -after])
                # Numerical rail, packet triples, true pairs and unary pins.
                for h in [0, *range(2, begin)]:
                    assert cyclically_equal(
                        array.word(h), [data.names[s] + 1 for s in data.rows[h]]
                    )
                before = sum(map(len, array.rows))
                negatives = sum(array.names[s] < 0 for row in array.rows for s in row)
                array.make_positive()
                assert sum(map(len, array.rows)) == before + 2 * negatives
                costs.append((gauge, transfer, regauge))

    check(sum(bins, []), inspect)
    return costs


def check_sequences(k, orders):
    g = 4 * k + 1
    bins = [list(range(i, g, 4)) for i in range(4)]
    bins[1].reverse()
    bins[3].reverse()
    count = 0

    def inspect(data, back, begin, w):
        nonlocal count
        for order in orders:
            array = SignedArray(data)
            gaps, words, rows, terminal = array.linear_clock(1, w(bins[2][0]) + 1)
            frozen, removed = [], set()
            for index in order:
                label = bins[2][index]
                b = w(label) + 1
                assert words[index] == b
                if index:
                    predecessor = gaps[index - 1]
                    packet = {
                        (predecessor, 1),
                        (b, 0),
                        (b, 1),
                        (1 + label, 0),
                        (1 + g + (label - 1) % g, 1),
                    }
                    transfer = array.cut(predecessor, packet)
                    assert transfer == (2, 7 if index == k - 1 else 8)
                suffix_poles = {(name, 0) for name in gaps[index:]} | {(b, 0)}
                all_poles = {(x, side) for x in array.rings for side in (0, 1)}
                gauge = array.cut(b, all_poles - suffix_poles)
                # Price this particular physical choice of shores, including older gaps.
                overtaken = sum(5 if j == k - 1 else 6 for j in removed if j > index)
                assert gauge == (4, 4 + overtaken)
                frozen.append(b)
                removed.add(index)
                assert cyclically_equal(array.word(terminal), frozen + [gaps[-1]])
                for i, row in enumerate(rows):
                    left = [gaps[i - 1]] if i else []
                    middle = [] if i in removed else [words[i]]
                    assert cyclically_equal(array.word(row), left + middle + [-gaps[i]])
                for h in [0, *range(2, begin)]:
                    assert cyclically_equal(
                        array.word(h), [data.names[s] + 1 for s in data.rows[h]]
                    )
            array.make_positive()
            count += 1

    check(sum(bins, []), inspect)
    return count


if __name__ == "__main__":
    for k in (4, 8):
        costs = check_intervals(k)
        print(
            f"k={k}: {len(costs)} intervals, distinct (old degree, crossings) triples {sorted(set(costs))}"
        )
    print(f"complete four-letter orders: {check_sequences(4, permutations(range(4)))}")
    print(
        f"complete eight-letter orders, increasing and decreasing: {check_sequences(8, (tuple(range(8)), tuple(reversed(range(8)))))}"
    )
