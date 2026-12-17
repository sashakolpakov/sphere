"""Rebuild live orbit words and their integral heights with one deferred mate."""

from random import Random

from verify_mate_pair_insertions import snapshot
from verify_phase_inflated_height_clocks import cyclic_word, restrict


def stage(order, matching, removed):
    other = [matching[i] for i in order]
    return snapshot([i for i in order if i not in removed], [i for i in other if i not in removed])


def solve_split(data, values, fresh):
    successor, cycles, _ = data
    solution = None
    for cycle in cycles:
        coefficient = old_sum = 0
        for i in cycle:
            for j, sign in ((i, 1), (successor[i], -1)):
                if j == fresh:
                    coefficient += sign
                else:
                    old_sum += sign * values[j]
        if coefficient:
            assert abs(coefficient) == 1
            candidate = -old_sum // coefficient
            assert solution is None or solution == candidate
            solution = candidate
        else:
            assert not old_sum
    assert solution is not None
    return solution


def insert_pair(order, mate, i, j):
    r, s = len(order), len(order) + 1
    child = []
    for k in order:
        child.append(k)
        if k == i:
            child.append(r)
        if k == j:
            child.append(s)
    return child, {**mate, r: s, s: r}


def run(seed):
    rng = Random(seed)
    order, mate = [2, 3, 0, 1], {0: 1, 1: 0, 2: 3, 3: 2}
    powers = {0: 1, 1: -1, 2: 1, 3: -1}
    for k in range(1, 45):
        # Site 0 is the live buffer. Site 1 is the deferred end.
        live = stage(order, mate, {1})
        core = stage(order, mate, {0, 1})
        assert len(live[1]) == 1 and len(core[1]) == 2
        root = order.index(0)
        while order[root - 1] in (0, 1):
            root -= 1
        p = order[root - 1]
        root = order.index(1)
        while order[root - 1] in (0, 1):
            root -= 1
        l = order[root - 1]
        half = core[1][core[2][p]]
        assert l in half
        successors = {i: c[(j + 1) % len(c)] for c in core[1] for j, i in enumerate(c)}
        live_cycle = live[1][0]
        live_pos = {i: live_cycle.index(i) for i in live_cycle}

        def crosses(i, j):
            a, b = live_pos[i], live_pos[mate[successors[j]]]
            c, d = live_pos[j], live_pos[mate[successors[i]]]
            size = len(live_cycle)
            return ((c - a) % size < (b - a) % size) != ((d - a) % size < (b - a) % size)

        good = [(i, j) for i in half for j in half if i not in (j, p, l) and j not in (p, l) and crosses(i, j)]
        if k >= 8:
            lower = (k - 4) // 4
            assert len(good) >= lower * (lower - 1)
        if k < 8:
            for i in half:
                for j in half:
                    if i in (j, p, l) or j in (p, l):
                        continue
                    child, cm = insert_pair(order, mate, i, j)
                    assert (len(stage(child, cm, {1})[1]) == 1) == crosses(i, j)
        if good:
            i, j = rng.choice(good)
        else:
            i = j = next(v for v in order if v not in (0, 1, p, l))
        r, s = len(order), len(order) + 1
        order, mate = insert_pair(order, mate, i, j)
        powers[r] = solve_split(stage(order, mate, {1, s}), powers, r)
        assert powers[r] % 2
        powers[s] = -powers[r]
        final_data = stage(order, mate, set())
        assert len(final_data[1]) == 2
        closing_exponent = solve_split(final_data, powers, 1) - powers[1]
        h = len(order) // 2
        assert closing_exponent % 4 == 2 * (h % 2)


def anchored_snapshot(order, mate, active):
    names = [(i, u) for i in order for u in range(4)]
    c = dict(zip(names, names[1:] + names[:1]))
    q = {site: c[mate[site[0]], site[1]] for site in names}
    selected = {(0, 0)} | {(i, 1) for i in active}
    c_s, q_s = restrict(c, selected), restrict(q, selected)

    def index_cycle(p):
        answer = []
        z = (0, 0)
        while not answer or z != (0, 0):
            answer.append(-1 if z[1] == 0 else z[0])
            z = p[z]
        return answer

    return snapshot(index_cycle(c_s), index_cycle(q_s))


def check_anchored(seed):
    rng = Random(seed)
    order = [0, 1]
    mate = {0: 1, 1: 0}
    value = {0: 1, 1: -1, -1: 0}
    for k in range(1, 28):
        core = snapshot(order, [mate[i] for i in order])
        p_old, cycles, orbit = core
        p = order[order.index(0) - 1]
        half = cycles[orbit[p]]
        ours = anchored_snapshot(order, mate, order)
        assert len(ours[1]) == 1 and len(cycles) == 2
        options = [i for i in half if i != p]
        local = False
        if len(options) >= 2:
            i, j = rng.sample(options, 2)
            if rng.randrange(2):
                h_i = half[(half.index(i) + 1) % k]
                if h_i != p:
                    j, local = h_i, True
        else:
            i = j = next(z for z in order if z != p)
        r, s = len(order), len(order) + 1
        child, cm = insert_pair(order, mate, i, j)
        value[r], value[s] = k + 1, -(k + 1)
        first = anchored_snapshot(child, cm, set(child) - {s})
        assert len(first[1]) == 2
        assert len(anchored_snapshot(child, cm, child)[1]) == 1
        if local:
            pp, cc, oo = first
            owner = cc[oo[-1]]
            raw = [z for v in owner for z in (value[v], -value[pp[v]]) if z]
            assert cyclic_word(raw) == cyclic_word([-value[r], -value[j], value[p_old[i]]])
        order, mate = child, cm


if __name__ == "__main__":
    for seed in range(32):
        run(seed)
        check_anchored(seed)
    print("Checked 1,408 deferred-mate pivots and 864 actual four-phase anchored pivots.")
