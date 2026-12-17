"""Check the actual late hexagon daughters, their words and the positive table."""

from random import Random

from verify_alternating_guard_returns import check_rotation, cycles, guard, rotation, variable
from verify_hexagon_height_partition import check as original_table


def rooted_cycle(word):
    if not word:
        return ()
    return min(tuple(word[i:] + word[:i]) for i in range(len(word)))


def reduce_word(word):
    stack = []
    for letter in word:
        if stack and stack[-1] == -letter:
            stack.pop()
        else:
            stack.append(letter)
    return stack


def make_chart(triples):
    h = sum(map(len, triples))
    m = 2 * h
    n = 4 * m
    mate = {}
    for triple in triples:
        for j, i in zip(triple, triple[1:] + triple[:1]):
            mate[j + h] = i
            mate[i] = j + h

    def station(i, phase):
        return 4 * i + phase or n

    def arc(i, phase):
        j = station(i, phase)
        return [('c', -j if j < n else 0), ('c', j % n + 1)]

    source = {}
    for i in range(m):
        other = (i + h) % m
        previous = (i - 1 + h) % m
        for phase, destination in enumerate(((previous, 3), (other, 0), (mate[i], 1), (mate[i], 2))):
            source[station(i, phase)] = station(*destination)
    order = [n]
    while source[order[-1]] != n:
        order.append(source[order[-1]])
    assert len(order) == n
    a_order = [0] + [w for j in order for w in ((-j, j) if j != n else (j,))]
    c_order = [0] + [w for j in range(1, n + 1) for w in ((j, -j) if j != n else (j,))]
    clock = rotation([[('a', j) for j in a_order], [('c', j) for j in c_order]])
    for i in range(m):
        first, last = ('y', station(i, 1)), ('y', station(i, 3))
        clock[first], clock[last] = last, first

    def physical_rows(frontier, active):
        local = {}
        for j in c_order:
            if j <= 0:
                local.update(guard(j, False))
                continue
            i, phase = divmod(j % n, 4)
            open_gate = (phase == 0 and (i == 0 or i > frontier)) or (phase in (2, 3) and i in active)
            local.update(variable(j, 'H3' if open_gate else 'T'))
        native = {p: clock.get(t, t) for p, t in local.items()}
        return {rooted_cycle([p for p in row if p[0] == 'c']) for row in cycles(native)}

    def trace(first, frontier, active):
        index = first
        visits, word, letters = [], [], []
        while index not in visits:
            visits.append(index)
            if index in active:
                remote = mate[index]
                word.extend(arc(index, 0) + arc(index, 1) + arc(remote, 3))
                pair = min(index, remote) + 1
                letters.append(pair if index < remote else -pair)
            else:
                remote = index
                for phase in range(4):
                    word.extend(arc(index, phase))
            if remote == frontier:
                index = 0
            elif remote < frontier:
                index = remote + 1
            else:
                index = remote
        assert index == first
        return word, reduce_word(letters)

    active = set(range(m))
    daughters = []
    for k in range(h, m):
        i = mate[k]
        words = []
        native = physical_rows(k, active)
        for start, expected in ((i, i + 1), (k, -i - 1)):
            word, reduced = trace(start, k, active)
            assert reduced == [expected]
            assert rooted_cycle(word) in native
            words.append(word)
        daughters.append(('prefix', min(words, key=len)))
        active.difference_update((i, k))
    given = original_table(triples)
    insertion = next(k for k, (tag, _) in enumerate(given) if tag == 'special')
    return given[:insertion] + daughters + given[insertion:]


def check(triples):
    table = make_chart(triples)
    check_rotation([word for _, word in table])
    # Independent separation quotient: the lower U_i are distinct basis vectors.
    h = sum(map(len, triples))
    n = 8 * h
    values = {}
    for triple in triples:
        for j, i in zip(triple, triple[1:] + triple[:1]):
            u, s = 1 << i, 1 << j
            # W_(I j) = W_i in characteristic two, U_(I j) = U_j.
            for index, value_u, value_s in ((i, u, s), (j + h, s, u)):
                for phase, value in enumerate((0, value_u, value_s, value_u)):
                    values[4 * index + phase or n] = value
    for _, word in table:
        total = 0
        for role, j in word:
            if j and role in ('c', 'x', 'd'):
                total ^= values[abs(j)]
        assert total == 0
    size = sum(len(word) for tag, word in table if tag == 'prefix')
    return size


if __name__ == '__main__':
    random = Random(713)
    for count in (1, 2, 3, 5):
        sites = list(range(3 * count))
        random.shuffle(sites)
        triples = [sites[i:i + 3] for i in range(0, len(sites), 3)]
        print(count, 'triples, additional literal columns', check(triples))
