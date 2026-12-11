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


if __name__ == "__main__":
    count = 0
    for k in (1, 2, 3):
        for size in range(7):
            for order in product(range(k), repeat=size):
                check(k, [order])
                count += 1
    for a, b in product(permutations(range(4)), repeat=2):
        check(4, [a, b])
        count += 1
    print(f"{count} epoch schedules verified on their physical-path crossing lists")
