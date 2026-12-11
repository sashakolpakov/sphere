"""Compile two-bank cohort certificates and check their exact marginal prices."""

from itertools import combinations_with_replacement, pairwise, permutations, product
from math import comb

from verify_dual_portal_cocore_words import evaluate
from verify_dynamic_portal_packets import inverse, multiply
from verify_stable_portal_word_shuffles import child, make_words, price
from verify_two_face_portal_word_certificates import compile_certificate


def distance(a, b):
    return len(multiply(a, inverse(b)))


def detour(start, interior, end):
    walk = [start, *interior, end]
    return sum(distance(a, b) for a, b in pairwise(walk)) - distance(start, end)


def prefixes(words):
    out = [()]
    for word in words:
        out.append(multiply(out[-1], word))
    return out


def trace(active, conjugators, order):
    outer = prefixes(active[i] for i in order)
    natural = prefixes(multiply(inverse(q), a, q) for q, a in zip(conjugators, active))
    assert outer[-1] == natural[-1]
    before = [multiply(q, inverse(natural[i])) for i, q in enumerate(conjugators)]
    after = [multiply(q, inverse(natural[i + 1])) for i, q in enumerate(conjugators)]
    inverse_outer = list(map(inverse, outer))
    gap_edges = list(zip([inverse_outer[-1], *after], [*before, inverse_outer[-1]]))
    return inverse_outer, natural, before, after, gap_edges


def interleave(high, low, slots):
    merged = []
    for j, item in enumerate([*high, None]):
        merged.extend(("l", val) for val, slot in zip(low, slots) if slot == j)
        if item is not None:
            merged.append(("h", item))
    return merged


def check_tree_target(graph, pivots):
    pins = {v[1] for edge in graph for v in edge if v[0] == "pin"}
    target = {w[j:] for w in pins for j in range(len(w) + 1)}
    variables = list(pivots)

    def value(assignment, v):
        return v[1] if v[0] == "pin" else assignment[v[1]]

    def assignment_cost(points):
        assignment = dict(zip(variables, points))
        return sum(
            distance(value(assignment, a), value(assignment, b)) for a, b in graph
        )

    optimum = min(
        assignment_cost(points) for points in product(target, repeat=len(variables))
    )
    # For d(a,b)=|ab^-1| the component beyond an edge consists of words with
    # the same nonempty suffix. Edges added on paths to the identity can cost zero.
    lower = 0
    for suffix in target - {()}:
        fixed = {p: p[-len(suffix) :] == suffix for p in pins}
        binary_values = []
        for bits in product((False, True), repeat=len(variables)):
            assignment = dict(zip(variables, bits))
            sides = {("pin", p): v for p, v in fixed.items()}
            sides.update(
                {v: assignment[v[1]] for edge in graph for v in edge if v[0] != "pin"}
            )
            binary_values.append(sum(sides[a] != sides[b] for a, b in graph))
        lower += min(binary_values)
    assert lower == optimum


def assemble(
    high,
    high_order,
    low,
    low_order,
    natural_slots,
    outer_slots,
    pivots,
    check_optimum=False,
):
    ha, hq = high
    la, lq = low
    po, hn, hb, he, _edges = trace(ha, hq, high_order)
    lp, ln, lb, le, _ = trace(la, lq, low_order)
    outer = interleave(high_order, low_order, outer_slots)
    natural = interleave(range(len(ha)), range(len(la)), natural_slots)
    numbering = {item: i for i, item in enumerate(natural, 1)}
    low_outer = dict(zip(low_order, outer_slots))
    images = {i: multiply(inverse(t), (i,), t) for i, t in pivots.items()}
    graph = []

    def energy(w, start, end):
        points = [start, *(pivots[abs(x)] for x in w), end]
        value = len(w) + sum(distance(a, b) for a, b in pairwise(points))
        assert len(multiply(start, evaluate(w, images), inverse(end))) == value
        if check_optimum:
            nodes = [("pin", start), *(("pivot", abs(x)) for x in w), ("pin", end)]
            graph.extend(pairwise(nodes))
        return value

    active, transport = [], []
    previous = (po[-1], lp[-1])
    paid = 0
    r = 0
    for side, i in natural:
        if side == "h":
            active.append(ha[i])
            transport.append(hq[i])
            before, after = (hb[i], inverse(ln[r])), (he[i], inverse(ln[r]))
            paid += 2 * len(ha[i])
        else:
            p = po[low_outer[i]]
            active.append(multiply(p, evaluate(la[i], images), inverse(p)))
            transport.append(multiply(p, evaluate(lq[i], images), hn[natural_slots[i]]))
            before, after = (p, lb[i]), (p, le[i])
            paid += 2 * energy(la[i], p, p)
            r += 1
        paid += energy(
            multiply(previous[1], inverse(before[1])), previous[0], before[0]
        )
        previous = after
    paid += energy(multiply(previous[1], inverse(lp[-1])), previous[0], po[-1])
    whole = multiply(*(active[numbering[key] - 1] for key in outer))
    words = make_words(active, transport)
    words[0] = multiply(inverse(whole), inverse(transport[0]))
    encoded = tuple(numbering[x] for x in outer)
    assert price(words) == paid
    compile_certificate(encoded, words)
    if check_optimum:
        check_tree_target(graph, pivots)
    return paid, encoded, (active, transport)


def check_mixed():
    cases = 0
    for n, m in ((1, 2), (2, 1), (2, 2)):
        for ho in permutations(range(n)):
            ha, hq, _ = child(tuple(i + 1 for i in ho), 0, True)
            for lo in permutations(range(m)):
                la, lq, _ = child(tuple(i + 1 for i in lo), n, True)
                p = trace(ha, hq, ho)[0]
                domains = list(combinations_with_replacement(range(n + 1), m))
                for ns, os in product(domains, repeat=2):
                    pivots = {
                        n + i + 1: p[(i + sum(ns) + 1) % len(p)] for i in range(m)
                    }
                    assemble(
                        (ha, hq),
                        ho,
                        (la, lq),
                        lo,
                        ns,
                        os,
                        pivots,
                        check_optimum=(cases % 17 == 0),
                    )
                    cases += 1
    return cases


SIGMA = (2, 4, 1, 3)


def visible(order):
    found = []
    for start in range(len(order) - 3):
        group = order[start : start + 4]
        shift = min(group) - 1
        if tuple(v - shift for v in group) == SIGMA:
            found.append((shift, start))
    return found


def check_blocks():
    h, k = 4, 2
    high_order = tuple(range(h))
    ha = [multiply((-i,) if i else (), (i + 1,)) for i in high_order]
    high = ha, [()] * h
    pw, _, _, _, edges = trace(*high, high_order)
    old_words = make_words(*high)
    old_words[0] = pw[-1]
    old_cost = price(old_words)
    keys = set()
    base_cost = 0
    all_a, all_q, all_o = [], [], []
    for block in range(k):
        a, q, _ = child(SIGMA, h + block * 4, True)
        route = [(), *q, ()]
        base_cost += (
            2 * sum(map(len, a))
            + sum(distance(x, y) for x, y in pairwise(route))
            + len(multiply(*(a[i - 1] for i in SIGMA)))
        )
        all_a.extend(a)
        all_q.extend(q)
        all_o.extend(4 * block + i - 1 for i in SIGMA)
    for ns, os in product(
        combinations_with_replacement(range(1, h + 1), k),
        combinations_with_replacement(range(h + 1), k),
    ):
        ps = [pw[g] for g in os]
        pivots = {h + 4 * b + j: ps[b] for b in range(k) for j in range(1, 5)}
        nat = [g for g in ns for _ in SIGMA]
        out = [g for g in os for _ in SIGMA]
        cost, encoded, _ = assemble(
            high, high_order, (all_a, all_q), all_o, nat, out, pivots
        )
        extra = detour(edges[0][0], reversed(ps), edges[0][1])
        for g in set(ns):
            extra += detour(
                edges[g][0], [p for p, s in zip(ps, ns) if s == g], edges[g][1]
            )
        assert cost - old_cost == base_cost + extra
        assert extra <= 6 * k
        blocks = visible(encoded)
        # Starts subtract the sites of all previously inserted blocks.
        assert [(s - 4 * j, t - 4 * j) for j, (s, t) in enumerate(blocks)] == list(
            zip(ns, os)
        )
        if len(set(ns)) == k:
            keys.add(encoded)
    assert len(keys) == comb(h, k) * comb(h + k, k)
    return len(keys)


def check_renewal():
    stored = (1, 2, 3, 4, 5)
    high = child(stored, 0)[:2]
    for step in range(3):
        n = len(stored)
        previous = visible(stored)
        if previous:
            # Split the first old copy only on the natural bank and the other
            # only on the outer bank. Natural and outer ranks use zero-based gaps.
            ns = (previous[0][0] + 1, n)
            os = (0, previous[1][1] + 1)
        else:
            ns, os = (1, 3), (2, 4)
        la, lq, lo = [], [], []
        for j in range(2):
            a, q, _ = child(SIGMA, n + 4 * j)
            la.extend(a)
            lq.extend(q)
            lo.extend(4 * j + i - 1 for i in SIGMA)
        outer = tuple(i - 1 for i in stored)
        natural_slots = [g for g in ns for _ in SIGMA]
        outer_slots = [g for g in os for _ in SIGMA]
        pivots = {n + i: () for i in range(1, 9)}
        _, encoded, high = assemble(
            high, outer, (la, lq), lo, natural_slots, outer_slots, pivots
        )
        blocks = visible(encoded)
        assert len(blocks) == 2
        removed = {i for start, _ in blocks for i in range(start + 1, start + 5)}
        survivors = [i for i in encoded if i not in removed]
        rank = {v: j for j, v in enumerate(sorted(survivors), 1)}
        assert tuple(rank[v] for v in survivors) == stored
        stored = encoded
    return len(stored)


if __name__ == "__main__":
    print(f"arbitrary two-bank checks: {check_mixed()}")
    print(f"distinct placements recovered at h=4, k=2: {check_blocks()}")
    print(f"repeated two-sided erasure passed through size {check_renewal()}")
