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
from itertools import groupby, product
from math import factorial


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


def exhaustive(config: Config, max_cases: int, orbit_limit: int):
    assert config.count <= max_cases, (
        f"{config.count} cases exceed --max-cases={max_cases}"
    )
    seen = set()
    orbits = Counter()
    original = Config(config.depth, config.scale, config.copies, "independent")
    for parameters in product(range(config.scale + 1), repeat=config.dimensions):
        word = generate(config, parameters)
        assert inverse(config, word) == parameters
        assert word not in seen
        seen.add(word)
        if config.variant == "complementary":
            lifted = independent_lift(config, parameters)
            assert generate(original, lifted) == word
            assert inverse(original, word) == lifted
        if config.length <= orbit_limit:
            orbits[anonymous_cycle(word)] += 1
    assert len(seen) == config.count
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


if __name__ == "__main__":
    main()
