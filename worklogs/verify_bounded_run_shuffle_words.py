"""Exact generators/inverses for bounded-run hierarchical shuffle words.

There are h=2**L named letters, each repeated b=3*s*B times.  At every
binary alphabet node with child length a=3*s*k, choose k pairs of left
run lengths (s+u, 2*s-u), and right lengths (s+v, 2*s-v).  Interleave
left/right runs.  In the independent variant u,v are independent; in
the complementary variant v=s-u.  The latter has fixed 3*s output
packets: each packet has one left-to-right switch, and two consecutive
packets consume one 3*s packet from each child.

Filtering the final word to each alphabet subtree, then to its two child
alphabets, recovers every run and every parameter.  Thus all-size exact
counts are (s+1)**(B*h*L) and (s+1)**(B*h*L//2), respectively.  Both have
exactly 2*B*h*L internal binary runs; every run is between s and 2*s.
These are combinatorial statements, not a tetrahedron-cost claim.

The fresh-gap regression concerns only the stipulated literal-sector,
mandatory-rung-aperture construction: each nonleaf child's next selected
break set must equal its previous fresh transitions.  Its exact conditioned
source counts are (s+1)**(2*B), or (s+1)**B for the complementary variant,
independent of depth.  These survivors are counted BEFORE four-bank
geometric compatibility.  This is not a restriction on other sphere methods.
The sparse-perturbation regression separately checks at most 4k inherited
interior cuts and 2*B*h+4k monochromatic runs after k changes from the even-s
constant baseline, and the baseline's repeated bit-reversal word.

Default: exhaustive finite regression, no random sampling.  Examples:
  python3 -B worklogs/verify_bounded_run_shuffle_words.py
  python3 -B worklogs/verify_bounded_run_shuffle_words.py --depth 3 --scale 1 \
      --variant complementary
  python3 -B worklogs/verify_bounded_run_shuffle_words.py --depth 1 --scale 2 \
      --variant complementary --code 0
Parameters are in preorder of internal nodes; at each node all u entries
precede all v entries.  Only u entries are supplied in complementary mode.
Standard library only.  No files are written by this script.
"""

from __future__ import annotations

import argparse
import json
from collections import Counter
from dataclasses import dataclass
from itertools import combinations, groupby, product
from math import comb, factorial


@dataclass(frozen=True)
class Config:
    depth: int
    scale: int
    copies: int = 1
    variant: str = "independent"

    def __post_init__(self):
        assert self.depth >= 1 and self.scale >= 1 and self.copies >= 1
        assert self.variant in ("independent", "complementary")

    @property
    def letters(self):
        return 1 << self.depth

    @property
    def multiplicity(self):
        return 3 * self.scale * self.copies

    @property
    def length(self):
        return self.letters * self.multiplicity

    @property
    def dimensions(self):
        exponent = self.copies * self.letters * self.depth
        return exponent if self.variant == "independent" else exponent // 2

    @property
    def runs(self):
        return 2 * self.copies * self.letters * self.depth

    @property
    def count(self):
        return (self.scale + 1) ** self.dimensions


def generate(config: Config, parameters) -> tuple[int, ...]:
    """Generate a named word from its full preorder parameter vector."""
    parameters = tuple(parameters)
    assert len(parameters) == config.dimensions
    assert all(0 <= x <= config.scale for x in parameters)
    cursor = 0
    s, b = config.scale, config.multiplicity

    def build(lo, hi):
        nonlocal cursor
        if hi - lo == 1:
            return (lo,) * b
        mid = (lo + hi) // 2
        a = (mid - lo) * b
        assert a % (3 * s) == 0
        k = a // (3 * s)
        u = parameters[cursor : cursor + k]
        cursor += k
        if config.variant == "independent":
            v = parameters[cursor : cursor + k]
            cursor += k
        else:
            v = tuple(s - x for x in u)
        left, right = build(lo, mid), build(mid, hi)
        result = []
        i = j = 0
        for x, y in zip(u, v):
            for lrun, rrun in ((s + x, s + y), (2 * s - x, 2 * s - y)):
                result.extend(left[i : i + lrun])
                result.extend(right[j : j + rrun])
                i += lrun
                j += rrun
        assert i == j == a
        return tuple(result)

    word = build(0, config.letters)
    assert cursor == len(parameters) and len(word) == config.length
    return word


def inverse(config: Config, word) -> tuple[int, ...]:
    """Decode from letters alone; independently check every internal node."""
    word = tuple(word)
    assert len(word) == config.length
    assert Counter(word) == Counter(
        {x: config.multiplicity for x in range(config.letters)}
    )
    s, b = config.scale, config.multiplicity
    total_runs = total_length = total_k = nodes = 0

    def decode(sequence, lo, hi):
        nonlocal total_runs, total_length, total_k, nodes
        assert len(sequence) == (hi - lo) * b
        if hi - lo == 1:
            assert sequence == (lo,) * b
            return ()
        nodes += 1
        mid = (lo + hi) // 2
        membership = tuple(int(x >= mid) for x in sequence)
        runs = [(side, sum(1 for _ in group)) for side, group in groupby(membership)]
        a = len(sequence) // 2
        k = a // (3 * s)
        assert a == 3 * s * k and len(runs) == 4 * k
        assert all(
            side == j % 2 and s <= length <= 2 * s
            for j, (side, length) in enumerate(runs)
        )
        left_runs = tuple(length for side, length in runs if side == 0)
        right_runs = tuple(length for side, length in runs if side == 1)
        assert sum(left_runs) == sum(right_runs) == a
        u = tuple(left_runs[2 * j] - s for j in range(k))
        v = tuple(right_runs[2 * j] - s for j in range(k))
        assert all(left_runs[2 * j + 1] == 2 * s - u[j] for j in range(k))
        assert all(right_runs[2 * j + 1] == 2 * s - v[j] for j in range(k))
        left = tuple(x for x in sequence if x < mid)
        right = tuple(x for x in sequence if x >= mid)
        assert len(left) == len(right) == a
        if config.variant == "complementary":
            assert v == tuple(s - x for x in u)
            # Fixed-position packet tests use the actual parent sequence,
            # independently of the generator's run-consumption pointers.
            for j in range(2 * k):
                packet = membership[3 * s * j : 3 * s * (j + 1)]
                split = left_runs[j]
                assert packet == (0,) * split + (1,) * (3 * s - split)
            for j in range(k):
                block = sequence[6 * s * j : 6 * s * (j + 1)]
                assert (
                    tuple(x for x in block if x < mid)
                    == left[3 * s * j : 3 * s * (j + 1)]
                )
                assert (
                    tuple(x for x in block if x >= mid)
                    == right[3 * s * j : 3 * s * (j + 1)]
                )
            local = u
        else:
            local = u + v
        total_runs += len(runs)
        total_length += len(sequence)
        total_k += k
        return local + decode(left, lo, mid) + decode(right, mid, hi)

    parameters = decode(word, 0, config.letters)
    assert nodes == config.letters - 1
    assert total_length == config.length * config.depth
    assert total_runs == config.runs == 4 * total_k
    assert len(parameters) == config.dimensions
    return parameters


def independent_lift(config: Config, parameters) -> tuple[int, ...]:
    """Expand complementary parameters into the independent source domain."""
    assert config.variant == "complementary"
    parameters = tuple(parameters)
    cursor = 0

    def visit(width):
        nonlocal cursor
        if width == 1:
            return ()
        k = width * config.copies // 2
        u = parameters[cursor : cursor + k]
        cursor += k
        return (
            u
            + tuple(config.scale - x for x in u)
            + visit(width // 2)
            + visit(width // 2)
        )

    result = visit(config.letters)
    assert cursor == len(parameters)
    return result


def anonymous_cycle(word):
    """Exact cyclic unoriented partition key; used only in bounded cases."""
    readings = []
    for direction in (tuple(word), tuple(reversed(word))):
        for offset in range(len(word)):
            names = {}
            readings.append(
                tuple(
                    names.setdefault(x, len(names))
                    for x in direction[offset:] + direction[:offset]
                )
            )
    return min(readings)


def fresh_gap_condition(config: Config, word) -> bool:
    """Read old transitions and next selected gaps from the actual word.

    Positions are gap indices AFTER 1,...,m letters in each local word;
    m denotes its cyclic closing gap.  Leaf charts have no restriction.
    This is a necessary-condition test, not a cofacial/sphere recognizer.
    """
    s = config.scale

    def visit(sequence, lo, hi, requested=None):
        if hi - lo == 1:
            return True
        mid = (lo + hi) // 2
        runs = [
            (side, sum(1 for _ in block))
            for side, block in groupby(sequence, key=lambda x: int(x >= mid))
        ]
        fresh, child_cuts = set(), [set(), set()]
        total, consumed = 0, [0, 0]
        for side, length in runs:
            total += length
            fresh.add(total)
            consumed[side] += length
            child_cuts[side].add(consumed[side])
        if requested is not None:
            assert len(fresh) == len(requested)
            pair_ends = set(range(6 * s, len(sequence) + 1, 6 * s))
            assert pair_ends and pair_ends <= fresh & requested
            if fresh != requested:
                return False
        left = tuple(x for x in sequence if x < mid)
        right = tuple(x for x in sequence if x >= mid)
        return visit(left, lo, mid, child_cuts[0]) and visit(
            right, mid, hi, child_cuts[1]
        )

    return visit(tuple(word), 0, config.letters)


def forced_fresh_code(config: Config, left_seeds, right_seeds=None):
    """Symbolic all-depth family satisfying the exact fresh-gap condition.

    F(x)=(x_1,s-x_1,...).  It is injective and commutes with complementation.
    A nonroot subtree is determined by B seeds, with outgoing F^height.
    The unrestricted root uses two seed vectors; a complementary root one.
    """
    s = config.scale
    left_seeds = tuple(left_seeds)
    complement = lambda values: tuple(s - x for x in values)
    if right_seeds is None:
        assert config.variant == "complementary"
        right_seeds = complement(left_seeds)
    right_seeds = tuple(right_seeds)
    assert len(left_seeds) == len(right_seeds) == config.copies
    assert all(0 <= x <= s for x in left_seeds + right_seeds)
    if config.variant == "complementary":
        assert right_seeds == complement(left_seeds)

    def expand(values, levels):
        for _ in range(levels):
            previous = values
            values = tuple(y for x in values for y in (x, s - x))
            assert values[::2] == previous  # explicit left inverse
            assert complement(values) == tuple(
                y for x in complement(previous) for y in (x, s - x)
            )
        return values

    def build(height, a, b):
        if height == 0:
            return ()
        u, v = expand(a, height - 1), expand(b, height - 1)
        local = u + v if config.variant == "independent" else u
        return (
            local
            + build(height - 1, a, complement(a))
            + build(height - 1, b, complement(b))
        )

    code = build(config.depth, left_seeds, right_seeds)
    assert len(code) == config.dimensions
    return code


def all_forced_fresh_codes(config):
    independent = config.variant == "independent"
    dimensions = config.copies * (2 if independent else 1)
    result = set()
    for seeds in product(range(config.scale + 1), repeat=dimensions):
        right = seeds[config.copies :] if independent else None
        result.add(forced_fresh_code(config, seeds[: config.copies], right))
    assert len(result) == (config.scale + 1) ** dimensions
    return result


def fresh_gap_regression():
    # A 6s block has fresh cuts at a,a+b,3s+b,6s, with a,b in [s,2s].
    # Hence its mandatory 3s packet end is fresh exactly when a+b=3s.
    for s in range(1, 9):
        for u, v in product(range(s + 1), repeat=2):
            a, b = s + u, s + v
            assert (3 * s in (a, a + b, 3 * s + b, 6 * s)) == (u + v == s)

    symbolic = 0
    configs = [
        Config(depth, s, 1, variant)
        for depth in range(1, 7)
        for s in (1, 2, 3)
        for variant in ("independent", "complementary")
    ]
    configs += [
        Config(3, 1, 2, variant) for variant in ("independent", "complementary")
    ]
    for config in configs:
        for code in all_forced_fresh_codes(config):
            word = generate(config, code)
            assert inverse(config, word) == code
            assert fresh_gap_condition(config, word)
            symbolic += 1

    # Exhaust independent depth 3 after the proved necessary condition
    # that EVERY nonroot node is complementary.  The 16-bit domain has
    # arbitrary root u,v and two arbitrary depth-2 complementary children;
    # it contains every possible passing word in the full 24-bit domain.
    config, child = Config(3, 1), Config(2, 1, 1, "complementary")
    accepted, checked = set(), 0
    for compressed in product(range(2), repeat=16):
        code = (
            compressed[:8]
            + independent_lift(child, compressed[8:12])
            + independent_lift(child, compressed[12:])
        )
        if fresh_gap_condition(config, generate(config, code)):
            accepted.add(code)
        checked += 1
    assert accepted == all_forced_fresh_codes(config)
    return {
        "fresh_gap_symbolic_sources": symbolic,
        "independent_depth3_necessary_filtered_sources": checked,
        "independent_depth3_fresh_gap_sources": len(accepted),
    }


def perturbation_statistics(config: Config, word):
    """Read every inherited cut and colour-run split from the named word."""
    assert config.variant == "complementary"
    s = config.scale
    off_transition = colour_splits = 0

    def visit(sequence, lo, hi, requested=None):
        nonlocal off_transition, colour_splits
        if hi - lo == 1:
            return
        mid = (lo + hi) // 2
        fresh, child_cuts = set(), [set(), set()]
        total, consumed = 0, [0, 0]
        for side, block in groupby(sequence, key=lambda x: int(x >= mid)):
            length = sum(1 for _ in block)
            total += length
            fresh.add(total)
            consumed[side] += length
            child_cuts[side].add(consumed[side])
        if requested is not None:
            terminal = set(range(3 * s, len(sequence) + 1, 3 * s))
            assert terminal <= fresh & requested
            off = requested - fresh
            splits = {
                i for i in requested if sequence[i - 1] == sequence[i % len(sequence)]
            }
            assert splits <= off
            off_transition += len(off)
            colour_splits += len(splits)
        visit(tuple(x for x in sequence if x < mid), lo, mid, child_cuts[0])
        visit(tuple(x for x in sequence if x >= mid), mid, hi, child_cuts[1])

    word = tuple(word)
    visit(word, 0, config.letters)
    runs = sum(x != word[i - 1] for i, x in enumerate(word))
    assert runs == 2 * config.copies * config.letters + colour_splits
    return off_transition, runs


def sparse_perturbation_regression():
    baseline_cases = 0
    for depth, s, copies in product(range(1, 7), (2, 4, 6), (1, 2)):
        config = Config(depth, s, copies, "complementary")
        code = (s // 2,) * config.dimensions
        word = generate(config, code)
        order = [int(f"{i:0{depth}b}"[::-1], 2) for i in range(config.letters)]
        expected = tuple(
            letter
            for _ in range(2 * copies)
            for letter in order
            for _ in range(3 * s // 2)
        )
        assert word == expected
        assert perturbation_statistics(config, word) == (0, 2 * copies * config.letters)
        baseline_cases += 1

    cases = max_off = max_runs = 0
    fixtures = ((2, 2, 1, 4), (3, 2, 1, 2), (3, 4, 1, 2), (4, 2, 1, 2), (2, 2, 2, 2))
    for depth, s, copies, max_changes in fixtures:
        config = Config(depth, s, copies, "complementary")
        baseline = (s // 2,) * config.dimensions
        alternatives = tuple(x for x in range(s + 1) if x != s // 2)
        checked = 0
        for k in range(max_changes + 1):
            for support in combinations(range(config.dimensions), k):
                seen = set()
                for values in product(alternatives, repeat=k):
                    code = list(baseline)
                    for slot, value in zip(support, values):
                        code[slot] = value
                    word = generate(config, code)
                    assert inverse(config, word) == tuple(code)
                    assert word not in seen
                    seen.add(word)
                    off, runs = perturbation_statistics(config, word)
                    assert off <= 4 * k
                    assert runs <= 2 * copies * config.letters + 4 * k
                    max_off, max_runs = max(max_off, off), max(max_runs, runs)
                    checked += 1
                assert len(seen) == s**k
        assert checked == sum(
            comb(config.dimensions, k) * s**k for k in range(max_changes + 1)
        )
        cases += checked
    return {
        "sparse_perturbation_sources": cases,
        "repeated_baseline_cases": baseline_cases,
        "largest_checked_off_transition_count": max_off,
        "largest_checked_monochromatic_run_count": max_runs,
    }


def exhaustive(config: Config, max_cases: int, orbit_limit: int):
    assert config.count <= max_cases, (
        f"{config.count} cases exceed --max-cases={max_cases}"
    )
    seen = set()
    fresh_codes = set()
    orbits = Counter()
    original = Config(config.depth, config.scale, config.copies, "independent")
    for parameters in product(range(config.scale + 1), repeat=config.dimensions):
        word = generate(config, parameters)
        assert inverse(config, word) == parameters
        assert word not in seen
        seen.add(word)
        if fresh_gap_condition(config, word):
            fresh_codes.add(parameters)
        if config.variant == "complementary":
            lifted = independent_lift(config, parameters)
            assert generate(original, lifted) == word
            assert inverse(original, word) == lifted
        if config.length <= orbit_limit:
            orbits[anonymous_cycle(word)] += 1
    assert len(seen) == config.count
    assert fresh_codes == all_forced_fresh_codes(config)
    if orbits:
        assert max(orbits.values()) <= 2 * config.length * factorial(config.letters)
    return {
        "L": config.depth,
        "s": config.scale,
        "B": config.copies,
        "variant": config.variant,
        "n": config.length,
        "parameters": config.dimensions,
        "words": len(seen),
        "internal_runs": config.runs,
        "fresh_gap_sources": len(fresh_codes),
        **(
            {
                "anonymous_cycles": len(orbits),
                "largest_tested_fibre": max(orbits.values()),
            }
            if orbits
            else {}
        ),
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--depth", type=int)
    parser.add_argument("--scale", type=int, default=1)
    parser.add_argument("--copies", type=int, default=1)
    parser.add_argument(
        "--variant", choices=("both", "independent", "complementary"), default="both"
    )
    parser.add_argument("--max-cases", type=int, default=100_000)
    parser.add_argument("--orbit-limit", type=int, default=12)
    parser.add_argument(
        "--code",
        help="comma-separated parameter vector; generate/decode just this source",
    )
    args = parser.parse_args()
    if args.code is not None:
        if args.depth is None or args.variant == "both":
            parser.error("--code requires --depth and one explicit --variant")
        config = Config(args.depth, args.scale, args.copies, args.variant)
        parameters = tuple(int(x) for x in args.code.split(",") if x.strip())
        word = generate(config, parameters)
        print(
            json.dumps(
                {
                    "word": word,
                    "inverse": inverse(config, word),
                    "family_count": config.count,
                    "internal_runs": config.runs,
                }
            )
        )
        return
    if args.depth is None:
        triples = ((1, 1, 1), (1, 2, 1), (1, 3, 1), (2, 1, 1), (2, 2, 1), (2, 1, 2))
        configs = [
            Config(l, s, b, variant)
            for l, s, b in triples
            for variant in ("independent", "complementary")
            if args.variant in ("both", variant)
        ]
        if args.variant in ("both", "complementary"):
            configs.append(Config(3, 1, 1, "complementary"))
    else:
        configs = [
            Config(args.depth, args.scale, args.copies, variant)
            for variant in ("independent", "complementary")
            if args.variant in ("both", variant)
        ]
    rows = [exhaustive(config, args.max_cases, args.orbit_limit) for config in configs]
    for row in rows:
        print(json.dumps(row, sort_keys=True))
    print(json.dumps(fresh_gap_regression(), sort_keys=True))
    print(json.dumps(sparse_perturbation_regression(), sort_keys=True))
    # A genuine independent word need not be complementary.
    independent = Config(1, 1, 1, "independent")
    bad_for_complementary = generate(independent, (0, 0))
    try:
        inverse(Config(1, 1, 1, "complementary"), bad_for_complementary)
    except AssertionError:
        pass
    else:
        raise AssertionError("complementary decoder accepted an incompatible run pair")
    print(
        f"PASS {sum(row['words'] for row in rows)} exhaustively generated named sources in {len(rows)} configurations."
    )
    print(
        "All-node inverse, exact counts, bounded runs, and complementary fixed-packet identities checked; no geometric claim."
    )
    print(
        "Fresh-gap source counts are necessary-condition counts before four-bank compatibility."
    )


if __name__ == "__main__":
    main()
