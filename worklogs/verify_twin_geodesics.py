"""Check the two positive lists and their repeated-interval substitution."""

from collections import defaultdict
from itertools import permutations

from verify_paired_orbits import free, reverse
from verify_residue_complements import cycles, from_cycles, inv, length, mul

PACKET = (5, 0, 3, 6, 1, 4, 7, 2)


def connected(h, p):
    seen = {0}
    stack = [0]
    while stack:
        i = stack.pop()
        for j in (h[i], p[i]):
            if j not in seen:
                seen.add(j)
                stack.append(j)
    return len(seen) == len(h)


def rotate(word):
    return min(word[i:] + word[:i] for i in range(len(word)))


def equations(second):
    ans = [{}, {}]
    for i in range(len(second)):
        a, b = 2 * i + 1, 2 * i + 2
        u = tuple(
            x
            for j in range(i)
            if second.index(j) < second.index(i)
            for x in (-2 * j - 1, 2 * j + 2)
        )
        v = tuple(
            x
            for j in second[second.index(i) + 1 :]
            if j > i
            for x in (2 * j + 1, -2 * j - 2)
        )
        ans[0][i] = u + (-a,)
        ans[1][i] = v + (-b,)
    return ans


def packet():
    # Keep T as an independent free letter throughout the elimination.
    u, v = equations(PACKET)
    w = [*u.values(), *(r[:-1] + (17, r[-1]) for r in v.values())]
    out = [
        tuple(x for j in range(8) for x in (-2 * j - 1, 2 * j + 2)),
        tuple(x for j in PACKET for x in (2 * j + 1, -2 * j - 2)),
    ]
    while w:
        options = []
        for k, r in enumerate(w):
            for i, t in enumerate(r):
                if abs(t) > 16 or r.count(t) + r.count(-t) != 1:
                    continue
                val = r[i + 1 :] + r[:i]
                if t > 0:
                    val = reverse(val)
                options.append((len(val), abs(t), k, val))
        assert options
        _, t, k, val = min(options)
        del w[k]

        def repl(y, t=t, val=val):
            return free(
                *(val if i == t else reverse(val) if i == -t else (i,) for i in y)
            )

        w = [repl(r) for r in w]
        out = [repl(r) for r in out]
    assert out == [(), ()]


def geodesics(second, common):
    m = len(second)
    n = 4 * m + 1
    pairs = [(2 * i + 1, 2 * i + 2) for i in range(m)]
    raw = [0, *range(1, 2 * m + 1), *(-x for j in second for x in pairs[j])]
    pi = tuple(raw.index(-i) for i in raw)
    eq = equations(second)
    legs = []
    for leg in (0, 1):
        if common:
            schedule = [
                x
                for a, b in pairs
                for x in ((a, -a, b, -b) if not leg else (b, -b, a, -a))
            ]
        elif leg:
            schedule = raw[2 * m + 1 :] + raw[1 : 2 * m + 1][::-1]
        else:
            schedule = raw[1:]
        active = {0}
        rows = [cycles(pi)]
        for t, x in enumerate(schedule, 1):
            active.add(raw.index(x))
            p = from_cycles(
                [tuple(sorted(active))] + [(j,) for j in range(n) if j not in active]
            )
            row = cycles(mul(pi, p))
            rows.append(row)
            if common and t % 4 == 2:
                first = 2 * (t // 4) + 1
                nonempty = [
                    tuple(raw[j] for j in r if abs(raw[j]) >= first) for r in row
                ]
                assert (x,) in nonempty and (-x,) in nonempty
            if not common and t > 2 * m and t % 2:
                i = (abs(x) - 1) // 2
                reads = []
                for r in row:
                    w = free(tuple(raw[j] for j in r if j))
                    while w and w[0] == -w[-1]:
                        w = w[1:-1]
                    if w:
                        reads.append(rotate(w))
                assert rotate(eq[leg][i]) in reads
        legs.append(rows)
    assert legs[0][-1] == legs[1][-1] and len(legs[0][-1]) == 1
    return legs[0] + legs[1][-2:0:-1]


def packet_rows(second, orders):
    nums = [8 * block + i for block in second for i in PACKET]
    raw = [
        0,
        *range(1, 16 * len(second) + 1),
        *(-x for i in nums for x in (2 * i + 1, 2 * i + 2)),
    ]
    positions = {j: i for i, j in enumerate(raw)}
    pi = tuple(positions[-i] for i in raw)
    words = equations(PACKET)
    needed = [[], []]
    legs = []
    for leg, order in enumerate(orders):
        done = set()
        active = {0}
        rows = [cycles(pi)]
        for b in order:
            outside = tuple(
                x
                for j in nums
                if j // 8 in done and second.index(j // 8) > second.index(b)
                for x in (2 * j + 1, -2 * j - 2)
            )
            outside += tuple(
                x
                for j in range(8 * b)
                if j // 8 in done
                for x in (-2 * j - 1, 2 * j + 2)
            )
            first = list(range(16 * b + 1, 16 * b + 17))
            other = [-x for j in nums if j // 8 == b for x in (2 * j + 1, 2 * j + 2)]
            updates = other + first[::-1] if leg else first + other
            for t, x in enumerate(updates, 1):
                active.add(positions[x])
                p = from_cycles(
                    [tuple(sorted(active))]
                    + [(i,) for i in range(len(raw)) if i not in active]
                )
                row = cycles(mul(pi, p))
                rows.append(row)
                if t > 16 and t % 2:
                    j = (abs(x) - 1) // 2 % 8
                    local = tuple(
                        v + (16 * b if v > 0 else -16 * b) for v in words[leg][j]
                    )
                    target = (
                        local[:-1] + outside + local[-1:] if leg else outside + local
                    )
                    r = next(r for r in row if 0 in r)
                    w = free(tuple(raw[i] for i in r if i))
                    assert rotate(w) == rotate(target), (w, target)
                    needed[leg].append(r)
            done.add(b)
        legs.append(rows)
    retain = [*legs[0][0], *needed[0], *legs[0][-1], *needed[1][::-1]]
    letters = defaultdict(list)
    take = []
    n = 0
    for word in retain:
        take.append(list(range(n, n + len(word))))
        for a in word:
            letters[a].append(n)
            n += 1
    h = from_cycles(list(letters.values()))
    aa = from_cycles(take)
    p = mul(inv(aa), h, aa)
    assert connected(h, p)
    assert length(mul(inv(h), p)) == 2 * len(raw) - 2
    return legs[0] + legs[1][-2:0:-1]


def compress(rows):
    originals = len(rows[0]) * 2 - 1
    middle = originals - 1
    assert len(rows) == 2 * middle
    table = list(rows) + [rows[0]]
    extras = []
    expansion = {i: (i,) for i in range(originals)}

    def process(a, b):
        if b <= a + 1:
            return
        arrows = [
            {u: v for r in row for u, v in zip(r, r[1:] + r[:1])}
            for row in table[a : b + 1]
        ]
        assert all(d.keys() == arrows[0].keys() for d in arrows)
        common = {i: j for i, j in arrows[0].items() if all(d[i] == j for d in arrows)}
        # Common cycles are omitted, all remaining slots lie on paths.
        live = set()
        new = {}
        paths = set(arrows[0]) - set(common.values())
        for v in paths:
            path = [v]
            while v in common:
                v = common[v]
                path.append(v)
            live.update(path)
            if len(path) < 3:
                new.update({w: w for w in path})
            else:
                fixed = path[:-1]
                y = len(expansion)
                z = y + 1
                expansion[y] = sum((expansion[i] for i in fixed), ())
                expansion[z] = ()  # z is used only in the two auxiliary words.
                extras.append([(i, a + 1) for i in fixed] + [(z, a + 1)])
                extras.append([(z, b), (y, b)])
                new[fixed[0]] = y
                new[path[-1]] = path[-1]
        for t in range(a + 1, b):
            row = []
            for r in table[t]:
                if r[0] not in live:
                    assert all(v not in live for v in r)
                    continue
                seq = tuple(new[v] for v in r if v in new)
                assert seq
                row.append(seq)
            table[t] = tuple(row)
        if b - a > 4:
            c = (a + b) // 2
            process(a + 1, c)
            process(c, b - 1)

    process(0, middle)
    process(middle, 2 * middle)
    assert table[0] == rows[0] and table[middle] == rows[middle]
    for old, new in zip(rows, table):
        source = {rotate(r) for r in old}
        for r in new:
            assert rotate(sum((expansion[v] for v in r), ())) in source
    words = [
        [(v, t) for v in r] for t, row in enumerate(table[:-1]) for r in row
    ] + extras
    on = defaultdict(list)
    positive = []
    i = 0
    for r in words:
        following = []
        for v, t in r:
            on[v].append((t, i))
            following.append(i)
            i += 1
        positive.append(following)
    for r in on.values():
        assert len({t for t, _ in r}) == len(r)
    h = from_cycles([[j for _, j in sorted(r)] for r in on.values()])
    aa = from_cycles(positive)
    p = mul(inv(aa), h, aa)
    assert connected(h, aa) and connected(h, p)
    assert length(mul(inv(h), p)) == 2 * len(on) - 2
    return len(aa)


if __name__ == "__main__":
    packet()
    for m in range(1, 6):
        for sec in permutations(range(m)):
            compress(geodesics(sec, True))
    for k in range(1, 4):
        for order in permutations(range(k)):
            sec = tuple(8 * i + j for i in order for j in PACKET)
            compress(geodesics(sec, False))
    for perm in permutations(range(3)):
        for order in permutations(range(3)):
            packet_rows(perm, (order, order[::-1]))
        compress(packet_rows(perm, ((2, 1, 0), (1, 2, 0))))
    print(
        "Verified both activation orders, packet elimination and compressed length equality."
    )
