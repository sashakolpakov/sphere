"""Verify the decreasing preparation price against the native donor assembly."""

from itertools import pairwise, permutations

from verify_dual_portal_cocore_words import evaluate
from verify_dynamic_portal_packets import inverse, multiply
from verify_single_use_donor_prefixes import donor_words
from verify_stable_portal_word_shuffles import price
from verify_two_face_portal_word_certificates import compile_certificate


def check(p, cuts, native):
    n = len(p)
    epochs = [list(range(a, b)) for a, b in pairwise([0, *cuts, n])]
    spatial = []
    for epoch in epochs:
        ordered = sorted((p[t] for t in epoch), reverse=True)
        spatial.extend(2 * j for j in ordered)
        spatial.extend(2 * p[t] + 1 for t in epoch)
    order, words, donors, prefixes = donor_words(2 * n, spatial)
    by_site = dict(zip(spatial, donors, strict=True))
    by_label = dict(zip(donors, prefixes, strict=True))
    private = [by_site[2 * j + 1] for j in p]
    assert [s // 2 for s in spatial if s % 2] == list(p)
    for twisted in (False, True):
        images = {j: (j,) for j in range(1, len(order) + 1)}
        if twisted:
            for i, y in enumerate(private[1:], 1):
                images[y] = (-private[i - 1], y)
        old = [()] * n
        variable = sum(len(images[y]) for y in private)
        consumed = 0
        for epoch in epochs:
            times = sorted(epoch, key=p.__getitem__)
            endpoints = []
            last = ()
            tails = {}
            for t in times:
                j, y = p[t], private[t]
                v = by_site[2 * j]
                E = evaluate(
                    tuple(private[i] for i in epoch if i < t and p[i] < j), images
                )
                tails[j] = evaluate(
                    tuple(private[i] for i in epoch if i > t and p[i] < j), images
                )
                X = multiply(inverse(old[j]), (v,), inverse(E))
                images[v] = multiply(X, inverse(last))
                last = X
                endpoints.append(E)
                assert evaluate(by_label[v], images) == old[j]
                assert evaluate(by_label[y], images) == (v,)
            variable += sum(
                len(multiply(inverse(b), a)) for a, b in pairwise(endpoints)
            )
            variable += 2 * sum(len(old[p[t]]) for t in times) - len(old[p[times[-1]]])
            after = old.copy()
            consumed += 2 * len(epoch)
            for j in range(n):
                left = [p[t] for t in times if p[t] <= j]
                if left:
                    q = left[-1]
                    v, y = by_site[2 * q], by_site[2 * q + 1]
                    after[j] = multiply(
                        old[j], inverse(old[q]), (v,), images[y], tails[q]
                    )
                raw = tuple(donors[i] for i in range(consumed) if spatial[i] // 2 <= j)
                assert after[j] == evaluate(raw, images)
            old = after
        changed = {b: evaluate(w, images) for b, w in words.items()}
        assert price(changed) == 30 * n - 5 * len(epochs) + 5 * variable
        if native:
            compile_certificate(tuple(i + 1 for i in order), changed)


def check_arbitrary_preparation(permutation, split):
    preparatory = permutation[:split]
    genuine = permutation[split:]
    ordered = sorted(genuine)
    letters = list(range(1, len(permutation) + 1))
    images = {j: (-(j - 1), j) if j > 1 else (1,) for j in letters}
    # Mix the two subalphabets by a second shear in the reverse direction.
    shear = {j: (j, j + 1) if j < len(letters) else (j,) for j in letters}
    images = {j: evaluate(w, shear) for j, w in images.items()}
    get = lambda w: evaluate(w, images)
    prior = {}
    reservoir_charge = 0
    D = ()
    for idx in sorted(range(split), key=preparatory.__getitem__):
        g = tuple(i + 1 for i in range(idx) if preparatory[i] < preparatory[idx])
        before = D
        D = get(
            tuple(i + 1 for i in range(split) if preparatory[i] <= preparatory[idx])
        )
        assert multiply(D, inverse(before)) == get((*g, idx + 1, *inverse(g)))
        reservoir_charge += len(get(g)) + len(get((*g, idx + 1)))
    full_G = []
    for p in ordered:
        t = split + genuine.index(p)
        E = tuple(i + 1 for i in range(split, t) if permutation[i] < p)
        reservoir = tuple(i + 1 for i in range(split) if preparatory[i] < p)
        prior[p] = get(E)
        full_G.append(get((*reservoir, *E)))
    variation = sum(
        len(multiply(inverse(prior[b]), prior[a])) for a, b in pairwise(ordered)
    )
    assert variation <= 2 * sum(map(len, full_G)) + reservoir_charge


def main():
    total = compiled = comparisons = 0
    for n in range(1, 5):
        for i, p in enumerate(permutations(range(n))):
            for mask in range(1 << (n - 1)):
                native = i == 0 and mask in (0, (1 << (n - 1)) - 1)
                cuts = [j for j in range(1, n) if mask & (1 << (j - 1))]
                check(p, cuts, native)
                total += 1
                compiled += 2 * native
    for p in permutations(range(6)):
        for split in range(6):
            check_arbitrary_preparation(p, split)
            comparisons += 1
    print(
        f"Verified {total} native assemblies in two bases, {compiled} disk systems and {comparisons} mixed-basis comparisons."
    )


if __name__ == "__main__":
    main()
