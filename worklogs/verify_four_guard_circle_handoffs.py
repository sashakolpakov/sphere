"""Verify the parked path and the survivor intervals in the full six-word clock."""

from itertools import permutations
from random import Random

from verify_alternating_guard_returns import cyclic_eq, cycles, guard, rotation, variable


def check_circle(registration):
    m = len(registration)
    sites = range(m)
    assert all(registration[i] == i for i in range(0, m, 2))
    rule = {i: registration.index((registration[i] - 1) % m) for i in sites}
    positive = {}
    for i in sites:
        j = (i + 1) % m
        positive[3, j] = (2, j)
        positive[2, j] = (1, i)
        positive[1, i] = (0, registration[i])
        positive[0, registration[i]] = (3, (rule[i] + 1) % m)

    positive_order, = cycles(positive)
    a_order = []
    for phase, i in positive_order:
        if phase == 0:
            a_order.extend((s, i) for s in (0, 'b', 'a', 'd', 'c'))
        else:
            if phase in (1, 3):
                a_order.append((f'h{phase}', i))
            a_order.append((phase, i))
            if phase == 3:
                a_order.append(('h2', i))
    a_order.insert(a_order.index(('c', 0)) + 1, ('q', 0))
    c_order = ('b', 'c', 'd', 0, 'a', 1, 'h1', 2, 'h2', 3, 'h3')
    clock = rotation([[('a', s) for s in a_order]] +
                     [[('c', (s, i)) for s in c_order] for i in sites])
    for i in sites:
        u, v = ('y', (1, i)), ('y', (3, (i + 1) % m))
        clock[u], clock[v] = v, u

    ordinary = [s for s in a_order if s not in positive and s != ('q', 0)]
    states = {s: 'B' for s in positive}
    active = set()

    def raw(start):
        moves = {}
        for s, phase in states.items():
            moves.update(variable(s, phase))
        for s in ordinary:
            moves.update(guard(s, s in active))
        moves['a', ('q', 0)] = ('a', ('q', 0))
        row = [start]
        while (nxt := clock.get(moves[row[-1]], moves[row[-1]])) != start:
            row.append(nxt)
        return row

    def projection(row):
        result = []
        for n, (role, (s, i)) in enumerate(row):
            if role == 'y' or (role == 'a' and s not in ('c', 'q')) or (role, s) == ('c', 'c'):
                continue
            if role in ('x', 'd'):
                other = 'x' if role == 'd' else 'd'
                if any(row[k % len(row)] == (other, (s, i)) for k in (n + 1, n - 1)):
                    continue
            result.append((role, s, i))
        return result

    numerical = raw(('a', (1, 0)))
    order = [0]
    while rule[order[-1]] != 0:
        order.append(rule[order[-1]])
    assert [i for role, (s, i) in numerical if (role, s) == ('d', 1)] == order
    other = raw(('c', (0, 0)))
    assert [i for role, (s, i) in other if (role, s) == ('c', 1)] == list(sites)

    def voltage(item):
        role, (s, i) = item
        central = (3 * m + 1,)
        height = {
            0: (m + i + 1,), 1: (i + 1,), 2: (2*m + i + 1,),
            3: (((i-1) % m + 1,) +
                ((-central[0],) if i == 1 else central if i == 0 else ())),
        }
        if role in ('x', 'd'):
            value = height[s]
            return value if role == 'x' else tuple(-v for v in reversed(value))
        if role == 'a':
            return central if s == 'q' else (-central[0],) if s == 'c' and i == 0 else ()
        if role == 'c':
            if s in (1, 2, 3):
                return tuple(-v for v in reversed(height[s]))
            if isinstance(s, str) and s.startswith('h'):
                return height[int(s[1:])]
            if i == 0:
                return {'a': central, 'b': (-central[0],), 'd': central,
                        0: (-central[0],)}.get(s, ())
        return ()

    def states_along(row):
        word = []
        output = []
        for item in row:
            for value in voltage(item):
                if word and word[-1] == -value:
                    word.pop()
                else:
                    word.append(value)
            output.append(tuple(word))
        assert not word
        return output

    numeric_c = raw(('c', ('b', 1)))
    c_tips = {s[1]: value for s, value in zip(numeric_c, states_along(numeric_c))
              if s[0] == 'c' and s[1][0] == 1}
    a_tips = {s[1]: value for s, value in zip(numerical, states_along(numerical))
              if s[0] == 'd' and s[1][0] == 1}
    assert all(a_tips[1, i] == (-i-1,) for i in sites)
    assert {i for i in sites if a_tips[1, i] == c_tips[1, i]} == set(sites) - {0}

    def verify_full_layer():
        seen = set()
        for s in a_order:
            for role in ('acxdy' if s in positive else 'a' if s == ('q', 0) else 'ac'):
                key = (role, s)
                if key not in seen:
                    row = raw(key)
                    seen.update(row)
                    states_along(row)

    verify_full_layer()
    for s in states:
        states[s] = 'H3' if s[0] == 0 else 'H2'
    verify_full_layer()
    # Each batch is one set of disjoint station updates. Intermediate stages
    # within a batch contribute no retained words.
    for s in states:
        states[s] = 'H3' if s[0] == 0 else 'T'
    active.update(('b', i) for i in sites)
    for i in sites:
        assert cyclic_eq(projection(raw(('c', ('d', i)))), [('c', 'd', i), ('c', 0, i)])
    active.update((s, i) for s in ('a', 'd') for i in sites)
    for s in states:
        states[s] = 'T'
    for i in sites:
        assert cyclic_eq(projection(raw(('c', (0, i)))), [('c', 0, i), ('c', 'a', i)])
        y = [j for role, j in raw(('a', (1, i))) if role == 'y']
        assert y == [(3, (i + 1) % m), (2, (i + 1) % m)]
    active.update(('c', i) for i in sites)
    for i in sites:
        assert cyclic_eq(projection(raw(('a', ('c', i)))), [('a', 'c', i), ('c', 'd', i)])
    for s in states:
        states[s] = 'L1'

    def check_light(i, start, expected):
        physical = raw(start)
        states_along(physical)
        row = projection(physical)
        for k, v in enumerate(row):
            if v == ('a', 'q', 0):
                assert row[k-1] == ('a', 'c', 0)
            if v == ('a', 'c', 0) and (i > 0 or start == ('c', ('b', 0))):
                assert row[(k+1) % len(row)] == ('a', 'q', 0)
        row = [x for x in row if x != ('a', 'q', 0)]
        previous = []
        current = []
        for role, s, j in row:
            if j == i:
                current.append((role, s))
            else:
                assert (role, s) == ('a', 'c') and j < i
                previous.append(j)
        assert cyclic_eq(current, expected)
        assert len(set(previous)) == len(previous)
        assert all(v == (u - 1) % i for u, v in zip(previous, previous[1:]))
        if previous:
            # One contiguous block, including across the written cyclic origin.
            labels = [rec[2] < i for rec in row]
            assert sum(a != b for a, b in zip(labels, labels[1:] + labels[:1])) == 2

    for i in sites:
        states[0, i] = 'L2'
        active.remove(('c', i))
        states[0, i] = 'L3'
        active.remove(('b', i))
        for p in (1, 2, 3):
            states[p, i] = 'L2'
            check_light(i, ('c', (p, i)), [('c', p), ('x', p)])
            if p == 3:
                assert raw(('c', (p, i))) == [('c', (3, i)), ('x', (3, i)), ('a', ('h2', i))]
            if p > 1:
                active.remove((f'h{p-1}', i))
            active.add((f'h{p}', i))
            check_light(i, ('c', (f'h{p}', i)), [('c', f'h{p}'), ('d', p)])
            states[p, i] = 'L3'
        check_light(i, ('c', ('b', i)), [('c', 'b'), ('c', 'd'), ('a', 'c')])
        for s in ('h3', 'a', 'd'):
            active.remove((s, i))
        assert raw(('c', ('b', i))) == [('c', (s, i)) for s in c_order]


if __name__ == '__main__':
    rng = Random(7123)
    total = 0
    for m in (2, 4, 6, 8, 10, 16, 24):
        odds = list(range(1, m, 2))
        orders = permutations(odds) if m <= 8 else (rng.sample(odds, len(odds)) for _ in range(10))
        for order in orders:
            perm = list(range(m))
            perm[1::2] = order
            check_circle(perm)
            total += 1
    print(f'{total} complete even-fixed handoffs checked')
