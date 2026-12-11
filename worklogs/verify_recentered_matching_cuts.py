"""Replay matched writes after conjugating the new letter at its outer site."""

from itertools import permutations

import networkx as nx
from verify_dual_portal_cocore_words import evaluate
from verify_dynamic_portal_packets import multiply
from verify_matching_cut_construction import add, capacities, from_words
from verify_portal_anchor_cut_renewal import cut_capacity, isolating_shore
from verify_stable_portal_word_shuffles import price
from verify_two_bank_anchor_renewal import init, read_endpoints
from verify_two_face_portal_word_certificates import compile_certificate


def recentered_play(destinations, schedule, *, minimum=True):
    r = len(schedule)
    order, words, natural, outer = init(r)
    h = len(order)
    core = nx.Graph()
    for j in range(h):
        add(core, -j, -j - 1)
    for u in schedule:
        v = r + destinations[u - 1]
        new = len(order) + 1
        ng = next(i for i, a in natural.items() if a == u)
        og = next(i for i, a in outer.items() if a == v)
        natural = {i + (i > ng): a for i, a in natural.items() if a != u}
        outer = {i + (i > og): a for i, a in outer.items() if a != v}
        zero = (
            {0}
            | {-a for a in natural.values() if a < u}
            | {-a for a in outer.values() if a < v}
        )
        one = {-a for a in natural.values() if a > u} | {
            -a for a in outer.values() if a > v
        }
        add(core, -u, -v)
        shore = isolating_shore(core, one, zero) if minimum else one
        cost = cut_capacity(core, shore)
        incident = 0
        updated = nx.Graph()
        for a, b, weight in core.edges.data("capacity"):
            if (a in shore) == (b in shore):
                add(updated, a, b, weight)
            else:
                incident += weight * (-v in (a, b))
                add(updated, a, -v, weight)
                add(updated, b, -v, weight)
        core = updated

        before = price(words)
        active = [words[2 * i - 1] for i in range(1, new)]
        neutral = [words[2 * i] for i in range(1, new)]
        active.insert(ng, (v, -new, -v))
        neutral[ng - 1 : ng] = [(u, -v), (v, -u)]
        mixed = {2 * i - 1: w for i, w in enumerate(active, 1)}
        mixed.update({2 * i: w for i, w in enumerate(neutral, 1)})
        mixed[0] = (h, new)
        shear = {
            i: multiply((i,), (-new,) if -i in shore else ()) for i in range(1, new)
        }
        shear[new] = (new,)
        center = {i: (i,) for i in range(1, new)}
        center[new] = (-v, new, v)
        words = {b: evaluate(evaluate(w, shear), center) for b, w in mixed.items()}
        assert price(words) == before + 6 + 6 * cost - 4 * incident
        ids = [i + (i > ng) for i in order]
        order = (*ids[:og], ng + 1, *ids[og:])
        _, _, _, op, np = read_endpoints(order, words)
        assert all(op[g] == (a,) for g, a in outer.items())
        assert all(np[g] == ((a,), (a,)) for g, a in natural.items())
        actual = from_words(words, h, new)
        for j in actual:
            if abs(j) > h:
                assert set(actual[j]) <= {0}
        actual.remove_nodes_from([j for j in actual if abs(j) > h])
        assert capacities(actual) == capacities(core)
    compile_certificate(order, words)


def main():
    for pi in permutations((1, 2, 3)):
        for schedule in permutations((1, 2, 3)):
            recentered_play(pi, schedule)
    for minimum in False, True:
        recentered_play((5, 2, 6, 3, 1, 4), (2, 5, 4, 6, 3, 1), minimum=minimum)
    print(
        "38 complete plays checked, including exact word costs, fixed cores, retained slots and sphere certificates"
    )


if __name__ == "__main__":
    main()
