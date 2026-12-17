"""Check shortened occurrence rotations, matching marks, and work-row lengths."""

from itertools import permutations
from random import Random

from verify_alternating_guard_returns import check_rotation, cycles, guard, rotation, variable
from verify_phase_inflated_height_clocks import matchings


def test(mate, seed, paired_insertions=False):
    rng = Random(seed)
    m = len(mate)
    width = 2 if paired_insertions else 4
    n = width * m

    # Rotate the two-phase chart so the persistent E_0 receives the final root pin.
    def name(i, phase):
        return ((width * i + phase - int(paired_insertions)) % n) + 1

    def address(j):
        return ((j - 1 + int(paired_insertions)) % n) // width

    names = list(range(1, n + 1))
    zero = {name(i, 0) for i in mate}
    marked = {name(i, 1) for i in mate}
    c = rotation([names])
    e = {name(i, u): name(mate[i], u) for i in mate for u in range(width)}
    a = {c[j]: e[j] for j in names}
    a_bank = [0]
    for j in next(cycles(a)):
        if j < n:
            a_bank.append(-j)
        a_bank.append(j)
    c_bank = [0]
    for j in names:
        c_bank.append(j)
        if j < n:
            c_bank.append(-j)
    numerical = rotation([[('a', j) for j in a_bank], [('c', j) for j in c_bank]])

    def physical(stages, guards=()):
        moves = {}
        for j in c_bank:
            moves.update(variable(j, stages[j]) if j > 0 else guard(j, j in guards))
        return {x: numerical.get(v, v) for x, v in moves.items()}

    def at(table, name):
        return next(o for o in cycles(table) if name in o)

    records = []
    stages = dict.fromkeys(names, 'B')
    for o in cycles(physical(stages)):
        records.append(('start', o, set(), 0))
    for j in a_bank[1:]:
        records.append(('pin', [('a', j)], set(), 0))
    for j in names:
        records.append(('bigon', [('x', j), ('d', j)], set(), 0))
    stages = dict.fromkeys(names, 'H2')

    def snapshot(active, kind, keep_all=True, shortest=False):
        for j in names:
            if j in active:
                assert stages[j] != 'T'
                stages[j] = 'H3'
            elif stages[j] == 'H3':
                stages[j] = 'T'
        candidates = []
        for o in cycles(physical(stages)):
            size = sum(role == 'a' and j in active for role, j in o)
            if size and (keep_all or rng.randrange(3) > 0):
                candidates.append((kind, o, active, size))
        if shortest:
            assert len(candidates) == 2
            candidates = [min(candidates, key=lambda item: item[3])]
        records.extend(candidates)

    if paired_insertions:
        order = list(range(m // 2))
        rng.shuffle(order)
        assert all(mate[i] >= m // 2 for i in order)
        snapshot(zero, 'prefix')
        snapshot(zero | marked, 'owner')
        grown = {n}
        witnesses = []
        for i in order:
            grown.add(name(i, 1))
            witnesses.append(grown.copy())
            grown.add(name(i + 1, 0))
        for chosen in reversed(witnesses):
            snapshot(chosen, 'work', shortest=True)
    else:
        even = {name(i, 2) for i in mate}
        work = {name(i, 3) for i in mate}
        snapshot(zero | even, 'prefix')
        snapshot(zero | marked, 'owner')
        pending = sorted(work - {n})
        rng.shuffle(pending)
        open_sites = zero | marked
        for j in pending:
            open_sites = {i for i in open_sites if rng.randrange(3)}
            open_sites.add(j)
            snapshot(open_sites, 'work', keep_all=False)
    snapshot({n}, 'work')
    stages = dict.fromkeys(names, 'T')
    stages[n] = 'H3'
    records.append(('final', at(physical(stages, {0}), ('c', 0)), {n}, 0))
    stages[n] = 'T'
    for o in cycles(physical(stages, {0})):
        records.append(('end', o, set(), 0))
    for j in names:
        stages[j] = 'L1'
        records.append(('pin', [('y', j)], set(), 0))
    live_guards = {0}
    for left, right in zip(c_bank, c_bank[1:]):
        if right > 0:
            stages[right] = 'L2'
        else:
            live_guards.add(right)
        records.append(('light', at(physical(stages, live_guards), ('c', right)), set(), 0))
        if left > 0:
            stages[left] = 'L3'
        else:
            live_guards.remove(left)
    check_rotation(row for _, row, _, _ in records)

    # Remove the copies reachable from the singleton and x,d templates.
    first = []
    for kind, row, active, size in records:
        if kind in ('pin', 'bigon'):
            first.append((kind, row, active, size))
            continue
        keep = []
        for k, (role, j) in enumerate(row):
            if role == 'a' and j != 0:
                continue
            if role == 'y' and not (j in marked and kind in ('start', 'prefix', 'owner')):
                continue
            if role in ('x', 'd'):
                neighbour = ('x' if role == 'd' else 'd', j)
                if neighbour in (row[k - 1], row[(k + 1) % len(row)]):
                    continue
                assert kind == 'light'
            keep.append((role, j))
        first.append((kind, keep, active, size))
    assert any(kind == 'start' and row == [('a', 0)] for kind, row, _, _ in first)
    for index, (kind, row, active, size) in enumerate(first):
        if row != [('a', 0)] or kind != 'start':
            first[index] = kind, [x for x in row if x != ('a', 0)], active, size
    check_rotation(row for _, row, _, _ in first)

    def adjacent(row, j):
        return any(row[k] == ('c', j) and row[(k + 1) % len(row)] == ('c', -j)
                   for k in range(len(row)))

    # The two endpoint slots of the contracted chain are their sole light slots.
    output = []
    decoded = set()
    for kind, row, active, size in first:
        if kind == 'bigon' and row[0][1] < n:
            continue
        if kind == 'light':
            j = next(j for role, j in row if role == 'c')
            partner = ('x', j) if j > 0 else ('d', -j)
            assert len(row) == 2 and partner in row
            if j < 0:
                continue
            if j < n:
                output.append([('c', j), ('c', -j)])
                continue
        remove = set()
        if kind in ('start', 'prefix', 'owner', 'work', 'end', 'final'):
            for j in range(1, n):
                if j in active or (j in marked and kind in ('start', 'prefix', 'owner')):
                    continue
                if ('c', j) in row or ('c', -j) in row:
                    assert adjacent(row, j)
                    remove.update((('c', j), ('c', -j)))
        row = [x for x in row if x not in remove]
        output.append(row)
        if kind == 'work':
            assert len(row) <= 2 * size + 2
        if kind == 'owner':
            ys = frozenset(address(j) for role, j in row if role == 'y' and j in marked)
            if ys:
                decoded.add(ys)
        if kind == 'start' and any(role == 'y' for role, j in row):
            ys = [address(j) for role, j in row if role == 'y' and j in marked]
            assert ys == list(range(ys[0], m)) + list(range(ys[0]))
    assert decoded == {frozenset((i, mate[i])) for i in mate}
    check_rotation(output)


if __name__ == '__main__':
    cases = 0
    for m in (2, 4, 6):
        for mate in matchings(list(range(m))):
            for seed in range(3):
                test(mate, seed)
                cases += 1
    triangular = 0
    for h in range(1, 5):
        for perm in permutations(range(h)):
            mate = {i: h + j for i, j in enumerate(perm)}
            mate.update({j: i for i, j in list(mate.items())})
            for seed in range(2):
                test(mate, seed, paired_insertions=True)
                triangular += 1
    print(f"Verified actual rotations, matching marks, and lengths on {cases} general "
          f"and {triangular} triangular schedules.")
