"""Regenerate both unused portal banks and erase a complete matching at the end."""

from collections import Counter
from itertools import pairwise, permutations

from verify_dual_portal_cocore_words import evaluate
from verify_dynamic_portal_packets import inverse, multiply
from verify_portal_anchor_cut_renewal import end_colours, increasing_seed, turn_graph
from verify_portal_inflation_words import local_certificate, prefix_difference
from verify_stable_portal_word_shuffles import make_words, price
from verify_two_face_portal_word_certificates import compile_certificate

SIGMA = (2, 4, 1, 3)
D = len(SIGMA)


def read_endpoints(order, words):
    h = len(order)
    active = [(), *(words[2 * i - 1] for i in range(1, h + 1))]
    suffix = [()] * (h + 2)
    for i in range(h, 0, -1):
        suffix[i] = multiply(words[2 * i], suffix[i + 1])
    natural = [()]
    for i in range(1, h + 1):
        natural.append(multiply(natural[-1], inverse(suffix[i]), active[i], suffix[i]))
    outer = [()]
    for i in order:
        outer.append(multiply(inverse(active[i]), outer[-1]))
    assert natural[-1] == inverse(outer[-1])
    assert words[0] == multiply(outer[-1], inverse(suffix[1]))
    gaps = {
        i: (
            multiply(suffix[i], inverse(natural[i])),
            multiply(suffix[i + 1], inverse(natural[i])),
        )
        for i in range(1, h)
    }
    return active, suffix, natural, outer, gaps


def init(size):
    h = 2 * size + 2
    order, words, _ = increasing_seed(h)
    nat = {j: j for j in range(1, size + 1)}
    out = {size + j: size + j for j in range(1, size + 1)}
    out[h] = h
    return order, words, nat, out


def renew_matching(state, naturals, outers, *, physical=True):
    order, high, nat_bank, out_bank = state
    a, q, natural, outer, gaps = read_endpoints(order, high)
    h, k = len(order), len(naturals)
    assert 0 < k == len(outers)
    assert all(gaps[g] == ((v,), (v,)) for g, v in nat_bank.items())
    assert all(outer[g] == (v,) for g, v in out_bank.items())
    assert list(naturals) == sorted(set(naturals)) and set(naturals) <= nat_bank.keys()
    assert (
        list(outers) == sorted(set(outers))
        and set(outers) < out_bank.keys()
        and h not in outers
    )

    def new_low(s):
        return (h + D * s,) if s else ()

    fixed = {0: 0}

    def retain(bank, used):
        result = {}
        for g, v in bank.items():
            if g in used:
                continue
            prior = sum(p < g for p in used)
            assert v not in fixed and -v not in fixed
            fixed[v], fixed[-v] = 0, prior
            result[g + D * prior] = v
        return result

    next_nat = retain(nat_bank, naturals)
    next_out = retain(out_bank, outers)
    assignment, energy = end_colours(turn_graph(h, high), fixed)
    shear = {
        i: multiply(new_low(assignment[i]), (i,), inverse(new_low(assignment[-i])))
        for i in range(1, h + 1)
    }
    shear.update({i: (i,) for i in range(h + 1, h + D * k + 1)})
    assert (
        price({b: evaluate(w, shear) for b, w in high.items()}) == price(high) + energy
    )

    active = {("high", i): a[i] for i in order}
    suffix = {("high", i): q[i] for i in order}
    local_active = {i: prefix_difference(p, p + 1) for p, i in enumerate(SIGMA)}
    local_q = local_certificate(SIGMA)
    local_path = [(), *local_q, ()]
    template_cost = 2 * sum(map(len, local_active.values())) + sum(
        len(multiply(u, inverse(v))) for u, v in pairwise(local_path)
    )
    natural_slots = {}
    outer_slots = {}
    for s, (ng, og) in enumerate(zip(naturals, outers), 1):
        images = {i: (h + (s - 1) * D + i,) for i in range(1, D)}
        images[D] = multiply(new_low(s - 1), inverse(new_low(s)))
        for i in range(1, D + 1):
            active[s, i] = multiply(
                outer[og], evaluate(local_active[i], images), inverse(outer[og])
            )
            suffix[s, i] = multiply(
                outer[og], evaluate(local_q[i - 1], images), natural[ng]
            )
        natural_slots[ng] = [(s, i) for i in range(1, D + 1)]
        outer_slots[og] = [(s, i) for i in SIGMA]
    nat_entries = []
    out_entries = []
    for j, i in enumerate(order, 1):
        nat_entries.extend([("high", j), *natural_slots.get(j, [])])
        out_entries.extend([("high", i), *outer_slots.get(j, [])])
    rank = {entry: i for i, entry in enumerate(nat_entries, 1)}
    new_order = tuple(rank[entry] for entry in out_entries)
    words = make_words(
        [active[entry] for entry in nat_entries],
        [suffix[entry] for entry in nat_entries],
    )
    words[0] = inverse(
        multiply(suffix[nat_entries[0]], *(active[entry] for entry in out_entries))
    )
    words = {b: evaluate(w, shear) for b, w in words.items()}
    _, _, _, next_prefixes, endpoints = read_endpoints(new_order, words)
    assert all(endpoints[g] == ((v,), (v,)) for g, v in next_nat.items())
    assert all(next_prefixes[g] == (v,) for g, v in next_out.items())
    assert (
        price(words) <= price(high) + energy + k * (2 * template_cost + 18 * D + 6) + 5
    )
    if physical:
        compile_certificate(new_order, words)
    return (new_order, words, next_nat, next_out), energy


def erase(order):
    blocks = {}
    marked = set()
    for j in range(len(order) - D + 1):
        seq = order[j : j + D]
        start = min(seq) - 1
        if tuple(v - start for v in seq) == SIGMA:
            assert not marked.intersection(seq)
            marked.update(seq)
            blocks[j] = start
    old_order = tuple(v for v in order if v not in marked)
    assert old_order == tuple(sorted(old_order))
    return tuple(
        sorted(
            (
                sum(v <= start for v in old_order),
                sum(v not in marked for v in order[:j]),
            )
            for j, start in blocks.items()
        )
    )


def main():
    multiplicity = Counter()
    trials = 0
    for dest in permutations(range(3)):
        matching = tuple((j + 1, 4 + dest[j]) for j in range(3))
        for chronology in permutations(matching):
            state = init(3)
            for u, v in chronology:
                _, _, nb, ob = state
                state, _ = renew_matching(
                    state,
                    [next(g for g, x in nb.items() if x == u)],
                    [next(g for g, x in ob.items() if x == v)],
                )
            assert erase(state[0]) == matching
            multiplicity[state[0]] += 1
            trials += 1
    assert len(multiplicity) == 6 and set(multiplicity.values()) == {6}
    state = init(7)
    expected = set()
    for left, right in [
        ([1, 4], [9, 14]),
        ([3, 5, 7], [8, 10, 12]),
        ([2, 6], [11, 13]),
    ]:
        _, _, nb, ob = state
        left_slots = sorted(g for g, v in nb.items() if v in left)
        right_slots = sorted(g for g, v in ob.items() if v in right)
        expected.update(zip(left, right))
        state, _ = renew_matching(state, left_slots, right_slots)
    assert erase(state[0]) == tuple(sorted(expected))
    print(
        f"{trials} complete histories, six different matchings, and three simultaneous cohorts recovered"
    )


if __name__ == "__main__":
    main()
