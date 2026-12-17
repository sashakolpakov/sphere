"""Check the signed four-return presentation on mirror-ordered stations."""

import argparse
from collections import Counter
from itertools import permutations, product
from math import comb
from random import Random


def cycles(p):
    seen = set()
    result = []
    for i in range(len(p)):
        if i in seen:
            continue
        word = []
        while i not in seen:
            seen.add(i)
            word.append(i)
            i = p[i]
        result.append(word)
    return result


def inverse(p):
    result = [0] * len(p)
    for i, j in enumerate(p):
        result[j] = i
    return result


def compose(p, q):
    return [p[j] for j in q]


def binary_rank(rows):
    pivots = {}
    for row in rows:
        while row:
            k = row.bit_length()
            if k not in pivots:
                pivots[k] = row
                break
            row ^= pivots[k]
    return len(pivots)


def parity_row(word):
    row = 0
    for letter in word:
        row ^= 1 << (abs(letter) - 1)
    return row


def canonical_word(word):
    """Free and cyclic reduction, up to cyclic shift and inversion."""
    reduced = []
    for x in word:
        if reduced and reduced[-1] == -x:
            reduced.pop()
        else:
            reduced.append(x)
    while len(reduced) > 1 and reduced[0] == -reduced[-1]:
        reduced = reduced[1:-1]
    if not reduced:
        return ()
    opposite = [-x for x in reversed(reduced)]
    return min(tuple(w[j:] + w[:j]) for w in (reduced, opposite) for j in range(len(w)))


def singletons_prove_trivial(words, h):
    known = set()
    while len(known) < h:
        new = set()
        for word in words:
            reduced = canonical_word([x for x in word if abs(x) not in known])
            if len(reduced) == 1:
                new.add(abs(reduced[0]))
        if not new:
            return False
        known.update(new)
    return True


def orbit_count(n, joins):
    parent = list(range(n))

    def root(x):
        while x != parent[x]:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    for a, b in joins:
        parent[root(a)] = root(b)
    return len({root(x) for x in range(n)})


def slot_data(h):
    order = [(0, i, u) for i in range(h) for u in (0, 1)]
    order += [(1, i, u) for i in reversed(range(h)) for u in (1, 0)]
    where = {entry: j for j, entry in enumerate(order)}
    k = list(range(1, 4 * h)) + [0]
    adjacent = [where[side, i, 1-u] for side, i, u in order]
    return order, where, k, adjacent


def build_input(tau, flips, order, where):
    n = len(order)
    sigma = [-1] * n
    selector = list(range(n))
    height = [0] * n
    backward = inverse(tau)
    for i, j in enumerate(tau):
        for u in (0, 1):
            a, b = where[0, i, u], where[1, j, u ^ flips[i]]
            sigma[a], sigma[b] = b, a
            height[a], height[b] = i+1, -i-1
        a, b = where[0, i, 0], where[1, i, flips[backward[i]]]
        selector[a], selector[b] = b, a
    return sigma, selector, height


def signed_words(circuit_list, height):
    return [[height[i] for i in word] for word in circuit_list]


def verify_two_base_rows(sigma, adjacent, height, h):
    joins = []
    for perm in (sigma, compose(adjacent, sigma)):
        for word in cycles(perm):
            assert len(word) == 2
            a, b = word
            assert height[a] == -height[b]
            joins.append((a, b))
    # The opposite-value identifications have exactly the h proposed components.
    assert orbit_count(len(height), joins) == h


def is_noncrossing(p):
    n = len(p)
    circle = list(range(1, n)) + [0]
    return len(cycles(p)) + len(cycles(compose(inverse(p), circle))) == n+1


def inversion_data(tau, visible):
    image = [tau[i] for i in visible]
    ordered = {x: i+1 for i, x in enumerate(sorted(image))}
    alpha = [0] + [ordered[x] for x in image]
    s = len(image)
    h = list(range(1, s+1)) + [0]
    commutator = compose(inverse(h), compose(inverse(alpha), compose(h, alpha)))
    rows = [sum(1 << j for j, y in enumerate(image) if (i-j)*(x-y) < 0)
            for i, x in enumerate(image)]
    rank = binary_rank(rows)
    assert rank == s+1-len(cycles(commutator))
    return rank


def local_pages(h, where):
    orders = [p for p in permutations(range(4)) if is_noncrossing(p)]
    assert len(orders) == 14
    sites = [[where[0, i, 0], where[0, i, 1], where[1, i, 1], where[1, i, 0]] for i in range(h)]
    for choices in product(orders, repeat=h):
        page = list(range(4*h))
        for names, choice in zip(sites, choices):
            for j, dest in enumerate(choice):
                page[names[j]] = names[dest]
        yield page


def random_noncrossing(n, rng):
    # Deleting an edge of the current cycle tree keeps a geodesic to the identity.
    page = list(range(1, n)) + [0]
    for _ in range(rng.randrange(n)):
        words = [w for w in cycles(page) if len(w) > 1]
        a, b = rng.sample(rng.choice(words), 2)
        page[a], page[b] = page[b], page[a]
    assert is_noncrossing(page)
    return page


def check_size(h, local_limit):
    order, where, k, adjacent = slot_data(h)
    pages = list(local_pages(h, where)) if h <= local_limit else []
    for page in pages:
        assert is_noncrossing(page)
    successful = 0
    local_tests = 0
    for tau in permutations(range(h)):
        tau_words = [[j+1 for j in w] for w in cycles(tau)]
        for flips in product((0, 1), repeat=h):
            visible = [i for i in range(h) if not flips[i]]
            sigma, selector, height = build_input(tau, flips, order, where)
            verify_two_base_rows(sigma, adjacent, height, h)
            assert is_noncrossing(selector)
            k_words = signed_words(cycles(compose(k, sigma)), height)
            selector_words = signed_words(cycles(compose(selector, sigma)), height)
            # Each reference cycle is present literally up to internal free reduction.
            cap_counts = Counter(canonical_word(w) for w in selector_words)
            assert not (Counter(canonical_word(w) for w in tau_words) - cap_counts)
            rk = inversion_data(tau, visible)
            omitted = [sum(flips[j] for j in c) for c in cycles(tau)]
            expected = rk == 0 and max(omitted) <= 1
            k_rows = [parity_row(w) for w in k_words]
            assert len(k_words) == 2*len(visible)+1-rk
            assert binary_rank(k_rows) == len(visible)-rk
            selector_rank = binary_rank(k_rows + [parity_row(w) for w in selector_words])
            assert (selector_rank == h) == expected, (h, tau, flips, selector_rank)
            if expected:
                assert singletons_prove_trivial(k_words + selector_words, h)
                successful += 1
            tau_rows = [parity_row(w) for w in tau_words]
            possible = False
            for page in pages:
                words = signed_words(cycles(compose(page, sigma)), height)
                rows = [parity_row(w) for w in words]
                # Check those walks as directed words before abelianizing.
                for word in words:
                    directed = [(x-1, tau[x-1]) if x > 0 else (tau[-x-1], -x-1) for x in word]
                    assert all(end == directed[(j+1) % len(word)][0] for j, (_, end) in enumerate(directed))
                assert all(row == 0 or row in tau_rows for row in rows)
                possible |= binary_rank(k_rows + rows) == h
                local_tests += 1
            if pages:
                assert possible == expected
    assert successful == comb(2*h, h)
    print(f'h={h}: {successful} selector successes, {local_tests} individual local pages checked')


def check_nonlocal(samples, rng):
    passing = tight = 0
    for _ in range(samples):
        h = rng.randint(2, 10)
        order, where, k, _ = slot_data(h)
        tau = rng.sample(range(h), h)
        flips = [rng.randrange(2) for _ in range(h)]
        sigma, selector, height = build_input(tau, flips, order, where)
        page = random_noncrossing(4*h, rng)
        if rng.randrange(4) == 0:
            # Retain a random subset of the selector's short registered arcs.
            for a, b in enumerate(selector):
                if a < b and rng.randrange(2):
                    page[a], page[b] = page[b], page[a]
            # The rank-damage test permits any permutation, including these hybrids.
        joins = [(order[i][1], order[j][1]) for i, j in enumerate(page)]
        tau_orbits = cycles(tau)
        t = h-orbit_count(h, joins)
        delta = t-len(tau_orbits)+orbit_count(h, joins + list(enumerate(tau)))
        visible = [i for i in range(h) if not flips[i]]
        rk = inversion_data(tau, visible)
        excess = rk//2 + sum(flips) - sum(any(flips[j] for j in w) for w in tau_orbits)
        rows = [parity_row(w) for p in (k, page) for w in signed_words(cycles(compose(p, sigma)), height)]
        full = binary_rank(rows) == h
        if full:
            assert excess <= delta
            passing += 1
            tight += excess == delta
    print(f'nonlocal pages: {samples} samples, {passing} full rank, {tight} tight')


def check_nonlocal_escape():
    """The local criterion is sharp for local pages, and fails for this NC global page."""
    order, where, k, _ = slot_data(2)
    sigma, _, height = build_input((1, 0), (1, 1), order, where)
    page = [2, 1, 0, 4, 5, 6, 7, 3]  # (0 2)(3 4 5 6 7) in numerical slot coordinates
    assert is_noncrossing(page)
    k_words = signed_words(cycles(compose(k, sigma)), height)
    b_words = signed_words(cycles(compose(page, sigma)), height)
    assert all(not canonical_word(w) for w in k_words)
    assert set(map(canonical_word, b_words)) == {(-2, 1), (-2,), (-1,)}
    assert singletons_prove_trivial(k_words + b_words, 2)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--max-h', type=int, default=6)
    parser.add_argument('--all-local-through', type=int, default=3)
    parser.add_argument('--nonlocal-samples', type=int, default=10000)
    args = parser.parse_args()
    check_nonlocal_escape()
    for size in range(1, args.max_h+1):
        check_size(size, args.all_local_through)
    check_nonlocal(args.nonlocal_samples, Random(3501))
