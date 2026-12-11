"""Compare row-value innovations and the native bands, including repeated writes."""

from itertools import product

from verify_dual_portal_cocore_words import evaluate
from verify_dynamic_portal_packets import inverse, multiply
from verify_single_use_donor_prefixes import donor_words
from verify_stable_portal_word_shuffles import price
from verify_two_face_portal_word_certificates import compile_certificate


def check(rows, physical):
    n = len(rows)
    sorted_events = sorted(range(n), key=lambda t: (rows[t], -t))
    ranks = {t: j for j, t in enumerate(sorted_events)}
    permutation = [ranks[t] for t in range(n)]
    order, bands, donors, _ = donor_words(n, permutation)
    for mixed in (False, True):
        newest, before, changes, innovations = {}, [], [], []
        for t, row in enumerate(rows):
            fresh = (t + 1,)
            if mixed and t:
                fresh = (t, t + 1, -t)
            prefix = multiply(*(newest[h] for h in sorted(newest) if h < row))
            previous = newest.get(row, ())
            delta = multiply(fresh, inverse(previous))
            y = multiply(prefix, delta, inverse(prefix))
            earlier = [innovations[s] for s in reversed(range(t)) if rows[s] < row]
            assert prefix == multiply(*earlier)
            assert fresh == multiply(inverse(prefix), y, prefix, previous)
            newest[row] = fresh
            before.append(prefix)
            changes.append(delta)
            innovations.append(y)
        images = {j: (j,) for j in range(1, len(order) + 1)}
        for d, word in zip(donors, innovations, strict=True):
            images[d] = tuple(
                donors[abs(a) - 1] * (1 if a > 0 else -1) for a in reversed(word)
            )
        transformed = {j: evaluate(w, images) for j, w in bands.items()}
        native_cost = price(transformed)
        assert native_cost == 9 * n + sum(
            4 * len(y) + len(k) + len(multiply(k, delta))
            for y, k, delta in zip(innovations, before, changes, strict=True)
        )
        prefix_cost = sum(map(len, before))
        variation = sum(map(len, changes))
        assert prefix_cost + variation <= 2 * (native_cost - 9 * n)
        assert native_cost <= 9 * n + 10 * prefix_cost + 5 * variation
        if physical:
            compile_certificate([i + 1 for i in order], transformed)


if __name__ == "__main__":
    cases = native = 0
    for n in range(1, 6):
        for rows in product(range(3), repeat=n):
            physical = rows == tuple(i % 3 for i in range(n))
            check(rows, physical)
            cases += 1
            native += 2 * physical
    print(
        f"{cases} row schedules checked in two bases, {native} native disk compilations"
    )
