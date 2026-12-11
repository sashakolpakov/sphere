"""Check exact padding costs, erased orders and renewed two-bank anchors."""

from bisect import bisect_left
from itertools import combinations, pairwise, permutations

from verify_dual_portal_cocore_words import evaluate
from verify_dynamic_portal_packets import inverse, multiply
from verify_stable_portal_word_shuffles import child, make_words, price
from verify_two_bank_portal_cohorts import assemble, trace, visible
from verify_two_face_portal_word_certificates import compile_certificate


def bank_entries(h, slots, low_labels):
    inserted = dict(zip(slots, low_labels))
    entries = []
    for j in range(1, h + 1):
        entries.append(j)
        if j in inserted:
            entries.append(inserted[j])
    return entries


def erase_padding(order, k, r):
    # The first k outer entries are exactly the first k old highs. All lows
    # occur among the first k+r natural entries, also when the last slot is k.
    first_highs = set(order[:k])
    lows = sorted(set(range(1, k + r + 1)) - first_highs)
    assert len(lows) == r
    low_rank = {entry: i for i, entry in enumerate(lows, 1)}
    ns = tuple(entry - i for i, entry in enumerate(lows, 1))
    outer_lows = [
        (p, low_rank[entry]) for p, entry in enumerate(order, 1) if entry in low_rank
    ]
    os = tuple(p - i for i, (p, _) in enumerate(outer_lows, 1))
    return ns, os, tuple(label for _, label in outer_lows)


def padded_data(active, suffix, low_order, h, k, ns, os, *, renew=False):
    """Use low generator names h+1,...,h+r and one-based natural low labels.

    ns and os give distinct increasing old gap numbers, the latter in outer
    order of the low entries. The renewing chart reserves h as final sentinel.
    """
    r = len(active)
    if not (
        r == len(suffix) == len(ns) == len(os)
        and sorted(low_order) == list(range(1, r + 1))
        and list(ns) == sorted(set(ns))
        and list(os) == sorted(set(os))
        and ns
        and 1 <= ns[0] <= ns[-1] <= k < os[0] <= os[-1] <= h
    ):
        raise ValueError("incompatible slot lists, orders or bank sizes")
    if renew and os[-1] == h:
        raise ValueError("the renewing chart requires an unused final sentinel")
    outer_prefix, natural_prefix, *_ = trace(active, suffix, [i - 1 for i in low_order])
    Y = natural_prefix[-1]
    natural_list = bank_entries(h, ns, range(h + 1, h + r + 1))
    outer_list = bank_entries(h, os, (h + i for i in low_order))
    numbers = {entry: i for i, entry in enumerate(natural_list, 1)}
    order = tuple(numbers[entry] for entry in outer_list)
    acts = {j: (j - 1, -j) if j > 1 else (-1,) for j in range(1, h + 1)}
    trans = {j: () for j in range(1, h + 1)}
    outer_slot = dict(zip(low_order, os))
    for i, u in enumerate(ns, 1):
        v = outer_slot[i]
        acts[h + i] = multiply((v,), active[i - 1], (-v,))
        trans[h + i] = multiply((v,), suffix[i - 1], (-u,))
    raw = make_words([acts[e] for e in natural_list], [trans[e] for e in natural_list])
    raw[0] = multiply((h,), inverse(Y))

    D = {j: () for j in range(1, h + 1)}
    if renew:
        for j in range(1, h + 1):
            if j <= k:
                D[j] = inverse(natural_prefix[bisect_left(ns, j)])
            else:
                D[j] = outer_prefix[bisect_left(os, j)]
    else:
        for i, u in enumerate(ns):
            end = ns[i + 1] if i + 1 < r else k + 1
            for j in range(u, end):
                D[j] = inverse(suffix[i])
    images = {j: multiply((j,), inverse(D[j])) for j in D}
    images.update({j: (j,) for j in range(h + 1, h + r + 1)})
    changed = {b: evaluate(w, images) for b, w in raw.items()}
    return order, raw, changed


def check(active, suffix, pi, h, k, ns, os):
    r = len(pi)
    order, raw, paid = padded_data(active, suffix, pi, h, k, ns, os)
    assert erase_padding(order, k, r) == (tuple(ns), tuple(os), tuple(pi))
    high_active = [(j - 1, -j) if j > 1 else (-1,) for j in range(1, h + 1)]
    cost, generic_order, (old_active, old_suffix) = assemble(
        (high_active, [()] * h),
        tuple(range(h)),
        (active, suffix),
        tuple(i - 1 for i in pi),
        ns,
        os,
        {i: () for i in range(h + 1, h + r + 1)},
    )
    generic = make_words(old_active, old_suffix)
    generic[0] = inverse(
        multiply(old_suffix[0], *(old_active[i - 1] for i in generic_order))
    )
    assert cost == price(raw) and (order, raw) == (generic_order, generic)
    Y = multiply(*(active[i - 1] for i in pi))
    path = [(), *suffix, ()]
    variation = sum(len(multiply(q, inverse(q_next))) for q, q_next in pairwise(path))
    expected = 4 * h - 1 + 8 * r + 2 * sum(map(len, active)) + len(Y) + 2 * variation
    assert price(paid) == expected
    compile_certificate(order, paid)
    if os[-1] == h:
        return
    _, _, renewed = padded_data(active, suffix, pi, h, k, ns, os, renew=True)
    count = h + r
    actual_active = [renewed[2 * i - 1] for i in range(1, count + 1)]
    actual_suffix = [()] * count
    for i in range(count - 1, -1, -1):
        rest = actual_suffix[i + 1] if i + 1 < count else ()
        actual_suffix[i] = multiply(renewed[2 * (i + 1)], rest)
    outer, _, _, _, gaps = trace(actual_active, actual_suffix, [i - 1 for i in order])
    for j in range(1, k + 1):
        if j not in ns:
            assert gaps[j + bisect_left(ns, j)] == ((j,), (j,))
    for j in range(k + 1, h + 1):
        if j not in os:
            assert outer[j + bisect_left(os, j)] == (j,)
    assert renewed[0] == (h,)
    compile_certificate(order, renewed)


def check_sparse_enrichment(g, h):
    # Number boundaries after the first through penultimate direct-sum blocks.
    sigma = (2, 4, 1, 3)
    d = len(sigma)
    active, suffix, outer = [], [], []
    for b in range(g):
        local_a, local_q, _ = child(sigma, h + b * d, twist=(b % 2 == 0))
        active.extend(local_a)
        suffix.extend(local_q)
        outer.extend(b * d + i - 1 for i in sigma)
    low_words = make_words(active, suffix)
    low_words[0] = inverse(multiply(suffix[0], *(active[i] for i in outer)))
    previous = price(low_words)
    high = ([(j - 1, -j) if j > 1 else (-1,) for j in range(1, h + 1)], [()] * h)
    cases = 0
    for nb in combinations(range(1, g), h):
        ns = [bisect_left(nb, b + 1) for b in range(g) for _ in sigma]
        for ob in combinations(range(1, g), h):
            os = [bisect_left(ob, b + 1) for b in range(g) for _ in sigma]
            pivots = {h + i + 1: ((s,) if s else ()) for i, s in enumerate(os)}
            cost, order, _ = assemble(
                high, tuple(range(h)), (active, suffix), outer, ns, os, pivots
            )
            assert cost - previous <= 12 * h - 3
            blocks = visible(order)
            assert len(blocks) == g
            marked = {shift + j for shift, _ in blocks for j in range(1, d + 1)}
            high_outer = [
                (p, label) for p, label in enumerate(order, 1) if label not in marked
            ]
            assert len(high_outer) == h
            assert tuple(label for _, label in high_outer) == tuple(
                sorted(label for _, label in high_outer)
            )
            assert tuple(
                label - j for j, (_, label) in enumerate(high_outer, 1)
            ) == tuple(d * b for b in nb)
            assert tuple(p - j for j, (p, _) in enumerate(high_outer, 1)) == tuple(
                d * b for b in ob
            )
            cases += 1
    return cases


def main():
    checks = renewed = 0
    for k, l, r in ((2, 3, 1), (3, 4, 2), (3, 4, 3)):
        h = k + l + 1
        for pi in permutations(range(1, r + 1)):
            for twist in (False, True):
                active, suffix, _ = child(pi, h, twist)
                if twist:
                    assert suffix[0] and suffix[-1]
                for ns in combinations(range(1, k + 1), r):
                    for os in combinations(range(k + 1, h + 1), r):
                        check(active, suffix, pi, h, k, ns, os)
                        checks += 1
                        renewed += os[-1] < h
    sparse = sum(check_sparse_enrichment(g, h) for g, h in ((4, 1), (4, 2), (5, 2)))
    print(
        f"{checks} exact padding costs and erased inputs; {renewed} renewed bank "
        f"certificates with unit anchors; {sparse} sparse direct-sum enrichments; "
        "all physically compiled"
    )


if __name__ == "__main__":
    main()
