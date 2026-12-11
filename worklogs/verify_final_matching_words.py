"""Check final unsheared matching words against successive two-bank insertions.

Run with PYTHONPATH=/tmp/tetra-regina-runtime python3 -B worklogs/verify_final_matching_words.py
"""

from itertools import permutations

from verify_dual_portal_cocore_words import evaluate
from verify_dynamic_portal_packets import inverse, multiply
from verify_stable_portal_word_shuffles import make_words
from verify_two_bank_portal_cohorts import assemble
from verify_two_face_portal_word_certificates import compile_certificate


def matching_data(destinations, schedule):
    """Return H, outer order, physical band words, and chronological (u,v,U,V,y).

    destinations[u-1] and each entry of schedule are one-based within their
    respective banks. The returned v is the absolute outer slot. U and V are
    tuples of positive private letters in their original insertion order.
    """
    destinations, schedule = tuple(destinations), tuple(schedule)
    r = len(destinations)
    sites = list(range(1, r + 1))
    if sorted(destinations) != sites or sorted(schedule) != sites:
        raise ValueError(
            "destinations and schedule must be permutations of 1 through r"
        )
    h = 2 * r + 2
    active = {j: (j - 1, -j) if j > 1 else (-1,) for j in range(1, h + 1)}
    neutral = {}
    natural_at, outer_at = {}, {}
    events = []
    for time, u in enumerate(schedule, 1):
        v, y = r + destinations[u - 1], h + time
        U = tuple(old_y for old_u, _, _, _, old_y in events if old_u < u)
        V = tuple(old_y for _, old_v, _, _, old_y in events if old_v < v)
        p = (v, *V)
        active[y] = multiply(p, (-y,), inverse(p))
        neutral[u] = multiply((u, *U), inverse(p))
        neutral[y] = inverse(neutral[u])
        natural_at[u], outer_at[v] = y, y
        events.append((u, v, U, V, y))

    def entries(inserted):
        result = []
        for j in range(1, h + 1):
            result.append(j)
            if j in inserted:
                result.append(inserted[j])
        return result

    natural = entries(natural_at)
    number = {entry: i for i, entry in enumerate(natural, 1)}
    order = tuple(number[entry] for entry in entries(outer_at))
    words = {0: tuple(range(h, h + r + 1))}
    for entry, i in number.items():
        words[2 * i - 1] = active[entry]
        words[2 * i] = neutral.get(entry, ())
    return h, order, words, events


def successive_insertions(h, events):
    """Independently use the general cohort assembler in its unaltered basis."""
    active = [(j - 1, -j) if j > 1 else (-1,) for j in range(1, h + 1)]
    suffix = [()] * h
    order = tuple(range(1, h + 1))
    used_natural, used_outer = [], []
    for u, v, _, _, y in events:
        ng = u + sum(old < u for old in used_natural)
        og = v + sum(old < v for old in used_outer)
        _, order, (active, suffix) = assemble(
            (active, suffix),
            tuple(i - 1 for i in order),
            ([(-y,)], [()]),
            (0,),
            (ng,),
            (og,),
            {y: ()},
        )
        used_natural.append(u)
        used_outer.append(v)
    words = make_words(active, suffix)
    outer_product = multiply(*(active[i - 1] for i in order))
    words[0] = multiply(inverse(outer_product), inverse(suffix[0]))
    return order, words


def check_prefix_basis(h, order, words, events):
    # y_j -> z_{j-1}^-1 z_j has inverse z_j -> y_1 ... y_j.
    change = {j: (j,) for j in range(1, h + 1)}
    undo = change.copy()
    for time, (_, _, _, _, y) in enumerate(events, 1):
        change[y] = (-(y - 1), y) if time > 1 else (y,)
        undo[y] = tuple(range(h + 1, y + 1))
    rebased = {b: evaluate(w, change) for b, w in words.items()}
    assert {b: evaluate(w, undo) for b, w in rebased.items()} == words
    assert rebased[0] == ((h, events[-1][-1]) if events else (h,))
    compile_certificate(order, rebased)


def check_outer_basis(h, order, words, events):
    # With z_t = V_t y_t V_t^-1, every previous outer subprefix reads in
    # decreasing spatial order. If a new v lies below the queried threshold,
    # that subprefix ends in V_t. Appending y_t inserts z_t just before V_t.
    change = {j: (j,) for j in range(1, h + 1)}
    for _, _, _, V, y in events:
        pivot = evaluate(V, change)
        change[y] = multiply(inverse(pivot), (y,), pivot)
    for time in range(len(events) + 1):
        past = events[:time]
        for threshold in range(1, h + 1):
            filtered = [e for e in past if e[1] < threshold]
            observed = evaluate(tuple(e[-1] for e in filtered), change)
            spatial = sorted(filtered, key=lambda e: e[1], reverse=True)
            assert observed == tuple(e[-1] for e in spatial)
    rebased = {b: evaluate(w, change) for b, w in words.items()}
    for u, v, _, _, y in events:
        # Old u has natural rank 2u-1 and its newly inserted successor rank 2u.
        assert rebased[4 * u - 1] == (v, -y, -v)
    compile_certificate(order, rebased)


def main():
    sites = (1, 2, 3)
    distinct_orders = set()
    cases = 0
    for destinations in permutations(sites):
        orders = set()
        for schedule in permutations(sites):
            h, order, words, events = matching_data(destinations, schedule)
            assert successive_insertions(h, events) == (order, words)
            compile_certificate(order, words)
            check_prefix_basis(h, order, words, events)
            check_outer_basis(h, order, words, events)
            orders.add(order)
            cases += 1
        assert len(orders) == 1
        distinct_orders.update(orders)
    assert len(distinct_orders) == 6
    print(
        f"{cases} closed formulas agree with successive insertions; "
        f"all {cases} original and {2 * cases} rebased final disk systems compiled"
    )


if __name__ == "__main__":
    main()
