"""Check the moved ends, directed paths and integral crossing identity."""

from collections import Counter
from random import Random

from verify_modular_edge_phases import count_components, rank
from verify_residue_complements import clock, cycles, from_cycles, inv, mul
from verify_reversing_the_poles import back, times
from verify_three_active_roles import ids
from verify_two_rotations_positive_square import rotation


def crossing(row):
    ans = [[0] * (len(row) // 2) for _ in range(len(row) // 2)]
    for j, h in enumerate(row):
        for u in row[:j]:
            if u // 2 != h // 2:
                ans[u // 2][h // 2] += 1 if u % 2 == h % 2 else -1
    return ans


def double(p, q, l, r):
    a, b = rotation(p, l), rotation(q, r)

    def step(h, level):
        v = h ^ 1
        value = (a, b)[v % 2][2 * (v // 2) + level]
        return 2 * (value // 2) + v % 2, value % 2

    return step, len(cycles(mul(a, b)))


def test(p, q, l, r, stats):
    k = len(p)
    t = mul(p, q)
    ti = inv(t)
    ends = range(2 * k)
    mate = tuple(h ^ 1 for h in ends)
    rho = tuple(h for i in range(k) for h in (2 * p[i], 2 * q[i] + 1))
    s = mul(rho, mate)
    marks = tuple(a for i in range(k) for a in (r[i], l[i]))
    assert s == from_cycles(
        [tuple(h for i in row for h in (2 * i, 2 * q[i] + 1)) for row in cycles(t)]
    )
    dest = [mate[s[h]] if marks[h] else h for h in ends]
    assert all((v - h) % 2 == 0 for h, v in enumerate(dest))
    slots = [[] for _ in ends]
    for i, h in enumerate(dest):
        slots[h].append(i)
    for slot in slots:
        slot.sort(key=lambda i: -marks[i])
        if len(slot) > 1:
            assert [marks[i] for i in slot] == [1, 0]
            stats["collisions"] += 1
    lists = [[u for h in row for u in slots[h]] for row in cycles(s)]
    empty = lists.count([])
    stats["empty"] += empty
    new = from_cycles(lists)
    step, count = double(p, q, l, r)
    assert len(cycles(mul(new, mate))) + empty == count
    for h in ends:
        assert step(h, 0) == ((mate[slots[h][0]], 1) if slots[h] else (s[h], 0))
        slot = slots[dest[h]]
        assert step(h, 1) == (
            (mate[slot[1]], 1) if len(slot) == 2 and slot[0] == h else (s[dest[h]], 0)
        )
    # Invert the terminal paths without giving their middle names.
    qi = inv(q)
    paths = [(qi[dest[2 * i + 1] // 2], dest[2 * i] // 2, l[i], r[i]) for i in range(k)]
    got = {}
    rows = []
    for b, x, lb, rb in reversed(paths):
        target = q[b]
        i = q[ti[target]] if lb else target
        assert i not in got
        got[i] = lb, rb
        path = [target]
        if lb:
            path.append(i)
        if rb:
            path.append(q[path[-1]])
        assert path[-1] == x
        assert tuple(reversed(path)) == (q[i],) * rb + (i,) + (p[i],) * lb
    assert len(got) == k
    # Integrate free group letters on the old lists and test the group identity.
    comp = ids(s)

    def value(h):
        return (comp[h] + 1,)

    a = [times(back(value(2 * i)), value(2 * i + 1)) for i in range(k)]
    for i in range(k):
        assert got[i] == (l[i], r[i])
        assert times(a[q[i]] * r[i], a[i], a[p[i]] * l[i]) == times(
            back(value(dest[2 * i])), value(dest[2 * i + 1])
        )
        row = (i,) + (p[i],) * l[i] + (q[i],) * r[i]
        if len(set(row)) != len(row):
            stats["repeated"] += 1
        rows.append(row)
    old_components = count_components(s, mate)
    components = count_components(new, mate) + empty
    defect = k - rank([tuple(z + 1 for z in row) for row in rows])
    assert old_components == count_components(p, q)
    assert 0 <= components - old_components <= defect
    if len(lists) == 1:
        old_matrix = crossing(cycles(s)[0])
        new_matrix = crossing(lists[0])
        for i, u in enumerate(rows):
            for j, v in enumerate(rows):
                assert new_matrix[i][j] == sum(
                    old_matrix[a][b] for a in u for b in v
                ) + u.count(j) - v.count(i)
        assert (not any(map(any, new_matrix))) == (count == k + 1)
        stats["signed"] += 1
    stats["cases"] += 1


def main():
    rng = Random(227541)
    stats = Counter()
    for n in range(1, 22):
        for i in range(50):
            q = tuple(rng.sample(range(n), n))
            p = mul(clock(n), inv(q)) if i % 2 else tuple(rng.sample(range(n), n))
            if i < 4:
                p = inv(q)
            if i in (4, 5):
                p = q = tuple(range(n))
            l, r = (tuple(rng.randrange(2) for _ in range(n)) for _ in range(2))
            if i in (0, 5, 6, 7):
                l = r = (1,) * n
            if i in (1, 4, 8, 9):
                l = r = (0,) * n
            test(p, q, l, r, stats)
    assert stats["empty"] and stats["collisions"] and stats["repeated"]
    print(dict(stats))


if __name__ == "__main__":
    main()
