"""Check the column-prefix basis and its literal matching certificate."""

from itertools import pairwise, permutations, product

from verify_dual_portal_cocore_words import evaluate
from verify_dynamic_portal_packets import inverse, multiply
from verify_final_matching_words import matching_data
from verify_stable_portal_word_shuffles import price
from verify_two_face_portal_word_certificates import compile_certificate


def check(shape, columns, compile_native):
    cells = [(t, c) for t, size in enumerate(shape) for c in range(size)]
    spatial = [(t, c) for c, rows in enumerate(columns) for t in rows]
    r = len(cells)
    destinations = tuple(r - spatial.index(cell) for cell in cells)
    h, order, words, events = matching_data(destinations, range(1, r + 1))
    label = {p: entry[-1] for p, entry in zip(cells, events, strict=True)}
    factors = {}
    increments = {}
    local = {}
    z_image = {}
    y_image = {}
    positions = [()] * (h + 1)
    old_basis = {}
    loop_cost = 0
    for (t, c), (u, v, first, second, y) in zip(cells, events, strict=True):
        before = multiply(*(factors[d] for d in range(c)))
        factor = (y,)
        increments[t, c] = multiply(factor, inverse(factors.get(c, ())))
        factors[c] = factor
        earlier = [s for s in columns[c][: columns[c].index(t)] if s < t]
        local[t, c] = multiply(
            *(increments[s, c] for s in sorted(earlier, reverse=True))
        )
        assert local[t, c] == multiply(*(z_image[s, c] for s in earlier))
        z_image[t, c] = multiply(inverse(local[t, c]), increments[t, c], local[t, c])
        pivot = evaluate(second, y_image)
        y_image[y] = multiply(inverse(pivot), z_image[t, c], pivot)
        assert evaluate(multiply(first, inverse(second)), y_image) == multiply(
            before, local[t, c]
        )
        positions[u], positions[v] = before, inverse(local[t, c])
        loop_cost += 2 * len(increments[t, c])
        # Independently write the full column as a product of original z letters.
        old_basis[y] = tuple(label[s, d] for s, d in spatial if s <= t and d == c)

    images_z = {label[p]: image for p, image in z_image.items()}
    assert all(evaluate(w, images_z) == (y,) for y, w in old_basis.items())
    assert all(evaluate(w, old_basis) == (y,) for y, w in images_z.items())

    run_count = 0
    for c, rows in enumerate(columns):
        clock = sorted(rows)
        for p, (a, b) in enumerate(pairwise(rows)):
            lo, hi = sorted((a, b))
            included = set(rows[: p + (a < b)])
            selected = [t for t in reversed(clock) if lo <= t < hi and t in included]
            transition = multiply(*(increments[t, c] for t in selected))
            if a < b:
                transition = inverse(transition)
            assert multiply(local[a, c], inverse(local[b, c])) == transition
            indices = [clock.index(t) for t in selected]
            runs = len(indices) - sum(i == j + 1 for i, j in pairwise(indices))
            assert len(transition) == 2 * runs - (clock[0] in selected)
            run_count += runs

    total = multiply(*(factors[c] for c in range(len(columns))))
    assert evaluate(tuple(label.values()), y_image) == total
    energy = (
        len(total)
        + loop_cost
        + 2 * sum(len(multiply(inverse(a), b)) for a, b in pairwise(positions))
    )
    images = {i: multiply((i,), inverse(positions[i])) for i in range(1, h + 1)}
    rebased = {b: evaluate(w, images | y_image) for b, w in words.items()}
    assert price(rebased) == 4 * h - 1 + 8 * r + energy
    assert energy <= 8 * r + 3 * len(columns) + 4 * run_count
    if compile_native:
        compile_certificate(order, rebased)
    if len(columns) == 1:
        # A nontrivial triangular automorphism independently tests the arbitrary-basis identity.
        basis = {
            h + i: (h + i, h + i - 1) if i > 1 else (h + i,) for i in range(1, r + 1)
        }
        all_images = {**{j: (j,) for j in range(1, h + 1)}, **basis}
        transformed = {b: evaluate(w, all_images) for b, w in rebased.items()}
        rows = columns[0]
        charge = lambda w: len(evaluate(w, basis))
        exact = charge(total) + 2 * charge(local[rows[-1], 0])
        exact += 2 * sum(charge(e) for e in increments.values())
        exact += 2 * sum(
            charge(multiply(local[a, 0], inverse(local[b, 0])))
            for a, b in pairwise(rows)
        )
        assert price(transformed) == 4 * h - 1 + 8 * r + exact
    return destinations


def main():
    checks = compiled = 0
    for shape in ((1, 1, 1, 1, 1), (2, 2, 2), (3, 1, 3, 2), (1, 3, 2, 2)):
        choices = [
            tuple(permutations(t for t, size in enumerate(shape) if c < size))
            for c in range(max(shape))
        ]
        seen = set()
        for index, columns in enumerate(product(*choices)):
            native = index < 2
            dest = check(shape, columns, native)
            assert dest not in seen
            seen.add(dest)
            checks += 1
            compiled += native
    print(
        f"Verified {checks} distinct-orders-within-shape certificates and {compiled} native disk systems."
    )


if __name__ == "__main__":
    main()
