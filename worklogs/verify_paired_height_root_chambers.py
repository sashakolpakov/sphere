"""Check exact native C-arc cycles and the two-sided neutral-port assignments."""

from collections import Counter
from random import Random

from verify_alternating_guard_returns import cycles, guard, rotation, variable


LOCAL = (
    ("12",),
    ("03", "12"),
    ("0A", "3D", "12"),
    ("3D", "012ABC"),
    ("01DC",),
    ("2C", "01DAB3"),
)
PHASES = ("BBBB", "HBBB", "HHBB", "HTBB", "HTHB", "HTHH")


def cyclic(raw):
    row = tuple(raw)
    return min(row[k:] + row[:k] for k in range(len(row)))


def inverse(word):
    return tuple(-v if v % 2 else v for v in reversed(word))


def reduce_word(word):
    stack = []
    for v in word:
        if stack and (stack[-1] == -v or stack[-1] == v and v % 2 == 0):
            stack.pop()
        else:
            stack.append(v)
    return tuple(stack)


def check(pairs):
    m = 2 * len(pairs)
    n = 4 * m
    mate = dict(pairs)
    mate.update((j, i) for i, j in pairs)
    name = lambda i, p: (4 * i + p) % n or n
    coord = lambda k: divmod(k % n, 4)
    successor = {}
    heights = {}
    for k, (i, j) in enumerate(pairs):
        u, s = (2 * k + 1,), (2 * k + 2,)
        for a, v, t in ((i, u, s), (j, inverse(u), u + s + inverse(u))):
            for p, word in enumerate(((), v, t, v)):
                heights[name(a, p)] = word
    for i in range(m):
        successor[name(i, 0)] = name(mate[(i-1) % m], 3)
        for p in range(1, 4):
            successor[name(i, p)] = name(mate[i], p-1)
    ao, = cycles(successor)
    ao = ao[ao.index(n):] + ao[:ao.index(n)]
    a_names = [0] + [v for j in ao for v in ((-j, j) if j < n else (j,))]
    c_names = [0] + [v for j in range(1, n+1) for v in ((j, -j) if j < n else (j,))]
    clock = rotation([[("a", j) for j in a_names], [("c", j) for j in c_names]])
    for i in range(m):
        x, y = ("y", name(i, 1)), ("y", name(i, 3))
        clock[x], clock[y] = y, x

    def chamber(word):
        letter = word[0]
        return pairs[(abs(letter)-1)//2][int(letter > 0 and letter % 2 == 1)]

    for stage, phases in enumerate(PHASES):
        moves = {}
        for j in c_names:
            state = {"B": "H2", "H": "H3", "T": "T"}[phases[coord(j)[1]]]
            moves.update(variable(j, state) if j > 0 else guard(j, False))
        chart = {s: clock.get(v, v) for s, v in moves.items()}
        rows = [[j for role, j in row if role == "c"] for row in cycles(chart)]
        expected = set()
        for i in range(m):
            for pattern in LOCAL[stage]:
                expected.add(cyclic(name(i, int(c)) if c.isdigit() else
                                    name(mate[i], ord(c)-ord("A")) for c in pattern))
        if stage == 0:
            expected.add(cyclic(name(i, p) for i in range(m) for p in (0, 3)))
        actual = Counter(cyclic(n if j == 0 else -j for j in row if j <= 0)
                         for row in rows if row)
        assert actual == Counter({w: 1 for w in expected})
        for row in rows:
            if not row:
                continue
            # Both halves of every C-arc, including both ends of the seam.
            for k, j in enumerate(row):
                if j <= 0:
                    assert row[(k+1) % len(row)] == (-j) % n + 1
            values = [heights[n if j == 0 else -j] if j <= 0 else inverse(heights[j])
                      for j in row]
            prefix = [()]
            for v in values:
                prefix.append(reduce_word(prefix[-1] + v))
            assert not prefix[-1]
            if stage == 0 and 0 in row:
                continue
            for root in set(prefix):
                visits = [reduce_word(inverse(root)+w) for w in prefix]
                classes = {chamber(w) for w in visits if w}
                assert len(classes) == 1
                for j, before, after in zip(row, visits, visits[1:]):
                    if not before and not after:
                        station, phase = coord(abs(j))
                        assert phase == 0
                        assert classes == {station if j <= 0 else (station-1) % m}


if __name__ == "__main__":
    r = Random(734)
    num = 0
    for m in (2, 4, 6, 12, 18, 32):
        for seed in range(4):
            stations = list(range(m))
            r.shuffle(stations)
            check(list(zip(stations[::2], stations[1::2])))
            num += 1
    print(f"verified six snapshots, neutral ports and signed chamber turns on {num} pair charts")
