"""Check the fixed cyclic-offset base word and its anonymous packet decoder.

Run: python3 -B worklogs/verify_cyclic_offset_cover_records.py
Optional group and block-source checks: append --group-check.

Standard library only. This verifies sheet permutations and the retained
circle/pair/old-site record, including even h. It makes no mesh-cost claim.
"""

from __future__ import annotations

import argparse
import json
from collections import Counter
from fractions import Fraction
from itertools import permutations, product
from math import factorial
from random import Random

from verify_odd_clock_birth_batches import (
    canonical_readout,
    compose,
    cycle_at,
    cycle_permutation,
    inverse,
    rotate_to,
)


def base_word(q):
    """Literal expanded word, with no free-meridian commutations."""
    word = [("c", 1), ("p", 1)]
    for j in range(q):
        word.append((f"x{j}", 1))
        if j + 1 < q:
            word.append(("c", 1))
    word.extend([("c", -1)] * (q - 1))
    word.append(("p", -1))
    word.extend((f"x{j}", 1) for j in range(q))
    assert len(word) == 4 * q + 1
    return tuple(word)


def evaluate_word(word, actions):
    """Displayed factors act right to left as ordinary functions."""
    result = tuple(range(len(actions["c"])))
    inverses = {name: inverse(action) for name, action in actions.items()}
    for name, sign in word:
        result = compose(result, actions[name] if sign == 1 else inverses[name])
    return result


def construct(h, q, offsets):
    assert 2 <= q <= h and len(offsets) == h
    assert all(0 <= s < q for s in offsets)
    degree = 3 * h
    identity = tuple(range(degree))
    c = cycle_permutation(tuple(range(h)), degree)
    p = list(identity)
    mates = {}
    for v in range(h):
        a, b = h + v, 2 * h + v
        p[a], p[b] = b, a
        mates[a], mates[b] = b, a
    p = tuple(p)
    actions = {"c": c, "p": p}
    for j in range(q):
        x = list(identity)
        for v, s in enumerate(offsets):
            if s == j:
                x[v], x[h + v] = h + v, v
        actions[f"x{j}"] = tuple(x)

    # Original C B A definition, independently of the shortened base word.
    a_product = identity
    b_product = identity
    c_power = identity
    for j in range(q):
        x = actions[f"x{j}"]
        a_product = compose(a_product, x)
        conjugate = compose(
            compose(c_power, compose(compose(p, x), inverse(p))), inverse(c_power)
        )
        expected = list(identity)
        for v, s in enumerate(offsets):
            if s == j:
                destination = (v + j) % h
                expected[destination], expected[2 * h + v] = 2 * h + v, destination
        assert conjugate == tuple(expected)
        b_product = compose(b_product, conjugate)
        c_power = compose(c_power, c)
    w = compose(c, compose(b_product, a_product))
    assert evaluate_word(base_word(q), actions) == w

    # The packet order follows from right-to-left star multiplication.
    expected_row = []
    for destination in range(h):
        expected_row.extend((destination, h + destination))
        incoming = [v for v in range(h) if (v + offsets[v]) % h == destination]
        incoming.sort(key=lambda v: offsets[v], reverse=True)
        expected_row.extend(2 * h + v for v in incoming)
    row = tuple(expected_row)
    assert len(set(row)) == degree
    assert cycle_at(w, 0) == row
    assert w == cycle_permutation(row, degree)
    return row, frozenset(range(h)), mates


def decode_oriented(row, old, mates, q):
    """Use only the old-site role and endpoints of each retained pair arc."""
    row = rotate_to(row, min(old))
    old_order = tuple(v for v in row if v in old)
    h = len(old_order)
    index = {v: i for i, v in enumerate(old_order)}
    owner = {}
    current = None
    for v in row:
        if v in old:
            current = v
        else:
            owner[v] = current

    offsets = {}
    a_site = {}
    b_site = {}
    used_pairs = set()
    positions = {v: i for i, v in enumerate(row)}
    for v in old_order:
        a = row[(positions[v] + 1) % len(row)]
        if a not in mates:
            raise ValueError("An old site is not followed by a paired station")
        b = mates[a]
        pair = frozenset((a, b))
        if pair in used_pairs:
            raise ValueError("Two old sites selected the same pair")
        used_pairs.add(pair)
        s = (index[owner[b]] - index[v]) % h
        if s >= q:
            raise ValueError("Decoded offset lies outside the allowed alphabet")
        offsets[v] = s
        a_site[v], b_site[v] = a, b

    # Verify the complete packet, including repeated-destination leaf order.
    replay = []
    for destination in old_order:
        replay.extend((destination, a_site[destination]))
        incoming = [
            v for v in old_order if (index[v] + offsets[v]) % h == index[destination]
        ]
        incoming.sort(key=lambda v: offsets[v], reverse=True)
        replay.extend(b_site[v] for v in incoming)
    if tuple(replay) != row:
        raise ValueError("The decoded offsets do not reproduce the packet order")
    return old_order, offsets


def check_case(h, q, offsets, rng):
    row, old, mates = construct(h, q, offsets)
    old_order, decoded = decode_oriented(row, old, mates, q)
    assert old_order == tuple(range(h))
    assert tuple(decoded[v] for v in range(h)) == offsets
    record = canonical_readout(row, old, mates)

    images = list(range(3 * h))
    rng.shuffle(images)
    renamed = tuple(images[v] for v in row)
    renamed_old = frozenset(images[v] for v in old)
    renamed_mates = {images[a]: images[b] for a, b in mates.items()}
    if rng.randrange(2):
        renamed = tuple(reversed(renamed))
    shift = rng.randrange(len(renamed))
    renamed = renamed[shift:] + renamed[:shift]
    candidates = []
    for oriented in (renamed, tuple(reversed(renamed))):
        try:
            candidates.append(decode_oriented(oriented, renamed_old, renamed_mates, q))
        except ValueError:
            pass
    expected = {images[v]: offsets[v] for v in range(h)}
    assert 1 <= len(candidates) <= 2
    assert any(value == expected for _, value in candidates)
    assert canonical_readout(renamed, renamed_old, renamed_mates) == record
    return record


def minimal_cyclic_period(word):
    return next(
        d
        for d in range(1, len(word) + 1)
        if all(word[v] == word[(v + d) % len(word)] for v in range(len(word)))
    )


def exact_group_order(generators):
    """Schreier orbit-stabilizer recursion, used only at small degrees."""
    degree = len(generators[0])
    identity = tuple(range(degree))
    generators = sorted(set(generators) - {identity})
    if not generators:
        return 1
    base = next(v for v in range(degree) if any(g[v] != v for g in generators))
    transversal = {base: identity}
    queue = [base]
    for v in queue:
        for g in generators:
            target = g[v]
            if target not in transversal:
                transversal[target] = compose(g, transversal[v])
                queue.append(target)
    reversed_transversal = {v: inverse(t) for v, t in transversal.items()}
    stabilizer = {
        compose(reversed_transversal[g[v]], compose(g, t))
        for v, t in transversal.items()
        for g in generators
    }
    stabilizer.discard(identity)
    assert all(g[base] == base for g in stabilizer)
    return len(queue) * (exact_group_order(tuple(stabilizer)) if stabilizer else 1)


def branch_generators(word):
    h = len(word)
    identity = tuple(range(3 * h))
    result = [cycle_permutation(tuple(range(h)), 3 * h)]
    p = list(identity)
    for v in range(h):
        p[h + v], p[2 * h + v] = 2 * h + v, h + v
    result.append(tuple(p))
    for colour in sorted(set(word)):
        x = list(identity)
        for v, value in enumerate(word):
            if value == colour:
                x[v], x[h + v] = h + v, v
        result.append(tuple(x))
    return result


def restricted_growth_words(length):
    """Every colour equality pattern once, up to renaming colours."""

    def extend(prefix):
        if len(prefix) == length:
            yield prefix
            return
        for colour in range(max(prefix) + 2):
            yield from extend(prefix + (colour,))

    yield from extend((0,))


def optional_group_checks():
    group_cases = []
    for h in (2, 3, 4):
        patterns = 0
        full = 0
        for word in restricted_growth_words(h):
            period = minimal_cyclic_period(word)
            order = exact_group_order(branch_generators(word))
            assert (order == factorial(3 * h)) == (period == h)
            patterns += 1
            full += period == h
        group_cases.append({"h": h, "colour_patterns": patterns, "symmetric": full})

    block_cases = []
    for k, b in ((2, 2), (3, 2), (4, 2), (2, 3), (3, 3), (2, 4), (3, 4)):
        h = b * k
        choices = tuple(permutations(range(k)))
        total = len(choices) ** b
        single_return = 0
        periodic_return = 0
        unique_extreme_return = 0
        for block_maps in product(choices, repeat=b):
            f = tuple(
                ((block + 1) % b) * k + block_maps[block][v]
                for block in range(b)
                for v in range(k)
            )
            first_return = tuple(range(k))
            for tau in block_maps:
                first_return = compose(tau, first_return)
            is_full = len(cycle_at(first_return, 0)) == k
            assert (len(cycle_at(f, 0)) == h) == is_full
            offsets = tuple((f[v] - v) % h for v in range(h))
            assert offsets == tuple(
                k + block_maps[block][v] - v for block in range(b) for v in range(k)
            )
            if not is_full:
                continue
            single_return += 1
            periodic = minimal_cyclic_period(offsets) < h
            periodic_return += periodic
            chosen = block_maps[0][0] == k - 1 and all(
                tau[0] != k - 1 for tau in block_maps[1:]
            )
            if chosen:
                assert offsets.count(2 * k - 1) == 1
                assert not periodic
                unique_extreme_return += 1
        assert single_return == total // k
        if k >= 3:
            guaranteed = (
                Fraction(1, k * k)
                * Fraction(k - 1, k) ** (b - 2)
                * Fraction(k - 2, k - 1)
            )
            assert Fraction(unique_extreme_return, total) >= guaranteed

        # A d-periodic source is fixed by its first d entries. A prefix has
        # full permutation blocks, followed by at most one partial block.
        periodic_bound = 0
        for d in range(1, h):
            if h % d == 0:
                complete, remainder = divmod(d, k)
                periodic_bound += (
                    factorial(k) ** complete * factorial(k) // factorial(k - remainder)
                )
        assert periodic_return <= periodic_bound
        assert periodic_bound <= h * factorial(k) ** ((b + 1) // 2)
        block_cases.append(
            {
                "k": k,
                "b": b,
                "inputs": total,
                "single_return": single_return,
                "periodic_single_return": periodic_return,
                "unique_extreme_single_return": unique_extreme_return,
                "periodic_prefix_bound": periodic_bound,
            }
        )
    return {"exact_group_classification": group_cases, "block_sources": block_cases}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--group-check", action="store_true")
    args = parser.parse_args()
    rng = Random(611823)
    exhaustive = []
    total = 0
    for h in range(2, 6):
        for q in range(2, h + 1):
            fibres = Counter()
            for offsets in product(range(q), repeat=h):
                fibres[check_case(h, q, offsets, rng)] += 1
                total += 1
            assert sum(fibres.values()) == q**h
            assert max(fibres.values()) <= 2 * h
            exhaustive.append(
                {
                    "h": h,
                    "q": q,
                    "histories": q**h,
                    "anonymous_readouts": len(fibres),
                    "maximum_fibre": max(fibres.values()),
                }
            )

    larger = []
    repeated_destination_cases = 0
    for h in (6, 8, 9, 17, 32):
        for q in sorted({2, 3, h}):
            fixtures = [
                (0,) * h,
                (q - 1,) * h,
                tuple(v % q for v in range(h)),
                tuple((q - 1) * (v % 2) for v in range(h)),
            ]
            if q == h:
                # Every b leaf goes to one common packet, including wraparound.
                fixtures.extend(
                    tuple((target - v) % h for v in range(h)) for target in (0, h - 1)
                )
                repeated_destination_cases += 2
            fixtures.extend(
                tuple(rng.randrange(q) for _ in range(h)) for _ in range(60)
            )
            for offsets in fixtures:
                check_case(h, q, offsets, rng)
                total += 1
            larger.append({"h": h, "q": q, "histories": len(fixtures)})

    result = {
        "status": "PASS",
        "scope": "fixed base word, CBA, full-cycle packets and anonymous inverse",
        "expanded_word_length": "4q+1",
        "exhaustive": exhaustive,
        "deterministic_larger": larger,
        "total_cases": total,
        "all_to_one_destination_fixtures": repeated_destination_cases,
        "geometric_cost_claim": False,
    }
    if args.group_check:
        result["optional_group_checks"] = optional_group_checks()
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
