#!/usr/bin/env python3
"""Exact arithmetic checks for rotated-wall fixed-power handlebody sources.

This uses only the Python standard library.  It does not enumerate or
recognize three-manifold triangulations.  Permutations act right to left.
"""

from __future__ import annotations

import argparse
import itertools
import json
import math
from pathlib import Path


def compose(a: tuple[int, ...], b: tuple[int, ...]) -> tuple[int, ...]:
    return tuple(a[b[i]] for i in range(len(a)))


def inverse(a: tuple[int, ...]) -> tuple[int, ...]:
    result = [0] * len(a)
    for i, j in enumerate(a):
        result[j] = i
    return tuple(result)


def power(a: tuple[int, ...], exponent: int) -> tuple[int, ...]:
    result = tuple(range(len(a)))
    for _ in range(exponent):
        result = compose(result, a)
    return result


def cycles(a: tuple[int, ...]) -> list[list[int]]:
    seen: set[int] = set()
    result = []
    for i in range(len(a)):
        if i in seen:
            continue
        component = []
        j = i
        while j not in seen:
            seen.add(j)
            component.append(j)
            j = a[j]
        assert j == i
        result.append(component)
    return result


def extend_to_isolated_sites(p: tuple[int, ...]) -> tuple[int, ...]:
    q = 2 * len(p) + 1
    result = list(range(q))
    for i, j in enumerate(p):
        result[2 * i + 1] = 2 * j + 1
    return tuple(result)


def ribbon_boundary_cycles(a: tuple[int, ...], b: tuple[int, ...]) -> int:
    """Traverse actual alternating halfedges of a two-vertex ribbon graph.

    Halfedges 0..q-1 lie at the first vertex; q..2q-1 at the second.
    Apply the edge involution, followed by the rotation at its endpoint.
    No product-permutation shortcut is used here.
    """
    q = len(a)
    successor = tuple([q + b[i] for i in range(q)] + [a[i] for i in range(q)])
    return len(cycles(successor))


def check_physical_wall_rotation(y: tuple[int, ...], exponent: int) -> None:
    """Rotate the four actual boundary-side types per D_E slot.

    A block tagged x consists of bottom e_(c^-1 x), vertical b_x,
    top e_(c^-1 Yx), and vertical t_(c^-1 Yx).  The block order is Y.
    """
    k = len(y)
    order = cycles(y)
    assert len(order) == 1
    word = []
    for i in order[0]:
        word.extend(
            [("bottom", 2 * i), ("b", 2 * i + 1),
             ("top", 2 * y[i]), ("t", 2 * y[i])]
        )
    p = power(y, exponent)
    sigma = list(range(2 * k + 1))
    for i, j in enumerate(p):
        sigma[2 * i] = 2 * j
    p_full = extend_to_isolated_sites(p)
    offset = 4 * (exponent % k)
    for j, (role, index) in enumerate(word):
        expected = p_full[index] if role == "b" else sigma[index]
        assert word[(j + offset) % len(word)] == (role, expected)


def binary_rank(columns: list[int]) -> int:
    pivots: dict[int, int] = {}
    for column in columns:
        while column:
            lead = column.bit_length() - 1
            if lead in pivots:
                column ^= pivots[lead]
            else:
                pivots[lead] = column
                break
    return len(pivots)


def fixed_zero_sum_dimension(p: tuple[int, ...]) -> int:
    """Kernel of I+P on the basis e_i+e_(k-1) of the zero-sum space."""
    k = len(p)
    columns = []
    for i in range(k - 1):
        columns.append((1 << i) ^ (1 << (k - 1)) ^
                       (1 << p[i]) ^ (1 << p[k - 1]))
    return k - 1 - binary_rank(columns)


def check_degree(k: int) -> dict:
    q = 2 * k + 1
    c = tuple((i + 1) % q for i in range(q))
    c_inverse = inverse(c)
    kappa = tuple((i + 1) % k for i in range(k))
    all_permutations = list(itertools.permutations(range(k)))
    full_cycles = [y for y in all_permutations if len(cycles(y)) == 1]
    assert len(full_cycles) == math.factorial(k - 1)
    seen_outgoing_first = {}
    checks = 0
    boundary_histogram: dict[int, int] = {}

    for y in full_cycles:
        Y = extend_to_isolated_sites(y)
        w = compose(compose(c_inverse, Y), c)
        a = compose(compose(inverse(Y), c), Y)
        b = compose(compose(w, c), inverse(w))
        assert a not in seen_outgoing_first
        seen_outgoing_first[a] = y
        for exponent in range(k + 1):
            check_physical_wall_rotation(y, exponent)
            p = power(y, exponent)
            P = extend_to_isolated_sites(p)
            sigma = power(w, exponent)
            assert sigma == compose(compose(c_inverse, P), c)
            incoming_second = compose(compose(inverse(sigma), c), sigma)
            outgoing_second = compose(compose(inverse(sigma), b), sigma)
            incoming_product = compose(c, incoming_second)
            outgoing_product = compose(a, outgoing_second)
            expected = compose(compose(compose(inverse(P), c), P), c)
            assert incoming_product == outgoing_product == expected

            incoming_faces = ribbon_boundary_cycles(c, incoming_second)
            outgoing_faces = ribbon_boundary_cycles(a, outgoing_second)
            arithmetic_faces = (len(cycles(compose(kappa, inverse(p)))) +
                                len(cycles(compose(kappa, p))) - 1)
            assert incoming_faces == outgoing_faces == arithmetic_faces
            assert incoming_faces == len(cycles(expected))
            assert (q - incoming_faces) % 2 == 0
            boundary_histogram[incoming_faces] = (
                boundary_histogram.get(incoming_faces, 0) + 1
            )
            checks += 1

    root_counts = []
    for length in range(1, k + 1):
        if k % length:
            continue
        number = k // length
        p = tuple((i // length) * length + (i + 1) % length for i in range(k))
        roots = [y for y in full_cycles if power(y, number) == p]
        expected = math.factorial(number - 1) * length ** (number - 1)
        assert len(roots) == expected
        dimension = fixed_zero_sum_dimension(p)
        assert dimension == (number - 1 if length % 2 else number)
        root_counts.append({
            "cycle_length": length,
            "number_of_cycles": number,
            "observed_full_roots": len(roots),
            "formula_full_roots": expected,
            "reflected_F2_kernel_dimension": dimension,
        })

    return {
        "k": k,
        "q": q,
        "full_cycles": len(full_cycles),
        "wall_rotation_and_endpoint_checks": checks,
        "boundary_count_histogram": dict(sorted(boundary_histogram.items())),
        "uniform_power_root_counts": root_counts,
        "status": "pass",
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--max-k", type=int, default=6)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    if not 2 <= args.max_k <= 9:
        parser.error("--max-k must lie between 2 and 9")
    degrees = [check_degree(k) for k in range(2, args.max_k + 1)]
    report = {
        "scope": "Exact permutation and ribbon-boundary arithmetic; no sphere census",
        "max_k": args.max_k,
        "total_wall_rotation_and_endpoint_checks": sum(
            item["wall_rotation_and_endpoint_checks"] for item in degrees
        ),
        "degrees": degrees,
        "status": "pass",
    }
    output = json.dumps(report, indent=2) + "\n"
    if args.output is not None:
        args.output.write_text(output)
    print(output, end="")


if __name__ == "__main__":
    main()
