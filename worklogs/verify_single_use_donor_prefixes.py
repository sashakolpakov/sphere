"""Check the exact donor-prefix price against the native two-bank assembly."""

from itertools import permutations

from verify_dual_portal_cocore_words import evaluate
from verify_dynamic_portal_packets import inverse, multiply
from verify_stable_portal_word_shuffles import make_words, price
from verify_two_bank_portal_cohorts import assemble
from verify_two_face_portal_word_certificates import compile_certificate


def donor_words(n, selections):
    active = [(i,) for i in range(1, 2 * n + 1)]
    suffix = [()] * len(active)
    order = list(range(len(active)))
    donors, prefixes = [], []
    for t, selected in enumerate(selections):
        y = 2 * n + 2 * t + 1
        slot = active.index((2 * selected + 1,)) + 1
        before = tuple(
            d for d, p in zip(donors, selections[:t], strict=True) if p < selected
        )
        prefixes.append(before)
        donors.append(y)
        natural_slots = [int(i >= slot) for i in range(len(active))]
        _, outer, (active, suffix) = assemble(
            ([(y,), (y + 1,)], [(), ()]),
            (0, 1),
            (active, suffix),
            order,
            natural_slots,
            [0] * len(active),
            {i: () for i in range(1, y)},
        )
        order = [i - 1 for i in outer]
    words = make_words(active, suffix)
    words[0] = multiply(
        inverse(multiply(*(active[i] for i in order))), inverse(suffix[0])
    )
    assert suffix[0] == ()
    return order, words, donors, prefixes


def check(n, selections, physical):
    order, words, donors, prefixes = donor_words(n, selections)
    images = {i: (i,) for i in range(1, len(order) + 1)}
    for twisted in (False, True):
        if twisted:
            for i, y in enumerate(donors):
                images[y] = multiply(inverse(tuple(donors[:i])), (y,))
        changed = {b: evaluate(w, images) for b, w in words.items()}
        cost = 6 * n + 3 * len(donors)
        for g, y in zip(prefixes, donors, strict=True):
            cost += (
                4 * len(images[y])
                + len(evaluate(g, images))
                + len(evaluate((*g, y), images))
            )
        assert price(changed) == cost
        if physical:
            compile_certificate([i + 1 for i in order], changed)


if __name__ == "__main__":
    count = 0
    for n in range(1, 6):
        for k in range(1, n + 1):
            for j, seq in enumerate(permutations(range(n), k)):
                check(n, seq, n <= 3 and j == 0)
                count += 1
    print(
        f"{count} native assemblies checked in two bases, with 12 sphere disk systems compiled"
    )
