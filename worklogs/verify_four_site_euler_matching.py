#!/usr/bin/env python3
"""Round-trip a sphere face table through four-site Euler matching blocks.

Run with Regina available:
  python3 -B worklogs/verify_four_site_euler_matching.py

Uses the existing canonical Euler frames and face-table decoder. This checks
the combinatorial inverse, doubled one-boundary permutation, and simple cubic
incidence; the companion note proves the relative ball-chart construction.
"""
import argparse
from itertools import combinations
import json
from pathlib import Path
import random

import verify_expanding_euler_port_code as euler

EXTERNAL_PAIRS = tuple(combinations(range(4), 2))


def encode_transport(transport):
    stations, rem = divmod(len(transport) - 1, 4)
    assert rem == 0 and stations > 0 and stations % 2 == 0
    matching = [None] * (4 * stations + 2)
    matching[0], matching[1] = 1, 0
    external = []
    for i in range(stations):
        symbol = tuple(transport[4 * i + j] - 4 * i for j in range(3))
        code = euler.TRIANGLE_MAPS.index(symbol)
        base = 2 + 4 * i
        ends = [base + j for j in EXTERNAL_PAIRS[code]]
        external.append(ends)
        local = [base + j for j in range(4) if base + j not in ends]
        matching[local[0]], matching[local[1]] = local[1], local[0]
    for i in range(stations):
        target, offset = divmod(transport[4 * i + 3], 4)
        assert offset == 3 and target != i and 0 <= target < stations
        for a, b in zip(external[i], external[target], strict=True):
            matching[a] = b
    assert all(j is not None and j != i and matching[j] == i
               for i, j in enumerate(matching))
    return tuple(matching)


def decode_transport(matching):
    assert matching[0] == 1 and matching[1] == 0
    assert all(j != i and 0 <= j < len(matching) and matching[j] == i
               for i, j in enumerate(matching))
    stations, rem = divmod(len(matching) - 2, 4)
    assert rem == 0 and stations > 0 and stations % 2 == 0
    transport = list(range(4 * stations + 1))
    external = []
    for i in range(stations):
        base = 2 + 4 * i
        ends = [j for j in range(base, base + 4)
                if not base <= matching[j] < base + 4]
        assert len(ends) == 2
        local = [j for j in range(base, base + 4) if j not in ends]
        assert matching[local[0]] == local[1]
        external.append(ends)
        code = EXTERNAL_PAIRS.index(tuple(j - base for j in ends))
        transport[4 * i:4 * i + 3] = [4 * i + j for j in euler.TRIANGLE_MAPS[code]]
    for i, ends in enumerate(external):
        target = (matching[ends[0]] - 2) // 4
        assert 0 <= target < stations and target != i
        assert [matching[j] for j in ends] == external[target]
        transport[4 * i + 3] = 4 * target + 3
    return transport


def decode_rooted(rim, matching, root):
    """Accept arbitrary site names, a directed rim cycle and its root."""
    order = [root]
    seen = {root}
    while rim[order[-1]] != root:
        dest = rim[order[-1]]
        assert dest not in seen
        seen.add(dest)
        order.append(dest)
    assert len(order) == len(rim) == len(matching)
    index = {v: i for i, v in enumerate(order)}
    return decode_transport(tuple(index[matching[v]] for v in order))


def check_doubling(matching):
    length = len(matching)
    n = 2 * length
    gamma = tuple((i + 1) % n for i in range(n))
    pi = tuple(2 * matching[j] + b for j in range(length) for b in (0, 1))
    c = tuple(gamma[pi[i]] for i in range(n))
    assert all(pi[i] != i and pi[pi[i]] == i for i in range(n))
    assert all(c[c[2 * j]] == 2 * ((j + 1) % length) for j in range(length))
    order, seen = [0], {0}
    while c[order[-1]] != 0:
        dest = c[order[-1]]
        assert dest not in seen
        order.append(dest)
        seen.add(dest)
    assert len(order) == n
    # These are the three neighbours of B_i in the cubic bipartite graph.
    assert all(len({i, gamma[i], c[i]}) == 3 for i in range(n))
    recovered = tuple(pi[2 * j] // 2 for j in range(length))
    assert recovered == tuple(matching)
    return n


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path,
                        default=Path(__file__).with_name("four-site-euler-matching-verification.json"))
    args = parser.parse_args()
    rng = random.Random(52)
    meshes = [euler.regina.Example3.threeSphere(), euler.regina.Example3.simplicialSphere()]
    meshes.extend(euler.native_triangulation(euler.cyclic_lift(i)) for i in (1, 2, 3))
    fixtures = []
    for mesh in meshes:
        transport = euler.encode(mesh)
        matching = encode_transport(transport)
        assert decode_transport(matching) == transport
        assert euler.decode(decode_transport(matching)).isoSig() == mesh.isoSig()
        length = len(matching)
        rename = list(range(length))
        rng.shuffle(rename)
        rim, renamed = [None] * length, [None] * length
        for i in range(length):
            rim[rename[i]] = rename[(i + 1) % length]
            renamed[rename[i]] = rename[matching[i]]
        assert decode_rooted(rim, renamed, rename[0]) == transport
        n = check_doubling(matching)
        assert length // 2 == 4 * mesh.size() + 1 and n == 16 * mesh.size() + 4
        fixtures.append({"tetrahedra": mesh.size(), "isosig": mesh.isoSig(),
                         "matching_chords": length // 2, "doubled_slots": n,
                         "exact_face_table_inverse": True,
                         "renamed_rooted_inverse": True,
                         "one_boundary_and_simple_cubic_checks": True})
        print(f"N={mesh.size()}: {length // 2} chords, {n} doubled slots; exact inverse")
    synthetic = 0
    symbols_seen = set()
    for tetrahedra in range(1, 31):
        stations = 2 * tetrahedra
        for _ in range(20):
            transport = list(range(4 * stations + 1))
            order = list(range(stations))
            rng.shuffle(order)
            for i in range(stations):
                symbol = rng.choice(euler.TRIANGLE_MAPS)
                symbols_seen.add(symbol)
                transport[4 * i:4 * i + 3] = [4 * i + j for j in symbol]
            for a, b in zip(order[::2], order[1::2], strict=True):
                transport[4 * a + 3], transport[4 * b + 3] = 4 * b + 3, 4 * a + 3
            matching = encode_transport(transport)
            assert decode_transport(matching) == transport
            check_doubling(matching)
            synthetic += 1
    assert symbols_seen == set(euler.TRIANGLE_MAPS)
    result = {"complete": True, "regina_version": euler.regina.versionString(),
              "fixtures": fixtures, "synthetic_records_checked": synthetic,
              "facet_symbols_checked": len(symbols_seen),
              "synthetic_scope": "arbitrary station involutions and face symbols, not asserted sphere tables",
              "geometric_scope": "relative ball charts proved in the companion note; no new native geometry recognition run"}
    args.output.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n")
    print(f"Also checked {synthetic} arbitrary records and all six facet symbols. Saved {args.output}")


if __name__ == "__main__":
    main()
