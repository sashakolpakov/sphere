"""Check sparse-switch prices and inheritance against the physical two-bank merge."""

from itertools import combinations, pairwise, permutations
from math import comb

from verify_dual_portal_cocore_words import evaluate
from verify_dynamic_portal_packets import inverse, multiply
from verify_stable_portal_word_shuffles import child, make_words, price
from verify_two_bank_portal_cohorts import assemble, trace
from verify_two_face_portal_word_certificates import compile_certificate


def distance(a, b):
    return len(multiply(a, inverse(b)))


def detour(a, z, b):
    return distance(a, z) + distance(z, b) - distance(a, b)


def runs(items, breaks):
    ends = [0, *breaks, len(items)]
    return [items[a:b] for a, b in pairwise(ends)]


def interleave_runs(low, high, l_breaks, h_breaks):
    result = []
    for left, right in zip(runs(low, l_breaks), runs(high, h_breaks), strict=True):
        result.extend(left)
        result.extend(right)
    return result


def check_merge(low_order, high_order, l_breaks, h_breaks, twisted):
    nl, nh = len(low_order), len(high_order)
    la, lq, low = child(low_order, nh, twist=twisted)
    ha, hq, high = child(high_order, 0, twist=twisted)
    lo = tuple(i - 1 for i in low_order)
    ho = tuple(i - 1 for i in high_order)
    lm = trace(la, lq, lo)[1]
    hn = trace(ha, hq, ho)[1]
    natural = interleave_runs("L" * nl, "H" * nh, l_breaks, h_breaks)
    ns = [natural[:i].count("H") for i, side in enumerate(natural) if side == "L"]
    actual, order, (act, suf) = assemble(
        (ha, hq), ho, (la, lq), lo, ns, [0] * nl,
        {i: () for i in range(nh + 1, nh + nl + 1)},
    )
    expected = price(low) + price(high) + detour(inverse(hn[-1]), (), hq[0])
    expected += sum(detour(lq[i - 1], (), lq[i]) for i in l_breaks)
    expected += sum(detour(hq[j - 1], hn[j], hq[j]) for j in h_breaks)
    assert actual == expected
    mixed_prefix = trace(act, suf, [i - 1 for i in order])[1]
    i = j = 0
    for pos, (before, after) in enumerate(pairwise(natural), 1):
        i += before == "L"
        j += before == "H"
        M, N = lm[i], hn[j]
        assert mixed_prefix[pos] == multiply(M, N)
        actual_l = detour(suf[pos - 1], (), suf[pos])
        actual_h = detour(suf[pos - 1], mixed_prefix[pos], suf[pos])
        if before == after == "L":
            assert actual_l == detour(lq[i - 1], (), lq[i]) + 2 * len(N)
            assert actual_h == detour(lq[i - 1], M, lq[i])
        elif before == after == "H":
            assert actual_l == detour(hq[j - 1], (), hq[j])
            assert actual_h == detour(hq[j - 1], N, hq[j]) + 2 * len(M)
        else:
            p = hq[j - 1] if before == "H" else hq[j]
            q = lq[i - 1] if before == "L" else lq[i]
            assert actual_l == detour(p, (), N) and actual_h == detour(q, M, ())


def check_stock(d, copies):
    level = [[i] * copies for i in range(2 ** d)]
    choices = {}
    switches = 0
    count = 1
    while len(level) > 1:
        merged = []
        for a in range(0, len(level), 2):
            low, high = level[a:a + 2]
            s = len(low)
            u = (s - 1) // d
            # Unequal positions exercise recovery from the single final order.
            left = tuple(1 + i * d for i in range(u))
            right = tuple(d + i * d for i in range(u))
            key = (min(low), max(high))
            choices[key] = left, right
            merged.append(interleave_runs(low, high, left, right))
            count *= comb(s - 1, u) ** 2
            switches += 2 * u
        level = merged
    labels = level[0]
    permutation = sorted(range(len(labels)), key=labels.__getitem__)
    restored = [None] * len(labels)
    for p, i in enumerate(permutation):
        restored[i] = p // copies
    assert restored == labels
    for (a, b), (left, right) in choices.items():
        mid = (a + b) // 2
        filtered = [x for x in restored if a <= x <= b]
        i = j = 0
        found_l, found_h = [], []
        for x, y in pairwise(filtered):
            i += x <= mid
            j += x > mid
            if x <= mid < y and i < len(filtered) // 2:
                found_l.append(i)
            if y <= mid < x:
                found_h.append(j)
        assert (tuple(found_l), tuple(found_h)) == (left, right)
    r = len(labels)
    assert switches <= r and count ** 2 >= d ** r


def check_common_basis(d, copies, choice):
    leaves = [[(b, i) for i in range(copies)] for b in range(2 ** d)]
    level = leaves
    requests = {}
    all_nodes = list(leaves)

    def colour(e):
        return 2 * e[0] + (1 - e[1] % 2)

    while len(level) > 1:
        merged = []
        for low, high in zip(level[::2], level[1::2], strict=True):
            gaps = []
            for items, side in ((low, "L"), (high, "H")):
                options = [i for i in range(1, len(items))
                           if items[i - 1] not in requests and
                           (side == "H" or colour(items[i - 1]) > colour(items[i]))]
                gap = options[choice % len(options)]
                requests[items[gap - 1]] = items, gap, side
                gaps.append((gap,))
            merged.append(interleave_runs(low, high, *gaps))
        all_nodes.extend(merged)
        level = merged
    root = level[0]
    clock = {e: t for t, e in enumerate(root, 1)}
    change = {}
    for e, t in clock.items():
        if e not in requests:
            change[t] = (t,)
            continue
        items, gap, side = requests[e]
        last = {}
        for p in items[:gap]:
            last[colour(p)] = clock[p]
        if side == "H":
            wanted = inverse(tuple(last[b] for b in sorted(last) if b <= colour(e)))
        else:
            wanted = tuple(last[b] for b in sorted(last) if b > colour(items[gap]))
        j = next(i for i, z in enumerate(wanted) if abs(z) == t)
        a, b = evaluate(wanted[:j], change), evaluate(wanted[j + 1:], change)
        change[t] = multiply(inverse(a), (t,), inverse(b)) if wanted[j] > 0 else multiply(b, (-t,), a)
        assert evaluate(wanted, change) == (t,)
    costs = []
    for items in all_nodes:
        act, suf, last = [], [], {}
        for e in items:
            b = colour(e)
            a = multiply(inverse(last.get(b, ())), (clock[e],))
            q = multiply(*(last[k] for k in sorted(last) if k > b))
            act.append(evaluate(a, change))
            suf.append(evaluate(q, change))
            last[b] = (clock[e],)
        perm = sorted(range(len(items)), key=lambda i: colour(items[i]))
        words = make_words(act, suf)
        words[0] = inverse(multiply(suf[0], *(act[i] for i in perm)))
        costs.append(price(words))
        if items is root:
            compile_certificate(tuple(i + 1 for i in perm), words)
    assert costs[-1] <= sum(costs[:len(leaves)]) + 2 * len(requests)


def main():
    cases = 0
    for size in (2, 3):
        sites = tuple(range(1, size + 1))
        for lo in permutations(sites):
            for ho in (sites, sites[::-1]):
                for nbreaks in range(size):
                    options = list(combinations(range(1, size), nbreaks))
                    for left in options:
                        for right in options:
                            for twisted in (False, True):
                                check_merge(lo, ho, left, right, twisted)
                                cases += 1
    for d in range(2, 7):
        check_stock(d, 2 * d + 2)
    for choice in range(8):
        check_common_basis(2, 6, choice)
    print(f"{cases} physical merge costs and all descendant-gap prices checked; "
          "five sparse-switch trees decoded and eight jointly rebased roots compiled")


if __name__ == "__main__":
    main()
