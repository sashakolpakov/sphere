"""Recover a sparse binary fragment matching solely from its unwelded native banks."""

from math import comb
from random import Random

from verify_affine_orientation_stock import decode_parent, fragments, inverse
from verify_native_two_ended_matching_marks import (
    check_monodromy, check_plat, pack, read_action, rename, unpack, unweld, welded_action,
)


def reference(index):
    return 1 if index % 2 == 0 else -1


def safe_sites(order):
    u = len(order)
    safe = set(order)
    for x, y in zip(order, order[1:]):
        delta = (y - x) % u
        if delta in (1, u - 1):
            forbidden = 1 if delta == 1 else -1
            safe.discard(x if reference(x) != forbidden else y)
    assert len(safe) * 3 >= u
    return sorted(safe)


def make_matching(widths, offsets, choose, level=0, node=0):
    m = widths[level]
    if level + 1 == len(widths):
        return tuple(range(m))
    u = widths[level + 1]
    parts = fragments(m, m // 2 - u)
    banks, signed_orders = [], []
    for shore in (0, 1):
        child = 2 * node + shore
        order = make_matching(widths, offsets, choose, level + 1, child)
        changed = choose(offsets[level] + child * u, u, order)
        signs = tuple(-reference(x) if x in changed else reference(x) for x in order)
        banks.append(tuple(v for x, sign in zip(order, signs) for v in parts[x][::sign]))
        signed_orders.append((order, signs))
    target = inverse(banks[1])
    matching = tuple(target[(x - 1) % m] for x in banks[0])
    assert decode_parent(matching, m // 2 - u, 1) == tuple(signed_orders)
    return matching


def unrank_subset(rank, slots, count):
    assert 0 <= rank < comb(slots, count)
    chosen, x = set(), slots - 1
    for k in range(count, 0, -1):
        while comb(x, k) > rank:
            x -= 1
        chosen.add(x)
        rank -= comb(x, k)
        x -= 1
    assert rank == 0
    return chosen


def native_read(rank, t, matching, rng):
    j = len(matching)
    bases = [28] * (2 * j - 2) + [8] * max(0, t - 1)
    digits = unpack(rank, bases)
    chain = () if t else None
    for digit in reversed(digits[2 * j - 2:]):
        chain = ((digit + 1, chain),)
    welded, modules = welded_action(digits[:2 * j - 2], matching, chain, ())
    welded = rename(welded, rng)
    check_monodromy(welded, modules, j)
    check_plat(welded)
    *_, original, cuts = read_action(welded, j)
    assert original == matching and len(cuts) == j
    repaired = rename(unweld(welded, cuts), rng)
    check_monodromy(repaired, modules, 0)
    check_plat(repaired)
    seen, chain, marks, after, cuts = read_action(repaired, j)
    assert not marks and after is None and not cuts
    assert len(repaired[0]) == 26 * (4 * j - 2 + t) + 4
    read = list(seen)
    while chain:
        (slot, chain), = chain
        read.append(slot - 1)
    return pack(read, bases), len(repaired[0])


def main():
    if not __debug__:
        raise RuntimeError("Run without -O to enable the checks.")
    j, depth = 128, 4
    widths, offsets, slots = [j], [], 0
    for i in range(depth):
        u = ((widths[-1] // 2 - 1) // 2) * 2
        widths.append(u)
        offsets.append(slots)
        slots += 2 ** (i + 1) * u
    count = sum(2 ** (i + 1) * (widths[i + 1] // depth) for i in range(depth))
    rng = Random(62831)
    selected = set()

    def sample(first, u, order):
        change = set(rng.sample(safe_sites(order), u // depth))
        selected.update(first + x for x in change)
        return change

    matching = make_matching(widths, offsets, sample)
    assert len(selected) == count
    rank = sum(comb(x, k) for k, x in enumerate(sorted(selected), start=1))
    capacity = 28 ** (2 * j - 2)
    t = 0
    while capacity * 8 ** max(0, t - 1) < comb(slots, count):
        t += 2
    assert t == 0 and rank % 512 != 0
    for chain_length in (t, t + 4):
        recovered, sheets = native_read(rank, chain_length, matching, rng)
        read = unrank_subset(recovered, slots, count)
        assert read == selected

        def restore(first, u, order):
            sites = {x for x in range(u) if first + x in read}
            assert len(sites) == u // depth and sites <= set(safe_sites(order))
            return sites

        assert make_matching(widths, offsets, restore) == matching
        print(f"{j} contacts cut and decoded, {count} flips in {slots} slots across "
              f"{depth} levels, {chain_length} extra modules, {sheets} repaired sheets.")


if __name__ == "__main__":
    main()
