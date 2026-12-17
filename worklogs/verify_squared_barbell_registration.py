"""Recover barbell sheets from their square, two slot masks and edited page."""

from collections import defaultdict, deque
from itertools import permutations

from verify_four_comparisons_for_paired_doublets import compose, inverse
from verify_fixed_bead_reduction import full_rank


def make_chart(f, t, active):
    slot = [('gap', f[j]) if j in active else ('old', j) for j in range(len(t))]
    return {slot[f[i]]: slot[t[i]] for i in range(len(t))}


def decode(square, t, active, gaps, chart):
    reverse = {v: u for u, v in chart.items()}
    seeds = []
    t_part = {}
    for i, ti in enumerate(t):
        if square[i] in gaps and ti in active:
            tag, target = chart['gap', square[i]]
            assert tag == 'gap'
            seeds.append((ti, target))
        if square[i] not in gaps and ti not in active:
            tag, source = reverse['old', ti]
            assert tag == 'old'
            seeds.append((i, source))
        if square[i] not in gaps and ti in active:
            t_part[i] = ti
    r_part = {i: j for (source, i), (dest, j) in chart.items()
              if source == 'old' and dest == 'gap'}
    qtq_part = {square[i]: square[j] for i, j in t_part.items()}
    rules = [(dict(enumerate(square)), dict(enumerate(square))), (t_part, r_part),
             (r_part, qtq_part)]
    rules += [({v: u for u, v in a.items()}, {v: u for u, v in b.items()}) for a, b in rules]
    known = {}
    todo = deque(seeds + [(j, square[i]) for i, j in seeds])
    while todo:
        i, j = todo.popleft()
        if i in known:
            assert known[i] == j
            continue
        known[i] = j
        for a, b in rules:
            assert (i in a) == (j in b)
            if i in a:
                todo.append((a[i], b[j]))
    remaining = set(range(len(t))) - known.keys()
    parts = []
    while remaining:
        todo = [remaining.pop()]
        part = set(todo)
        while todo:
            i = todo.pop()
            for a, _ in rules:
                if i in a and a[i] in remaining:
                    target = a[i]
                    remaining.remove(target)
                    part.add(target)
                    todo.append(target)
        parts.append(frozenset(part))
    return known, parts


def check(f, t, active):
    chart = make_chart(f, t, active)
    known, parts = decode(compose(f, f), t, active, {f[i] for i in active}, chart)
    assert all(f[i] == j for i, j in known.items())
    letters = defaultdict(int)
    used = set()
    involutions = set()
    for k, part in enumerate(parts, 1):
        partner = frozenset(f[i] for i in part)
        assert partner in parts and frozenset(f[j] for j in partner) == part
        if part in used:
            continue
        assert active & (part | partner)
        used.update((part, partner))
        if partner == part:
            involutions.add(k)
        for i in partner & active:
            letters[i] = -k
        for i in part & active:
            letters[i] = k
    for i in active:
        result = []
        for letter in (letters[f[i]], letters[i], -letters[t[i]]):
            if not letter:
                continue
            if result and (result[-1] == -letter or abs(letter) in involutions and result[-1] == letter):
                result.pop()
            else:
                result.append(letter)
        assert not result
    old_y = compose(inverse(f), t)
    if full_rank(old_y, active, f):
        assert not parts
    return len(parts)


def main():
    for n in range(2, 6):
        t = [(i+1) % n for i in range(n)]
        for f in permutations(range(n)):
            for bits in range(1 << n):
                check(f, t, {i for i in range(n) if bits >> i & 1})
    # Here the two unrecovered components are exchanged, giving a free letter.
    assert check([2, 3, 0, 1], [1, 2, 3, 0], {0, 2}) == 2
    print('Squared-registration decoder and free-product quotient identities verified.')


if __name__ == '__main__':
    main()
