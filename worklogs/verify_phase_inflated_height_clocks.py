"""Compare component first returns with the physical rows of the guarded clock."""

from collections import Counter
from itertools import combinations
from random import Random

from verify_alternating_guard_returns import cycles, guard, rotation, variable


def restrict(perm, support):
    out = {}
    for i in support:
        j = perm[i]
        while j not in support:
            j = perm[j]
        out[i] = j
    return out


def cyclic_word(word):
    reduced = []
    for x in word:
        if reduced and reduced[-1] == -x:
            reduced.pop()
        else:
            reduced.append(x)
    while len(reduced) > 1 and reduced[0] == -reduced[-1]:
        reduced = reduced[1:-1]
    return min((tuple(reduced[i:] + reduced[:i]) for i in range(len(reduced))), default=())


def test(mate, k):
    m = len(mate)
    n = m * k
    assert k % 2 == 0 and all(mate[mate[i]] == i for i in range(m))
    names = list(range(1, n + 1))

    def name(i, u):
        return 1 + k * i + u

    c = rotation([names])
    e = {name(i, u): name(mate[i], u) for i in range(m) for u in range(k)}
    a = {c[i]: e[i] for i in names}
    assert len(list(cycles(a))) == 1
    a_order = [0]
    for j in next(cycles(a)):
        if j < n:
            a_order.append(-j)
        a_order.append(j)
    c_order = [0]
    for j in names:
        c_order.append(j)
        if j < n:
            c_order.append(-j)
    numerical = rotation([[('a', j) for j in a_order], [('c', j) for j in c_order]])

    def raw(phases, special=False):
        moves = {}
        for j in c_order:
            moves.update(variable(j, phases[j]) if j > 0 else guard(j, j == 0 and special))
        return {x: numerical.get(y, y) for x, y in moves.items()}

    fixed_phase = {name(i, 1) for i in range(m)}
    clock_b = raw(dict.fromkeys(names, 'B'))
    clock_t = raw(dict.fromkeys(names, 'T'), special=True)
    marks = {('y', j) for j in fixed_phase}
    for clock, expected in ((clock_b, c), (clock_t, a)):
        visible = restrict(clock, marks)
        assert visible == {('y', i): ('y', j) for i, j in restrict(expected, fixed_phase).items()}
    assert restrict(a, fixed_phase) == {
        name(i, 1): name(mate[(mate[i] - 1) % m], 1) for i in range(m)
    }

    def native_substitution(role, j):
        if role == 'x':
            return j
        if role == 'd':
            return -j
        if role == 'c':
            return -j if j else n
        return 0

    def check_mask(selected):
        a_s, c_s = restrict(a, selected), restrict(c, selected)
        face = {i: a_s[c_s[i]] for i in selected}
        expect = Counter(cyclic_word([z for i in row for z in (i, -c_s[i])])
                         for row in cycles(face))
        phases = {i: 'H3' if i in selected else ('T' if i % 3 else 'H2') for i in names}
        physical = raw(phases)
        actual = Counter(cyclic_word([z for role, j in row if (z := native_substitution(role, j))])
                         for row in cycles(physical))
        actual.pop((), 0)
        expect.pop((), 0)
        assert actual == expect
        return face

    for s in range(1, k + 1):
        for phases in combinations(range(k), s):
            selected = {name(i, u) for i in range(m) for u in phases}
            face = check_mask(selected)
            for where, u in enumerate(phases):
                v = phases[(where + 1) % s]
                for i in range(m):
                    if v > u:
                        dest = mate[i] if (v - u) % 2 else i
                    else:
                        dest = (i + 1) % m
                        if v % 2:
                            dest = mate[dest]
                        dest = (dest - 1) % m
                        if u % 2:
                            dest = mate[dest]
                    assert face[name(i, u)] == name(dest, u)
    owner_support = {name(i, u) for i in range(m) for u in (0, 1)}
    owner_state = raw({j: 'H3' if j in owner_support else
                          ('T' if (j - 1) % k % 2 == 0 else 'H2') for j in names})
    decoded = set()
    for row in cycles(owner_state):
        owners = {((j - 1) // k) for role, j in row if role == 'y' and j in fixed_phase}
        if owners:
            assert len(owners) == 2
            decoded.add(frozenset(owners))
    assert decoded == {frozenset((i, mate[i])) for i in range(m)}
    rng = Random(tuple(mate).__repr__() + str(k))
    for _ in range(20):
        selected = {j for j in names if rng.randrange(2)}
        if selected:
            check_mask(selected)
    # Hold just the final ordinary gate, then open the special one.
    phases = dict.fromkeys(names, 'T')
    phases[n] = 'H3'
    row = next(row for row in cycles(raw(phases, special=True)) if ('c', 0) in row)
    assert cyclic_word([z for role, j in row if (z := native_substitution(role, j))]) == (n,)


def matchings(sites):
    if not sites:
        yield {}
        return
    i, *rest = sites
    for j in rest:
        for p in matchings([h for h in rest if h != j]):
            yield {i: j, j: i, **p}


if __name__ == '__main__':
    cases = 0
    for m in (2, 4, 6):
        for mate in matchings(list(range(m))):
            for k in (2, 4, 6):
                test(mate, k)
                cases += 1
    print(f'{cases} inflated tables passed native words, orbit formulas, both clocks and final pin')
