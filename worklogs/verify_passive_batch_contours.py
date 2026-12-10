"""Signed passive-window regression for arbitrary doubled-band batches.

Reuse the ACTUAL Cap.cut/merge rules from verify_doubled_band_routes.
Passive oriented edge paths occur only between whole twin sites.  Read
the boundary independently from quotient corner vertices, before/after
every doubled pair and after optional single-polygon resets.  Check the
joint directed cyclic order of passive edges and all surviving feet.
Also attach fixed outside shielding disks at the passive windows and
check their outer arcs and the remaining feet together.

No monotonicity, seven-tile bound, tetrahedral construction, or sphere
recognition is assumed or tested.  A reset is the boundary operation of
the separately proved ready-tile return, not a new 3D geometry claim.
Standard library only: python3 -B worklogs/verify_passive_batch_contours.py
"""

from __future__ import annotations

import argparse
import random
from collections import Counter
from copy import deepcopy
from dataclasses import dataclass
from itertools import permutations

from verify_doubled_band_routes import Cap, canonical_cycle


@dataclass(frozen=True)
class Window:
    label: int
    word: tuple[int, ...]
    outside: tuple[int, ...]


def corner_boundary(cap):
    """Independent directed boundary extraction via corner identifications."""
    parent = {(f, i): (f, i) for f, row in cap.faces.items() for i in range(len(row))}

    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    def union(x, y):
        parent[find(x)] = find(y)

    incidence = cap.incidence()
    for occurrences in incidence.values():
        assert len(occurrences) in (1, 2)
        if len(occurrences) == 2:
            (f, i), (g, j) = occurrences
            assert cap.faces[f][i] == -cap.faces[g][j]
            union((f, i), (g, (j + 1) % len(cap.faces[g])))
            union((f, (i + 1) % len(cap.faces[f])), (g, j))
    outgoing, incoming = {}, Counter()
    for occurrences in incidence.values():
        if len(occurrences) == 1:
            f, i = occurrences[0]
            source = find((f, i))
            target = find((f, (i + 1) % len(cap.faces[f])))
            assert source not in outgoing
            outgoing[source] = (cap.faces[f][i], target)
            incoming[target] += 1
    assert set(incoming) == set(outgoing)
    assert all(value == 1 for value in incoming.values())
    unseen, cycles = set(outgoing), []
    while unseen:
        start = min(unseen)
        here, word = start, []
        while here in unseen:
            unseen.remove(here)
            edge, here = outgoing[here]
            word.append(edge)
        assert here == start
        cycles.append(word)
    assert sorted(canonical_cycle(w) for w in cycles) == sorted(
        canonical_cycle(w) for w in cap.boundary_cycles()
    )
    return cycles


def assert_whole_windows(cap, windows):
    incidence = cap.incidence()
    cycles = corner_boundary(cap)
    for window in windows:
        occurrences = [incidence[abs(edge)] for edge in window.word]
        assert all(len(occurrence) == 1 for occurrence in occurrences)
        assert len({occurrence[0][0] for occurrence in occurrences}) == 1
        hits = []
        for cycle in cycles:
            if window.word[0] in cycle:
                start = cycle.index(window.word[0])
                hits.append(
                    tuple(
                        cycle[(start + i) % len(cycle)] for i in range(len(window.word))
                    )
                )
        assert hits == [window.word], (window.label, hits, window.word)


def with_outside_disks(cap, windows):
    """Keep each shielding disk's signed attaching word literally fixed."""
    full = deepcopy(cap)
    for window in windows:
        full.face([-edge for edge in reversed(window.word)] + list(window.outside))
        full.active.update(
            abs(edge) for edge in (window.word if full.keep_tails else window.word[:1])
        )
    full.validate(expected_components=1)
    return full


def check_order(cap, windows, reference, outside_reference, statistics):
    cap.validate(expected_components=1)
    assert_whole_windows(cap, windows)
    passive = {abs(edge) for window in windows for edge in window.word}
    wanted = passive | set(cap.feet.values())
    (rim,) = corner_boundary(cap)
    observed = [edge for edge in rim if abs(edge) in wanted]
    expected = [edge for edge in reference if abs(edge) in wanted]
    assert canonical_cycle(observed) == canonical_cycle(expected)
    full = with_outside_disks(cap, windows)
    (outer,) = corner_boundary(full)
    outside = {abs(edge) for window in windows for edge in window.outside}
    wanted = outside | set(cap.feet.values())
    observed = [edge for edge in outer if abs(edge) in wanted]
    expected = [edge for edge in outside_reference if abs(edge) in wanted]
    assert canonical_cycle(observed) == canonical_cycle(expected)
    statistics["directed_local_and_extended_checks"] += 1


def fixture(sites, profile, seed, keep_tails):
    rng = random.Random(seed)
    cap = Cap(sites, 0, keep_tails=keep_tails)
    (old,) = cap.faces.values()
    assert len(old) == 4 * sites
    windows, rim, outer_rim = [], [], []
    for site in range(sites):
        packet = old[4 * site : 4 * site + 4]
        rim.extend(packet)
        outer_rim.extend(packet)
        if profile == "none":
            count = 0
        elif profile == "one":
            count = int(site == sites - 1)
        elif profile == "dense":
            count = 1 + site % 3
        else:
            assert profile == "random"
            count = rng.randrange(4)
        for _ in range(count):
            length = 5 if profile == "one" else rng.randrange(1, 6)
            intrinsic = [cap.edge() for _ in range(length)]
            reversed_orientation = profile == "one" or bool(rng.randrange(2))
            word = (
                tuple(-edge for edge in reversed(intrinsic))
                if reversed_orientation
                else tuple(intrinsic)
            )
            # Reserve external edge IDs now so later cut IDs cannot alias.
            outside = tuple(cap.edge() for _ in range(2 + rng.randrange(4)))
            windows.append(Window(len(windows), word, outside))
            rim.extend(word)
            outer_rim.extend(outside)
            guard = cap.edge()
            rim.append(guard)
            outer_rim.append(guard)
    cap.faces = {0: rim}
    # No protected passive interval is hidden between the two feet of a site.
    marked = {abs(e) for window in windows for e in window.word} | set(
        cap.feet.values()
    )
    restricted = [e for e in rim if abs(e) in marked]
    for i in range(sites):
        first = restricted.index(cap.feet[0, i, 0])
        assert restricted[(first + 1) % len(restricted)] == cap.feet[0, i, 1]
    cap.validate(expected_components=1)
    return cap, windows, rim, outer_rim


def reset(cap):
    """The new ready polygon has this exact signed old exposed perimeter."""
    (old_rim,) = corner_boundary(cap)
    feet_before = dict(cap.feet)
    cap.faces.clear()
    cap.active.clear()
    cap.face(list(old_rim))
    cap.validate(expected_components=1)
    assert cap.feet == feet_before
    (new_rim,) = corner_boundary(cap)
    assert canonical_cycle(new_rim) == canonical_cycle(old_rim)


def run_case(
    sites, schedule, first_twins, profile, seed, keep_tails, reset_steps, statistics
):
    used = [site for pair in schedule for site in pair]
    assert len(set(used)) == len(used)
    assert all(0 <= site < sites for site in used)
    assert len(first_twins) == len(schedule)
    initial, windows, reference, outside_reference = fixture(
        sites, profile, seed, keep_tails
    )
    caps = [initial, deepcopy(initial)]
    for cap in caps:
        check_order(cap, windows, reference, outside_reference, statistics)
    statistics["cases"] += 1
    statistics["passive_windows"] += len(windows)
    for step, ((a, b), first_twin) in enumerate(zip(schedule, first_twins)):
        for side, cap in enumerate(caps):
            twin = first_twin ^ side
            owners = cap.owners()
            assert owners[0, a, 0] == owners[0, a, 1]
            assert owners[0, b, 0] == owners[0, b, 1]
            length = cap.cut((0, a, twin), (0, b, twin), bound=None)
            statistics["cuts"] += 1
            statistics["largest_route"] = max(statistics["largest_route"], length)
            assert_whole_windows(cap, windows)  # Even between cut and merge.
            cap.merge((0, a, 1 - twin), (0, b, 1 - twin))
            check_order(cap, windows, reference, outside_reference, statistics)
            if step in reset_steps:
                reset(cap)
                statistics["resets"] += 1
                check_order(cap, windows, reference, outside_reference, statistics)
        # The two complementary sides agree jointly, not just separately
        # after forgetting the unspent feet or the passive orientations.
        wanted = set(caps[0].feet.values()) | {
            abs(e) for window in windows for e in window.word
        }
        words = [
            [e for e in corner_boundary(cap)[0] if abs(e) in wanted] for cap in caps
        ]
        assert canonical_cycle(words[0]) == canonical_cycle(words[1])


def matchings(sites):
    if not sites:
        yield ()
        return
    first, *rest = sites
    for second in rest:
        for tail in matchings([x for x in rest if x != second]):
            yield ((first, second),) + tail


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--max-pairs", type=int, default=3)
    parser.add_argument("--random-cases", type=int, default=24)
    args = parser.parse_args()
    assert 1 <= args.max_pairs <= 4 and args.random_cases >= 0
    statistics = Counter()
    for pairs in range(1, args.max_pairs + 1):
        for matching in matchings(list(range(2 * pairs))):
            for schedule in permutations(matching):
                for profile_number, profile in enumerate(("none", "one", "dense")):
                    resets = (
                        set()
                        if profile == "none"
                        else set(range(pairs))
                        if profile == "dense"
                        else set(range(0, pairs, 2))
                    )
                    run_case(
                        2 * pairs,
                        schedule,
                        [0] * pairs,
                        profile,
                        101 + profile_number,
                        False,
                        resets,
                        statistics,
                    )
    rng = random.Random(20261210)
    for test in range(args.random_cases):
        pairs = rng.randrange(2, 15)
        sites = list(range(2 * pairs))
        rng.shuffle(sites)
        schedule = list(zip(sites[::2], sites[1::2]))
        rng.shuffle(schedule)
        schedule = schedule[: rng.randrange(pairs + 1)]
        first_twins = [rng.randrange(2) for _ in schedule]
        resets = {i for i in range(len(schedule)) if rng.randrange(2)}
        run_case(
            2 * pairs,
            schedule,
            first_twins,
            "random",
            1000 + test,
            bool(test % 2),
            resets,
            statistics,
        )
    print("PASS passive batch contours:", dict(sorted(statistics.items())))
    print(
        "Checked signed local rims, fixed outside shields, remaining twins, both complementary sides, and resets."
    )
    print(
        "No monotone bound, tetrahedron construction, or sphere recognition was used."
    )


if __name__ == "__main__":
    main()
