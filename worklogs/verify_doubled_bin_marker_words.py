"""Compare defect transport with the original doubled stable-bin sphere certificate."""

from itertools import pairwise, product

from verify_dual_portal_cocore_words import evaluate
from verify_dynamic_portal_packets import inverse, multiply
from verify_repeated_sparse_enrichment import physical
from verify_stable_portal_word_shuffles import price
from verify_two_face_portal_word_certificates import compile_certificate


def check(bins, m, compile_native):
    r = len(bins)
    doubled = [b for b in bins for _ in range(2)]
    order = sorted(range(2 * r), key=doubled.__getitem__)
    assert [i // 2 for i in order if i % 2 == 0] == sorted(
        range(r), key=bins.__getitem__
    )
    last = [0] * (m + 1)
    raw_active, raw_suffix = [], []
    for i, b in enumerate(doubled, 1):
        raw_active.append((-last[b], i) if last[b] else (i,))
        raw_suffix.append(tuple(v for v in last[b + 1 :] if v))
        last[b] = i
    raw = physical(raw_active, raw_suffix, order)

    live = [()] * (m + 1)
    potentials = [()] * (m + 1)
    basis, undo = {}, {}
    actives, turns, deltas = [], [], []

    def write(b, active):
        new = len(basis) + 1
        word = multiply(live[b], active)
        assert word[-1] == new and all(abs(v) < new for v in word[:-1])
        undo[new] = multiply(evaluate(inverse(word[:-1]), undo), (new,))
        basis[new] = live[b] = word
        actives.append(active)

    def verify_live(b, defect):
        total = multiply(potentials[b], defect, inverse(potentials[b]))
        for i in range(1, m + 1):
            assert live[i] == multiply(
                inverse(potentials[i - 1]), total if i == b else (), potentials[i]
            )
        assert multiply(*live) == total

    write(bins[0], (1,))
    verify_live(bins[0], (1,))
    for t, (a, b) in enumerate(pairwise(bins), 1):
        f, next_data = 2 * t, 2 * t + 1
        delta = multiply(inverse(potentials[a]), potentials[b])
        deltas.append(delta)
        write(a, (-(2 * t - 1), f))
        turn = delta
        marker_defect = (f,)
        if a != b:
            signed = f if a < b else -f
            change = multiply(potentials[a], (signed,), inverse(potentials[a]))
            for i in range(min(a, b), max(a, b)):
                potentials[i] = multiply(change, potentials[i])
            if a > b:
                turn = multiply((-f,), delta)
            intermediate_total = change if a < b else inverse(change)
            marker_defect = multiply(
                inverse(potentials[b]), intermediate_total, potentials[b]
            )
        verify_live(b, marker_defect)
        write(b, multiply(inverse(delta), (-f,), delta, (next_data,)))
        verify_live(b, (next_data,))
        turns.append(turn)
    write(bins[-1], (-(2 * r - 1), 2 * r))
    verify_live(bins[-1], (2 * r,))
    end = potentials[bins[-1]]
    assert end == multiply(*turns)
    assert all(evaluate(w, undo) == (i,) for i, w in basis.items())
    assert all(evaluate(w, basis) == (i,) for i, w in undo.items())
    words = {b: evaluate(w, basis) for b, w in raw.items()}
    expected_neutral = [v for step in turns for v in ((), step)] + [(), inverse(end)]
    assert [words[2 * i] for i in range(1, 2 * r + 1)] == expected_neutral
    assert [words[2 * i - 1] for i in range(1, 2 * r + 1)] == actives
    assert words[0] == multiply(end, (-2 * r,), inverse(end))
    falls = sum(a > b for a, b in pairwise(bins))
    distance = sum(map(len, deltas))
    jumps = list(pairwise(bins))
    for t, ((a, b), delta) in enumerate(zip(jumps, deltas, strict=True)):
        for s, (x, y) in enumerate(jumps[:t], 1):
            lo, hi = sorted((x, y))
            exponent = delta.count(2 * s) - delta.count(-2 * s)
            assert exponent == ((x < y) - (x > y)) * ((lo <= b < hi) - (lo <= a < hi))
    assert price(words) == 8 * r - 1 + 5 * distance + falls + 3 * len(end)
    assert len(end) <= distance + falls
    # Retain all data letters and the last marker. Mix the other markers.
    images = {
        i: (i, i - 2) if i % 2 == 0 and 2 < i < 2 * r else (i,)
        for i in range(1, 2 * r + 1)
    }
    rebased = {b: evaluate(w, images) for b, w in words.items()}
    relative = 4 * r + 3 + len(evaluate(end, images)) * 3
    for t, (delta, turn) in enumerate(zip(deltas, turns, strict=True), 1):
        f = 2 * t
        relative += 2 * (
            len(images[f])
            + len(evaluate(multiply(inverse(delta), (f,), delta), images))
        )
        relative += len(evaluate(turn, images))
    assert price(rebased) == relative
    if compile_native:
        compile_certificate(tuple(i + 1 for i in order), rebased)


def main():
    checked = compiled = 0
    for r in range(1, 6):
        for bins in product(range(1, 4), repeat=r):
            native = bins in {(1,) * r, (3,) * r, (1, 3, 2, 1, 3), (3, 1, 1, 3, 2)}
            check(bins, 3, native)
            checked += 1
            compiled += native
    print(
        f"Verified {checked} doubled bin words, two-sided basis inverses, and {compiled} native disk systems."
    )


if __name__ == "__main__":
    main()
