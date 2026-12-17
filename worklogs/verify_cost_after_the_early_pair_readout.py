"""Check shortened occurrence rotations, matching marks, and work-row lengths."""

from random import Random

from verify_alternating_guard_returns import check_rotation, cycles, guard, rotation, variable
from verify_phase_inflated_height_clocks import matchings


def test(mate, seed):
    rng = Random(seed)
    m = len(mate)
    n = 4 * m
    names = list(range(1, n + 1))
    zero, marked, even, work = [set(names[u::4]) for u in range(4)]
    c = rotation([names])
    e = {j: 1 + 4 * mate[(j - 1) // 4] + (j - 1) % 4 for j in names}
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

    def snapshot(active, kind, keep_all=True):
        for j in names:
            if j in active:
                assert stages[j] != 'T'
                stages[j] = 'H3'
            elif stages[j] == 'H3':
                stages[j] = 'T'
        for o in cycles(physical(stages)):
            size = sum(role == 'a' and j in active for role, j in o)
            if size and (keep_all or rng.randrange(3) > 0):
                records.append((kind, o, active, size))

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
            ys = frozenset((j - 1) // 4 for role, j in row if role == 'y' and j in marked)
            if ys:
                decoded.add(ys)
        if kind == 'start' and any(role == 'y' for role, j in row):
            ys = [(j - 1) // 4 for role, j in row if role == 'y' and j in marked]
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
    print(f"Verified the native rotations and work-word lengths on {cases} schedules.")
