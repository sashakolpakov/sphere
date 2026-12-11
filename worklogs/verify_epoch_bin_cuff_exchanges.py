"""Check chronological hub contraction and every within-bin exchange on the native paths."""

from itertools import pairwise, permutations, product

from alternating_high_cuff_paths import cuff_trees


def build_orders(k, epochs):
    visits = []
    slots = {}
    for e, word in enumerate(epochs):
        assert set(word) <= set(range(k))
        for j in [*reversed(range(k)), *word]:
            slots.setdefault((j, e), []).append(len(visits))
            visits.append(j)
    n = len(visits)
    rank = n
    payload = [0] * n
    for group in sorted(slots):
        for s in slots[group]:
            rank += 1
            payload[s] = rank
    order = [v for s, x in enumerate(payload, 1) for v in (s, x)]
    return visits, slots, payload, order


def check(k, epochs):
    visits, groups, payload, permutation = build_orders(k, epochs)
    _, red, green = cuff_trees(permutation)
    n = len(visits)
    assert not red[0][2]
    assert all(not edge[2] for edge in green[: n - 1])
    live = set(range(n))
    for (j, _), occurrences in sorted(groups.items(), reverse=True):
        for s, t in pairwise(occurrences):
            i = payload[s]
            assert payload[t] == i + 1
            a, b, hits = green[i - 1]
            assert (a, b) == (2 * s + 2, 2 * t + 2)
            incoming = {
                row // 2 - 1 for row, column in hits if column == i and row % 2 == 0
            }
            expected = {v for v in range(s + 1, t) if visits[v] > j} | {t}
            assert incoming == expected
            assert incoming & live == {t}
            live.remove(t)
    assert live == {ts[0] for ts in groups.values()}
    assert len(live) == len(epochs) * k


def check_rounds(k, rounds):
    free = [j for round_order in rounds for j in round_order]
    visits, groups, payload, order = build_orders(k, [[*free, *range(k)]])
    n = len(visits)
    assert order[-1] == 2 * n
    _, red, green = cuff_trees(order)

    def time(cuff):
        return cuff or 2 * n + 1

    for a, b, hits in green:
        levels = [time(a), *(row - 1 for row, _ in hits), time(b)]
        assert sorted(levels, reverse=time(a) > time(b)) == levels

    def crosses(edge, threshold):
        a, b = sorted(time(v) for v in edge[:2])
        return a <= threshold < b

    for cut in range(2 * k, 2 * n, 2 * k):
        assert sum(crosses(edge, cut) for edge in red) == 2
        assert sum(crosses(edge, cut) for edge in green) == 2 * k + 1
        assert sum(crosses(edge, cut) for edge in green[: n - 1]) == 1
    for epoch, round_word in enumerate(rounds, 1):
        start = epoch * k
        live = set(range(start, start + k))
        for j in reversed(range(k)):
            s = start + round_word.index(j)
            earlier, here, later = groups[j, 0][epoch - 1 : epoch + 2]
            assert (
                here == s and payload[earlier] + 1 == payload[s] == payload[later] - 1
            )
            outgoing = green[payload[s] - 1]
            incoming = green[payload[earlier] - 1]
            for edge, expected in [
                (outgoing, {v for v in range(s + 1, start + k) if visits[v] > j}),
                (incoming, {v for v in range(start, s) if visits[v] > j} | {s}),
            ]:
                found = {
                    row // 2 - 1
                    for row, _ in edge[2]
                    if row % 2 == 0 and start <= row // 2 - 1 < start + k
                }
                assert found == expected
                if edge is outgoing:
                    assert not found & live
            live.remove(s)


if __name__ == "__main__":
    count = 0
    for k in (1, 2, 3):
        for size in range(7):
            for order in product(range(k), repeat=size):
                check(k, [order])
                count += 1
    for a, b in product(permutations(range(4)), repeat=2):
        check(4, [a, b])
        check_rounds(4, [a, b])
        count += 1
    print(f"{count} epoch schedules verified on their physical-path crossing lists")
