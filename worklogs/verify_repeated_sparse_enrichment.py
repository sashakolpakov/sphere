"""Compare repeated private-block updates and their skeletons to the cohort compiler."""

from bisect import bisect_left
from itertools import product

from verify_dual_portal_cocore_words import evaluate
from verify_dynamic_portal_packets import inverse, multiply
from verify_stable_portal_word_shuffles import child, make_words, price
from verify_two_bank_portal_cohorts import assemble
from verify_two_face_portal_word_certificates import compile_certificate


def physical(active, suffix, outer):
    words = make_words(active, suffix)
    words[0] = inverse(multiply(suffix[0], *(active[i] for i in outer)))
    return words


def relative_order(natural, outer):
    positions = {entry: i for i, entry in enumerate(natural)}
    return tuple(positions[entry] for entry in outer)


def interpose(seq, gaps, new_entries):
    by_gap = dict(zip(gaps, new_entries, strict=True))
    result = []
    for i, entry in enumerate(seq, 1):
        result.append(entry)
        if i in by_gap:
            result.append(by_gap[i])
    return result


def increasing_active(offset, h):
    return [(offset + j - 1, -offset - j) if j > 1 else (-offset - 1,)
            for j in range(1, h + 1)]


def check_repeated(g, rounds):
    sigma = (2, 4, 1, 3)
    d = len(sigma)
    core_rank = g * d
    active, suffix, natural, outer = [], [], [], []
    original = {}
    for b in range(g):
        a, q, _ = child(sigma, b * d, twist=(b % 2 == 0))
        active.extend(a)
        suffix.extend(q)
        block = list(range(b * d + 1, (b + 1) * d + 1))
        natural.extend(block)
        outer.extend(block[i - 1] for i in sigma)
        original.update({entry: (a[i], q[i]) for i, entry in enumerate(block)})
    transports = [()] * g
    sk_a, sk_q = [], []

    def project(word):
        return multiply(tuple((1 if w > 0 else -1) * (abs(w) - core_rank)
                              for w in word if abs(w) > core_rank))

    for natural_boundaries, outer_boundaries in rounds:
        previous_size = len(natural)
        sk_count = previous_size - core_rank
        h = len(natural_boundaries)
        added = list(range(previous_size + 1, previous_size + h + 1))
        ng = [natural.index(b * d) + 1 for b in natural_boundaries]
        og = [outer.index((b - 1) * d + sigma[-1]) + 1 for b in outer_boundaries]
        ns = [bisect_left(ng, p) for p in range(1, previous_size + 1)]
        os = [bisect_left(og, p) for p in range(1, previous_size + 1)]
        mu = [ns[natural.index(b * d + 1)] for b in range(g)]
        nu = [os[outer.index(b * d + sigma[0])] for b in range(g)]

        def prefix(j):
            return (previous_size + j,) if j else ()

        # Nonconstant pivots on the old high factor exercise the transport
        # substitution independently of the literal block cancellation.
        pivots = {i: prefix(nu[(i - 1) // d]) for i in range(1, core_rank + 1)}
        pivots.update({i: prefix(i % (h + 1)) for i in range(core_rank + 1, previous_size + 1)})
        images = {i: multiply(inverse(p), (i,), p) for i, p in pivots.items()}
        transports = [multiply(prefix(v), evaluate(old, images), inverse(prefix(u)))
                      for u, v, old in zip(mu, nu, transports)]
        high = increasing_active(previous_size, h), [()] * h
        _, encoded, (active, suffix) = assemble(
            high, tuple(range(h)), (active, suffix), relative_order(natural, outer),
            ns, os, pivots,
        )
        sk_natural = [e for e in natural if e > core_rank]
        sk_outer = [e for e in outer if e > core_rank]
        if sk_count:
            sk_high = increasing_active(sk_count, h), [()] * h
            _, sk_encoded, (sk_a, sk_q) = assemble(
                sk_high, tuple(range(h)), (sk_a, sk_q), relative_order(sk_natural, sk_outer),
                [ns[i] for i, e in enumerate(natural) if e > core_rank],
                [os[i] for i, e in enumerate(outer) if e > core_rank],
                {i - core_rank: project(pivots[i]) for i in sk_natural},
            )
        else:
            sk_a, sk_q = increasing_active(0, h), [()] * h
            sk_encoded = tuple(range(1, h + 1))
        natural = interpose(natural, ng, added)
        outer = interpose(outer, og, added)
        sk_natural = [e for e in natural if e > core_rank]
        sk_outer = [e for e in outer if e > core_rank]
        assert encoded == tuple(i + 1 for i in relative_order(natural, outer))
        assert sk_encoded == tuple(i + 1 for i in relative_order(sk_natural, sk_outer))
        for i, entry in enumerate(natural):
            if entry in original:
                b = (entry - 1) // d
                a, q = original[entry]
                assert active[i] == a and suffix[i] == multiply(q, transports[b])
        assert [project(w) for i, w in enumerate(active) if natural[i] > core_rank] == sk_a
        assert [project(w) for i, w in enumerate(suffix) if natural[i] > core_rank] == sk_q
        full_words = physical(active, suffix, relative_order(natural, outer))
        sk_words = physical(sk_a, sk_q, relative_order(sk_natural, sk_outer))
        # Delete each vanished active and telescope the physical neutrals to
        # the next surviving entry; the initial run merges with the baseline.
        fused = {0: project(full_words[0])}
        survivors = 0
        for i, entry in enumerate(natural, 1):
            if entry > core_rank:
                survivors += 1
                fused[2 * survivors - 1] = project(full_words[2 * i - 1])
                fused[2 * survivors] = ()
            else:
                assert not project(full_words[2 * i - 1])
            j = 2 * survivors
            fused[j] = multiply(fused[j], project(full_words[2 * i]))
        assert fused == sk_words and price(sk_words) <= price(full_words)


def check_bins(colours, m, *, physical_check=False):
    last = [0] * m
    active, suffix = [], []
    for i, b in enumerate(colours, 1):
        active.append((-last[b], i) if last[b] else (i,))
        suffix.append(tuple(x for x in last[b + 1:] if x))
        last[b] = i
    for t, (b, c) in enumerate(zip(colours, colours[1:]), 1):
        step = multiply(suffix[t - 1], inverse(suffix[t]))
        previous = [0] * m
        for i, colour in enumerate(colours[:t - 1], 1):
            previous[colour] = i
        if b < c:
            assert step == tuple(x for x in previous[b + 1:c + 1] if x)
        elif b > c:
            previous[b] = t
            assert step == inverse(tuple(x for x in previous[c + 1:b + 1] if x))
        else:
            assert not step
    outer = sorted(range(len(colours)), key=colours.__getitem__)
    natural_product = multiply(*(multiply(inverse(q), a, q) for a, q in zip(active, suffix)))
    assert natural_product == multiply(*(active[i] for i in outer)) == tuple(x for x in last if x)
    if physical_check:
        compile_certificate(tuple(i + 1 for i in outer), physical(active, suffix, outer))
    # Add permanent, naturally initial marker blocks whose many descents
    # prevent occurrence inside a data-only subsequence.
    d = 2 * (m + 1)
    marker = tuple(d + 1 - i for i in [*range(2, d + 1, 2), *range(1, d, 2)])
    offset = d * (m - 1)
    marked = []
    for b in range(m):
        marked.extend(offset + i + 1 for i in outer if colours[i] == b)
        if b < m - 1:
            marked.extend(b * d + i for i in marker)
    decoded = [-1] * len(colours)
    p = b = 0
    while p < len(marked):
        segment = marked[p:p + d]
        shift = min(segment) - 1
        if tuple(i - shift for i in segment) == marker:
            b += 1
            p += d
        else:
            decoded[marked[p] - offset - 1] = b
            p += 1
    assert tuple(decoded) == colours and b == m - 1


def main():
    check_repeated(5, [((1, 4), (2, 3)), ((2,), (1,)), ((1, 3), (3, 4)), ((4,), (2,))])
    check_repeated(6, [((2,), (5,)), ((1, 3, 5), (2, 3, 4)), ((1, 4), (4, 5))])
    cases = compiled = 0
    for colours in product(range(3), repeat=6):
        check_bins(colours, 3, physical_check=cases % 20 == 0)
        compiled += cases % 20 == 0
        cases += 1
    print(f"7 sparse rounds compiled; full private factors and projected skeleton words agree; "
          f"{cases} bin words checked, including {compiled} physical certificates")


if __name__ == "__main__":
    main()
