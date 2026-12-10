#!/usr/bin/env python3
"""Finite certificates for moving-phase slit ports, not a sphere census.

The literal exchange is U'=U[delta:]+V[-delta:],
V'=U[:delta]+V[:-delta].  Its two phases change by +delta and -delta.
This checker independently traces individual sites and constructs each opened
annular disk's boundary word.  It verifies noncrossing, gate-cuff orientation,
the complete endpoint transport, and the linear chart-size identity.

All assertions fail normally/nonzero.  No Regina or external fixture is used.
The all-size geometric argument is in
threading-slit-ports-for-sparse-interval-exchanges.md.
"""

from __future__ import annotations

import argparse
import itertools
import json
import random
from dataclasses import dataclass
from typing import NamedTuple


class End(NamedTuple):
    kind: str
    event: int
    wire: int
    slot: int
    particle: int


@dataclass(frozen=True)
class Hole:
    sign: int
    incoming: tuple[End, ...]
    outgoing: tuple[End, ...]


@dataclass
class Certificate:
    width: int
    wires: int
    initial: list[tuple[End, ...]]
    final: list[tuple[End, ...]]
    holes: list[list[Hole]]
    segments: list[tuple[End, End]]
    bridges: list[tuple[End, End]]
    cuffs: list[tuple[tuple[End, ...], tuple[End, ...]]]
    final_particles: list[list[int]]
    wraps: int


def trace(wires: int, width: int, gates: tuple[tuple[int, int, int], ...]):
    """Literal list update; do not use an opened-rim permutation to trace."""
    assert wires >= 2 and width >= 3
    contents = [list(range(w * width, (w + 1) * width)) for w in range(wires)]
    initial = [
        tuple(End("initial", -1, w, j, p) for j, p in enumerate(row))
        for w, row in enumerate(contents)
    ]
    starts = {e.particle: e for row in initial for e in row}
    phase = [0] * wires
    holes: list[list[Hole]] = [[] for _ in range(wires)]
    segments: list[tuple[End, End]] = []
    bridges: list[tuple[End, End]] = []
    cuffs = []
    wraps = 0

    for event, (u, v, delta) in enumerate(gates):
        assert 0 <= u < wires and 0 <= v < wires and u != v
        assert 1 <= delta <= width // 3
        old_u, old_v = contents[u], contents[v]
        send_u, send_v = old_u[:delta], old_v[-delta:]
        out_u = tuple(End("out", event, u, j, p) for j, p in enumerate(send_u))
        out_v = tuple(End("out", event, v, j, p) for j, p in enumerate(send_v))
        in_u = tuple(End("in", event, u, j, p) for j, p in enumerate(send_v))
        in_v = tuple(End("in", event, v, j, p) for j, p in enumerate(send_u))
        for old_end, new_end in itertools.chain(zip(out_u, in_v), zip(out_v, in_u)):
            segments.append((starts[old_end.particle], old_end))
            bridges.append((old_end, new_end))
            starts[old_end.particle] = new_end
        holes[u].append(Hole(1, in_u, out_u))
        holes[v].append(Hole(-1, in_v, out_v))
        # The induced orientation on a slit cuff: outgoing increasing,
        # incoming decreasing.  The bridge must reverse this cyclic order.
        cuffs.append((out_u + in_u[::-1], out_v + in_v[::-1]))

        new_u = old_u[delta:] + send_v
        new_v = send_u + old_v[:-delta]
        next_u, next_v = phase[u] + delta, phase[v] - delta
        wraps += abs(next_u // width - phase[u] // width)
        wraps += abs(next_v // width - phase[v] // width)
        # Doubled angular coordinates keep site positions half-integral.
        before_u = {
            p: (2 * (phase[u] + j) + 1) % (2 * width) for j, p in enumerate(old_u)
        }
        before_v = {
            p: (2 * (phase[v] + j) + 1) % (2 * width) for j, p in enumerate(old_v)
        }
        after_u = {p: (2 * (next_u + j) + 1) % (2 * width) for j, p in enumerate(new_u)}
        after_v = {p: (2 * (next_v + j) + 1) % (2 * width) for j, p in enumerate(new_v)}
        assert all(before_u[p] == after_u[p] for p in old_u[delta:])
        assert all(before_v[p] == after_v[p] for p in old_v[:-delta])
        assert {before_u[p] for p in send_u} == {after_u[p] for p in send_v}
        assert {before_v[p] for p in send_v} == {after_v[p] for p in send_u}
        contents[u], contents[v] = new_u, new_v
        phase[u], phase[v] = next_u, next_v

    final = [
        tuple(End("final", len(gates), w, j, p) for j, p in enumerate(row))
        for w, row in enumerate(contents)
    ]
    for row in final:
        for end in row:
            segments.append((starts[end.particle], end))
    assert sorted(itertools.chain.from_iterable(contents)) == list(range(wires * width))
    return Certificate(
        width, wires, initial, final, holes, segments, bridges, cuffs, contents, wraps
    )


def rim_pieces(cert: Certificate, wire: int):
    """The actual cut-disk rim, with a separate piece for every hole lip.

    Start on the initial circle in increasing order, climb the right seam
    bank, follow the final circle backwards, descend the left seam bank.
    Positive and negative phase steps expose opposite hole lips.
    Each piece has two private end corners, including for an empty lip.
    """
    pieces = [cert.initial[wire]]
    for hole in cert.holes[wire]:
        pieces.append(hole.incoming if hole.sign == 1 else hole.outgoing[::-1])
    pieces.append(cert.final[wire][::-1])
    for hole in reversed(cert.holes[wire]):
        pieces.append(hole.outgoing[::-1] if hole.sign == 1 else hole.incoming)
    return pieces


def noncrossing(rim: list[End], mate: dict[End, End]):
    """Stack check for an arbitrary perfect matching on a linearized rim."""
    positions = {end: i for i, end in enumerate(rim)}
    assert len(positions) == len(rim)
    stack = []
    for i, end in enumerate(rim):
        other = mate[end]
        assert other in positions
        if positions[other] > i:
            stack.append(other)
        else:
            assert stack and stack.pop() == end, (rim, end, other)
    assert not stack


def reversed_cyclic(a: list[End], b: list[End]):
    if not a:
        return not b
    if len(a) != len(b) or len(set(a)) != len(a):
        return False
    reverse = b[::-1]
    try:
        shift = reverse.index(a[0])
    except ValueError:
        return False
    return a == reverse[shift:] + reverse[:shift]


def check(cert: Certificate, retained: set[int]):
    def keep(end):
        return end.particle in retained

    segments = [(a, b) for a, b in cert.segments if keep(a)]
    bridges = [(a, b) for a, b in cert.bridges if keep(a)]
    assert all(a.particle == b.particle for a, b in segments + bridges)
    mate = {}
    directed = {}
    for a, b in segments:
        assert a not in mate and b not in mate
        mate[a], mate[b] = b, a
        assert a not in directed
        directed[a] = b
    bridge_map = {}
    for a, b in bridges:
        assert a not in directed and a not in bridge_map and b not in bridge_map
        directed[a] = b
        bridge_map[a], bridge_map[b] = b, a

    corners = endpoints = disk_triangles = 0
    for wire in range(cert.wires):
        pieces = rim_pieces(cert, wire)
        rim = [e for piece in pieces for e in piece if keep(e)]
        noncrossing(rim, mate)
        # Give every chord its own interior midpoint before triangulating.
        # With B rim vertices and S such midpoints, f2 = B + 2*S - 2.
        boundary_vertices = len(rim) + 2 * len(pieces)
        assert len(rim) % 2 == 0 and boundary_vertices >= 4
        disk_triangles += boundary_vertices + len(rim) - 2
        endpoints += len(rim)
        corners += 2 * len(pieces)

    asymmetric = 0
    for a, b in cert.cuffs:
        aa, bb = [e for e in a if keep(e)], [e for e in b if keep(e)]
        assert reversed_cyclic([bridge_map[e] for e in aa], bb)
        asymmetric += sum(e.kind == "out" for e in aa) != sum(
            e.kind == "in" for e in aa
        )

    # Read the endpoint matching from the disk chords plus connector tubes,
    # rather than using the final literal lists to define the matching.
    observed = {}
    for row in cert.initial:
        for start in row:
            if not keep(start):
                continue
            seen = set()
            end = start
            while end.kind != "final":
                assert end not in seen
                seen.add(end)
                end = directed[end]
            assert end.particle == start.particle
            observed[start.particle] = (end.wire, end.slot)
    expected = {
        particle: (wire, slot)
        for wire, row in enumerate(cert.final_particles)
        for slot, particle in enumerate(row)
        if particle in retained
    }
    assert observed == expected
    # Initial-wire colours may repeat; they must survive the same decoder.
    assert {
        location: particle // cert.width for particle, location in observed.items()
    } == {location: particle // cert.width for particle, location in expected.items()}
    r, transfers = len(retained), len(bridges)
    holes = sum(map(len, cert.holes))
    assert len(segments) == r + transfers
    assert endpoints == 2 * (r + transfers)
    assert corners == 4 * holes + 4 * cert.wires
    assert disk_triangles == 4 * (r + transfers) + 4 * holes + 2 * cert.wires
    return transfers, asymmetric, disk_triangles


def run(random_cases: int, seed: int):
    stats = {
        "scope": "finite exhaustive and deterministic random combinatorial certificates; no 3D recognition",
        "exhaustive_histories": 0,
        "retained_subset_certificates": 0,
        "random_histories": 0,
        "asymmetric_cuff_checks": 0,
        "phase_wraps_in_histories": 0,
        "maximum_disk_triangles": 0,
    }

    def record(cert, retained):
        _, asymmetric, triangles = check(cert, retained)
        stats["retained_subset_certificates"] += 1
        stats["asymmetric_cuff_checks"] += asymmetric
        stats["maximum_disk_triangles"] = max(
            stats["maximum_disk_triangles"], triangles
        )

    # Every directed gate word up to the stated length; every retained subset.
    for wires, width, maximum_length in ((2, 3, 5), (2, 4, 4), (3, 3, 2)):
        alphabet = tuple(
            (u, v, delta)
            for u in range(wires)
            for v in range(wires)
            if u != v
            for delta in range(1, width // 3 + 1)
        )
        for length in range(maximum_length + 1):
            for gates in itertools.product(alphabet, repeat=length):
                cert = trace(wires, width, gates)
                stats["exhaustive_histories"] += 1
                stats["phase_wraps_in_histories"] += cert.wraps
                for mask in range(1 << (wires * width)):
                    retained = {p for p in range(wires * width) if mask & (1 << p)}
                    record(cert, retained)

    rng = random.Random(seed)
    for _ in range(random_cases):
        wires, width = rng.randrange(2, 8), rng.randrange(3, 31)
        gates = []
        for _ in range(rng.randrange(1, 81)):
            u, v = rng.sample(range(wires), 2)
            gates.append((u, v, rng.randrange(1, width // 3 + 1)))
        cert = trace(wires, width, tuple(gates))
        stats["random_histories"] += 1
        stats["phase_wraps_in_histories"] += cert.wraps
        density = rng.random()
        for retained in (
            set(),
            set(range(wires * width)),
            {p for p in range(wires * width) if rng.random() < density},
        ):
            record(cert, retained)
    assert stats["phase_wraps_in_histories"] > 0
    assert stats["asymmetric_cuff_checks"] > 0
    stats["status"] = "PASS"
    stats["seed"] = seed
    return stats


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--random-cases", type=int, default=160)
    parser.add_argument("--seed", type=int, default=274903)
    args = parser.parse_args()
    assert args.random_cases >= 0
    print(json.dumps(run(args.random_cases, args.seed), indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
