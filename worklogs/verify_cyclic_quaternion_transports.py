"""Check the cyclic transport reduction, its two marked rows, and the order-56 group."""

from argparse import ArgumentParser

from verify_cubic_seed_packet_equations import check_quaternion, face_returns, multiply
from verify_four_comparisons_for_paired_doublets import cycles, inverse


def cubic_actions(labels, size):
    if not labels:
        yield list(range(size))
        return
    first, *rest = labels
    for second in rest:
        for third in rest:
            if second == third:
                continue
            for action in cubic_actions([j for j in rest if j not in (second, third)], size):
                action[first], action[second], action[third] = second, third, first
                yield action


def cyclic_data(kappa, y):
    q, z_clock = face_returns(kappa, y)
    if len(cycles(q)) + len(cycles(z_clock)) != len(kappa) + 1:
        return None
    transport = multiply(inverse(kappa), y)
    a = inverse(transport)
    ts = [multiply(q, transport)]
    for _ in range(2):
        ts.append(multiply(q, ts[-1], inverse(q)))
    ws = [multiply(ts[r], inverse(ts[(r+1) % 3]), inverse(ts[r-1])) for r in range(3)]
    assert multiply(inverse(a), q, a, a) == kappa
    assert multiply(inverse(q), ws[0]) == kappa
    assert multiply(ws[2], ws[1], ws[0]) == multiply(kappa, kappa, kappa)
    assert check_quaternion(ts)
    fixed, = [i for i, j in enumerate(q) if i == j]
    level = [0] * len(q)
    j = fixed
    for n in range(1, len(q)):
        j = kappa[j]
        level[j] = (n - 1) % 3
    level[fixed] = (len(q) - 1) % 3
    assert [(level[q[i]] + 1 - level[i]) % 3 for i in range(len(q))] == [
        int(i == fixed) for i in range(len(q))]
    assert [(1 + level[transport[transport[i]]] - level[transport[q[i]]]) % 3
            for i in range(len(q))] == [int(i == a[a[fixed]]) for i in range(len(q))]
    return ts, ws


def group_order(*perms):
    identity = tuple(range(len(perms[0])))
    seen = {identity}
    queue = [identity]
    for current in queue:
        for generator in perms:
            nxt = tuple(generator[j] for j in current)
            if nxt not in seen:
                seen.add(nxt)
                queue.append(nxt)
    return len(queue)


def normalized(word):
    back = [-x for x in word[::-1]]
    return min(tuple(w[k:] + w[:k]) for w in (word, back) for k in range(len(w)))


def check_native(ts):
    from regina import engine as regina

    degree = len(ts[0])
    group = regina.GroupPresentation(3 * degree)
    for r, transport in enumerate(ts):
        for i in range(degree):
            row = regina.GroupExpression()
            row.addTermLast(r * degree + i, 1)
            row.addTermLast(((r + 1) % 3) * degree + transport[i], 1)
            row.addTermLast(((r - 1) % 3) * degree + i, -1)
            group.addRelation(row)
    group.simplify()
    assert group.countGenerators() == group.countRelations() == 2
    got = []
    for j in range(group.countRelations()):
        rel = group.relation(j)
        word = []
        for k in range(rel.countTerms()):
            term = rel.term(k)
            letter = (term.generator + 1) * (1 if term.exponent > 0 else -1)
            word.extend([letter] * abs(term.exponent))
        got.append(normalized(word))
    assert sorted(got) == sorted([normalized([1]*3 + [2, 1, 2]),
                                  normalized([1]*4 + [-2] + [1]*6 + [-2])])


def main():
    options = ArgumentParser()
    options.add_argument('--regina', action='store_true')
    args = options.parse_args()
    for size in (4, 7, 10):
        clock = list(range(1, size)) + [0]
        count = sum(cyclic_data(clock, y) is not None
                    for y in cubic_actions(list(range(1, size)), size))
        print(f'{size} sites: {count} passing full planar pages with hidden singleton zero')
    ts, ws = cyclic_data([1, 2, 3, 4, 5, 6, 0], [0, 3, 6, 4, 1, 2, 5])
    assert all(sorted(map(len, cycles(z))) == [1, 2, 4] for z in ts)
    assert [group_order(*perms) for perms in (ts, ws)] == [168, 168]
    if args.regina:
        check_native(ts)
        print('All 21 native rows reduce to the two order-56 relators.')


if __name__ == '__main__':
    main()
