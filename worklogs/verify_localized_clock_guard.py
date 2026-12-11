"""Check an increasing helper cohort which separates the two clock banks."""

from bisect import bisect_left
from itertools import combinations

from verify_dual_portal_cocore_words import evaluate
from verify_dynamic_portal_packets import inverse, multiply
from verify_portal_anchor_cut_renewal import increasing_seed, turn_graph
from verify_stable_portal_word_shuffles import make_words, price
from verify_two_bank_portal_cohorts import assemble, trace
from verify_two_face_portal_word_certificates import compile_certificate


def apply_guard(state, us, a, parking, b, vs):
    """All inputs name original unit anchors in their current banks."""
    order, words, natural, outer = state
    k, h = len(us), len(order)
    assert k == len(vs) and k >= 1
    ng = {v: g for g, v in natural.items()}
    og = {v: g for g, v in outer.items()}
    ns = [*(ng[i] for i in us), ng[a], *([ng[parking]] * k)]
    os = [*([0] * k), og[b], *(og[i] for i in vs)]
    assert ns == sorted(ns) and os == sorted(os)
    assert len(set(us) | {a, parking, b} | set(vs)) == 2 * k + 3
    d = 2 * k + 1

    def y(s):
        return (h + s,) if s else ()

    active = [words[2 * j - 1] for j in range(1, h + 1)]
    suffix = [
        multiply(*(words[2 * t] for t in range(j, h + 1))) for j in range(1, h + 1)
    ]
    high_order = [i - 1 for i in order]
    path, _, _, _, gaps = trace(active, suffix, high_order)
    assert all(gaps[g] == ((v,), (v,)) for g, v in natural.items())
    assert all(path[g] == (v,) for g, v in outer.items())
    sentinel = outer[h]
    assert words[0] == (sentinel,) and not suffix[0]

    local = [multiply(y(s - 1), inverse(y(s))) for s in range(1, d + 1)]
    _, new_order, (new_active, new_suffix) = assemble(
        (active, suffix),
        high_order,
        (local, [()] * d),
        range(d),
        ns,
        os,
        {h + i: () for i in range(1, d + 1)},
    )
    raw = make_words(new_active, new_suffix)
    raw[0] = multiply((sentinel,), y(d))

    colors = {-u: s for s, u in enumerate(us, 1)}
    colors.update({-v: k + 1 + s for s, v in enumerate(vs, 1)})
    colors.update({-a: k, -b: k, -parking: 0})

    def retain(bank, used, slots):
        result = {}
        for g, v in bank.items():
            if v in used:
                continue
            s = bisect_left(slots, g)
            colors[-v] = s
            result[g + s] = v
        return result

    next_n = retain(natural, {*us, a, parking}, ns)
    next_o = retain(outer, {*vs, b}, os)
    shear = {
        i: multiply(y(colors.get(i, 0)), (i,), inverse(y(colors.get(-i, 0))))
        for i in range(1, h + 1)
    }
    shear.update({h + i: (h + i,) for i in range(1, d + 1)})
    installed = {band: evaluate(w, shear) for band, w in raw.items()}
    graph = turn_graph(h, {band: w for band, w in words.items() if band})
    energy = sum(
        weight * len(multiply(inverse(y(colors.get(i, 0))), y(colors.get(j, 0))))
        for i, j, weight in graph.edges.data("capacity")
    )
    assert price(installed) == price(words) + energy + 20 * k + 12
    new_path, _, _, _, new_gaps = trace(
        [evaluate(w, shear) for w in new_active],
        [evaluate(q, shear) for q in new_suffix],
        [i - 1 for i in new_order],
    )
    assert all(new_gaps[g] == ((v,), (v,)) for g, v in next_n.items())
    assert all(new_path[g] == (v,) for g, v in next_o.items())
    assert installed[0] == (sentinel,)
    compile_certificate(new_order, installed)
    return new_order, installed, next_n, next_o


def seed(n):
    h = 2 * n + 2
    order, words, _ = increasing_seed(h)
    return (
        order,
        words,
        {u: u for u in range(1, n + 1)},
        {
            **{v: v for v in range(n + 1, 2 * n + 1)},
            h: h,
        },
    )


def read_partitions(order, sizes):
    r, m = sum(sizes), len(sizes)
    n = r + 2 * m
    old_rank = 2 * n + 2
    high, natural_site, outer_batch = {}, {}, {}
    rank = 0
    for high_slot in range(1, old_rank + 1):
        rank += 1
        high[high_slot] = rank
        if high_slot <= r:
            rank += 1
            natural_site[rank] = high_slot
        elif high_slot <= r + m:
            rank += 1  # A fixed clock follows this high label.
        elif high_slot <= n:
            stage = high_slot - r - m - 1
            for _ in range(sizes[stage]):
                rank += 1
                outer_batch[rank] = stage
    assert rank == len(order)
    first, offset = [], 0
    for size in reversed(sizes):
        batch = tuple(natural_site[i] for i in order[offset : offset + size])
        assert batch == tuple(sorted(batch))
        first.append(batch)
        offset += size
    positions = {i: j for j, i in enumerate(order)}
    second = [[] for _ in sizes]
    for site in range(1, r + 1):
        high_entry = high[n + m + site]
        planted = order[positions[high_entry] + 1]
        second[outer_batch[planted]].append(site)
    return tuple(reversed(first)), tuple(map(tuple, second))


def check_variable_orders():
    sizes = (1, 2)
    r, m = sum(sizes), len(sizes)
    n = r + 2 * m
    partitions = [
        (single, tuple(i for i in range(1, r + 1) if i not in single))
        for single in combinations(range(1, r + 1), sizes[0])
    ]
    seen = set()
    for natural in partitions:
        for outer in partitions:
            state = seed(n)
            for stage, (us, outs) in enumerate(zip(natural, outer), 1):
                vs = [n + m + i for i in outs]
                state = apply_guard(state, us, r + stage, r + m + stage, n + stage, vs)
            order = state[0]
            assert read_partitions(order, sizes) == (natural, outer)
            seen.add(order)
    assert len(seen) == 9


def main():
    first = seed(6)
    cases = 0
    for k in (1, 2, 3):
        for us in combinations(range(1, 4), k):
            for vs in combinations(range(9, 12), k):
                apply_guard(first, us, 4, 5, 8, vs)
                cases += 1
    state = seed(11)
    state = apply_guard(state, [2, 4], 6, 9, 12, [17, 19])
    state = apply_guard(state, [1, 5], 7, 10, 13, [16, 20])
    apply_guard(state, [3], 8, 11, 14, [18])
    check_variable_orders()
    print(
        f"{cases} independent placements and three overlapping successive guards checked against literal words and physical disks"
    )
    print("Both ordered partitions recovered in all nine variable-order plays.")


if __name__ == "__main__":
    main()
