"""Compare the canonical closure of a partial clock reading to every completion."""
from itertools import permutations

from verify_fixed_bead_reduction import genus
from verify_four_comparisons_for_paired_doublets import compose, inverse


def close_paths(partial):
    result = partial.copy()
    incoming = set(partial) - {None}
    for start in range(len(partial)):
        if start in incoming:
            continue
        end = start
        while result[end] is not None:
            end = result[end]
        result[end] = start
    return result


def record(t, f, keep):
    n = len(t)
    back = inverse(f)
    page_order = []
    arrows = [None] * n
    for slot in range(n):
        if back[slot] in keep:
            page_order.append(back[slot])
        if slot not in keep:
            page_order.append(slot)
    for i in keep:
        arrows[f[i]] = t[i]
    page = close_paths(arrows)
    f0 = compose(inverse(page), t)
    assert all(f0[i] == f[i] for i in keep)
    return page_order, genus(page, page_order) == 0


def main():
    checked = 0
    for n in range(1, 7):
        t = list(range(1, n)) + [0]
        records = {}
        passing = set()
        for f in permutations(range(n)):
            page = compose(t, inverse(f))
            for bits in range(1 << n):
                keep = {i for i in range(n) if bits >> i & 1}
                key = tuple(f[i] if i in keep else None for i in range(n))
                if key not in records:
                    records[key] = record(t, f, keep)
                order, _ = records[key]
                if genus(page, order) == 0:
                    passing.add(key)
        assert passing == {key for key, (_, planar) in records.items() if planar}
        checked += len(records)
    print(f"Canonical planarity agreed with existence of a planar completion on {checked:,} partial injections.")


if __name__ == '__main__':
    main()
