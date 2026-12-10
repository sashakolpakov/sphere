"""Native regression for an alternating-run splice of two tangle balls.

Each child has two independently ready hemispheres and a fixed interior
star to its equatorial data sites.  In one hemisphere expose q break
windows, shielding every intervening run.  A new ball has these exposed
disks as its two lids.  Its side annulus has 2q ready polygon panels.
The longitudinal arcs have three edges, including a fresh middle window.

The resulting ball has an equator alternating the original directed runs.
Both banks are disks tiled by ready pieces.  This does not assert that
either complete bank is a single ready fan for a later arbitrary splice.

Run with Regina on the import path:
    python3 -B worklogs/verify_alternating_run_ball_splice.py
"""

import argparse
import json
from collections import defaultdict, deque

from verify_buffered_cap_tile import (
    boundary_faces,
    check_daughter,
    cycle_edges,
    fan_ball,
    native,
    physical_edge,
)
from verify_cap_subtree_promotion import (
    central_and_shields,
    cyclic_signature,
    native_boundary_sign,
    oriented_boundary,
    polygon,
)
from verify_complementary_cap_sphere import assert_disk, assert_sphere, fan


def orient_disk(triangles):
    """Orient a connected triangle disk from its actual edge incidences."""
    incidence = defaultdict(list)
    for i, row in enumerate(triangles):
        for a, b in cycle_edges(list(row)):
            incidence[frozenset((a, b))].append((i, a, b))
    signs, pending = {0: 1}, [0]
    adjacency = defaultdict(list)
    for uses in incidence.values():
        assert len(uses) in (1, 2)
        if len(uses) == 2:
            (i, a, b), (j, c, d) = uses
            multiplier = -1 if (a, b) == (c, d) else 1
            adjacency[i].append((j, multiplier))
            adjacency[j].append((i, multiplier))
    while pending:
        i = pending.pop()
        for j, multiplier in adjacency[i]:
            wanted = multiplier * signs[i]
            if j in signs:
                assert signs[j] == wanted
            else:
                signs[j] = wanted
                pending.append(j)
    assert len(signs) == len(triangles)
    return [
        row if signs[i] == 1 else (row[0], row[2], row[1])
        for i, row in enumerate(triangles)
    ]


def concatenate(paths, closed=False):
    answer = []
    for path in paths:
        assert len(path) >= 2
        if answer:
            assert answer[-1] == path[0]
            answer.extend(path[1:])
        else:
            answer.extend(path)
    if closed:
        assert answer[-1] == answer[0]
        answer.pop()
        assert len(answer) == len(set(answer))
    return answer


def child(index, window_lengths, run_lengths):
    rim, windows = polygon(index, window_lengths, run_lengths)
    q = len(windows)
    if q == 1:
        assert window_lengths[0] >= 2
    assert all(length >= 3 for length in run_lengths)
    core = f"O{index}"
    old_upper, old_lower = f"old.upper.{index}", f"old.lower.{index}"
    upper_back, lower_back = f"upper.back.{index}", f"lower.back.{index}"
    upper_tip, lower_tip = f"upper.tip.{index}", f"lower.tip.{index}"

    # Cone a two-fan sphere, then prepare its hemispheres independently.
    # The interior O-star and all lower-hemisphere cells are immutable.
    core_cells = fan_ball(rim, old_upper, core) + fan_ball(rim, old_lower, core)
    passive = (
        core_cells
        + [(upper_back,) + row for row in fan(rim, old_upper)]
        + [(lower_back,) + row for row in fan(rim, old_lower) + fan(rim, lower_tip)]
    )
    old = passive + fan_ball(rim, upper_tip, upper_back)
    before, _ = native(old)
    assert before.isBall() and len(old) == 6 * len(rim)
    check_daughter(before, old, upper_tip, rim, upper_back)
    check_daughter(before, old, lower_tip, rim, lower_back)

    central, peripherals, top = central_and_shields(rim, windows, index)
    cells = passive + [(upper_back,) + row for row in top]
    carved, _ = native(cells)
    assert carved.isBall() and len(cells) == len(old) + 4 * q
    check_daughter(carved, cells, f"C{index}", central, upper_back)
    check_daughter(carved, cells, lower_tip, rim, lower_back)
    for tip, cycle in peripherals:
        check_daughter(carved, cells, tip, cycle, upper_back)

    runs = [cycle[:-1] for _, cycle in peripherals]
    shields = [fan(cycle, tip) for tip, cycle in peripherals]
    data = [v for run in runs for v in run[1:-1]]
    assert data and len(data) == len(set(data))
    return {
        "index": index,
        "rim": rim,
        "windows": windows,
        "runs": runs,
        "data": data,
        "core": core,
        "core_cells": core_cells,
        "passive": passive,
        "old": old,
        "cells": cells,
        "upper_back": upper_back,
        "lower_back": lower_back,
        "lower_tip": lower_tip,
        "central": central,
        "lid": fan(central, f"C{index}"),
        "peripherals": peripherals,
        "shields": shields,
        "lower": fan(rim, lower_tip),
    }


def immutable_record(tri, cells, wanted):
    """Every map incident to a fixed O-star is compared literally."""
    positions = {tuple(row): i for i, row in enumerate(cells)}
    answer = []
    for row in wanted:
        i = positions[tuple(row)]
        for f in range(4):
            neighbour = tri.tetrahedron(i).adjacentTetrahedron(f)
            assert neighbour is not None
            j = neighbour.index()
            answer.append(
                (
                    tuple(row),
                    f,
                    tuple(cells[j]),
                    tuple(tri.tetrahedron(i).adjacentGluing(f)[k] for k in range(4)),
                )
            )
    return answer


def check_fixture(name, a_windows, a_runs, b_windows, b_runs):
    q = len(a_windows)
    assert q == len(a_runs) == len(b_windows) == len(b_runs)
    a, b = child(0, a_windows, a_runs), child(1, b_windows, b_runs)

    # minus[i]: a_i^- -> b_(i-1)^+.
    # plus[i]:  a_i^+ -> b_i^-.
    minus, plus = [], []
    for i in range(q):
        minus.append(
            [
                a["windows"][i][0],
                f"minus.{i}.0",
                f"minus.{i}.1",
                b["windows"][(i - 1) % q][-1],
            ]
        )
        plus.append(
            [a["windows"][i][-1], f"plus.{i}.0", f"plus.{i}.1", b["windows"][i][0]]
        )

    panels_a, panels_b, panel_charts = [], [], []
    for i in range(q):
        previous = (i - 1) % q
        following = (i + 1) % q
        b_shield = [b["windows"][previous][-1], f"M1.{previous}", b["windows"][i][0]]
        a_shield = [a["windows"][i][-1], f"M0.{i}", a["windows"][following][0]]
        rim_a = concatenate(
            [
                a["windows"][i],
                plus[i],
                list(reversed(b_shield)),
                list(reversed(minus[i])),
            ],
            closed=True,
        )
        rim_b = concatenate(
            [
                a_shield,
                minus[following],
                list(reversed(b["windows"][i])),
                list(reversed(plus[i])),
            ],
            closed=True,
        )
        panels_a.append(fan(rim_a, f"panel.A.{i}"))
        panels_b.append(fan(rim_b, f"panel.B.{i}"))
        panel_charts.extend([(f"panel.A.{i}", rim_a), (f"panel.B.{i}", rim_b)])

    side = [triangle for panel in panels_a + panels_b for triangle in panel]
    prism_boundary = a["lid"] + b["lid"] + side
    assert_sphere(prism_boundary)
    prism = [("prism.W",) + triangle for triangle in prism_boundary]
    prism_tri, _ = native(prism)
    assert prism_tri.isBall()
    total_window_length = sum(a_windows) + sum(b_windows)
    assert len(prism) == 2 * total_window_length + 20 * q

    cells = a["cells"] + b["cells"] + prism
    result, result_faces = native(cells)
    assert result.isBall()
    start_size = len(a["old"]) + len(b["old"])
    delta = 2 * total_window_length + 28 * q
    assert len(cells) == start_size + delta

    bank_a = (
        a["lower"]
        + [triangle for panel in panels_a for triangle in panel]
        + [triangle for shield in b["shields"] for triangle in shield]
    )
    bank_b = (
        b["lower"]
        + [triangle for panel in panels_b for triangle in panel]
        + [triangle for shield in a["shields"] for triangle in shield]
    )
    assert_disk(bank_a)
    assert_disk(bank_b)
    assert_sphere(bank_a + bank_b)
    assert {frozenset(t) for t in bank_a}.isdisjoint({frozenset(t) for t in bank_b})
    assert boundary_faces(result_faces) == {frozenset(t) for t in bank_a + bank_b}

    paths = []
    for i in range(q):
        following = (i + 1) % q
        paths.extend(
            [
                a["runs"][i],
                minus[following],
                b["runs"][i],
                list(reversed(plus[following])),
            ]
        )
    expected = concatenate(paths, closed=True)
    assert len(expected) == sum(a_runs) + sum(b_runs) + 6 * q
    oriented_a, oriented_b = orient_disk(bank_a), orient_disk(bank_b)
    actual_a = oriented_boundary(oriented_a)
    actual_b = oriented_boundary(oriented_b)
    direct, reverse = cyclic_signature(expected), cyclic_signature(expected[::-1])
    assert cyclic_signature(actual_a) in (direct, reverse)
    assert cyclic_signature(actual_b) in (direct, reverse)
    # The outward native boundary orientations are opposite on the equator.
    if native_boundary_sign(result, cells, oriented_a) == -1:
        actual_a.reverse()
    if native_boundary_sign(result, cells, oriented_b) == -1:
        actual_b.reverse()
    assert cyclic_signature(actual_a) == cyclic_signature(actual_b[::-1])

    # Data-site order has no reflection ambiguity: compare with the directed
    # child runs, all of which occur forward in the same equatorial word.
    data_names = set(a["data"] + b["data"])
    observed_data = [v for v in expected if v in data_names]
    expected_data = [
        v for i in range(q) for record in (a, b) for v in record["runs"][i][1:-1]
    ]
    assert observed_data == expected_data and len(observed_data) == len(data_names)

    for record in (a, b):
        old_tri, _ = native(record["old"])
        assert immutable_record(
            old_tri, record["old"], record["core_cells"]
        ) == immutable_record(result, cells, record["core_cells"])
        check_daughter(
            result, cells, record["lower_tip"], record["rim"], record["lower_back"]
        )
        for tip, cycle in record["peripherals"]:
            check_daughter(result, cells, tip, cycle, record["upper_back"])
        for site in record["data"]:
            before = physical_edge(old_tri, record["old"], record["core"], site)
            after = physical_edge(result, cells, record["core"], site)
            assert before.degree() == after.degree()
            assert not after.isBoundary()
    for tip, cycle in panel_charts:
        check_daughter(result, cells, tip, cycle, "prism.W")

    equatorial_edges = {frozenset(edge) for edge in cycle_edges(expected)}
    for arc in minus + plus:
        assert len(arc) == 4 and len(set(arc)) == 4
        for edge in cycle_edges(arc)[:-1]:
            assert frozenset(edge) in equatorial_edges
            assert physical_edge(result, cells, *edge).isBoundary()
        middle = frozenset(arc[1:3])
        uses_a = [t for t in bank_a if middle <= set(t)]
        uses_b = [t for t in bank_b if middle <= set(t)]
        assert len(uses_a) == len(uses_b) == 1
        assert any(v.startswith("panel.") for v in uses_a[0])
        assert any(v.startswith("panel.") for v in uses_b[0])

    # The marked data graph retains exactly two components. The new prism
    # contributes no marked data edge and creates no true vertex aliases.
    marked = [(record["core"], site) for record in (a, b) for site in record["data"]]
    graph = defaultdict(set)
    for u, v in marked:
        graph[u].add(v)
        graph[v].add(u)
    unseen, components = set(graph), []
    while unseen:
        component, todo = set(), deque([next(iter(unseen))])
        while todo:
            vertex = todo.popleft()
            if vertex in component:
                continue
            component.add(vertex)
            todo.extend(graph[vertex] - component)
        unseen -= component
        components.append(component)
    assert {frozenset(c) for c in components} == {
        frozenset([record["core"]] + record["data"]) for record in (a, b)
    }

    return {
        "name": name,
        "runs_per_child": q,
        "child_perimeters": [len(a["rim"]), len(b["rim"])],
        "break_window_lengths": [a_windows, b_windows],
        "old_tetrahedra": start_size,
        "new_tetrahedra": len(cells),
        "delta": delta,
        "prism_tetrahedra": len(prism),
        "data_sites": len(data_names),
        "equator_edges": len(expected),
        "ball": True,
        "both_banks_disks": True,
        "alternating_directed_runs": True,
        "literal_old_star_maps": True,
        "ready_lower_shield_and_side_tiles": True,
        "fresh_three_edge_equatorial_guards": 2 * q,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args()
    fixtures = [
        ("single_multi_edge_window", [2], [7], [3], [11]),
        ("two_runs", [1, 1], [3, 4], [1, 1], [5, 3]),
        ("three_unequal_runs", [1, 1, 1], [3, 19, 5], [1, 1, 1], [13, 4, 31]),
        ("long_single_runs", [3], [103], [2], [257]),
        ("three_long_runs", [1, 2, 1], [71, 5, 119], [2, 1, 3], [3, 97, 11]),
    ]
    results = [check_fixture(*fixture) for fixture in fixtures]
    if args.json:
        print(json.dumps(results, indent=2))
    else:
        for record in results:
            print(
                f"PASS {record['name']}: q={record['runs_per_child']} "
                f"{record['old_tetrahedra']} -> {record['new_tetrahedra']} tets, "
                f"delta={record['delta']}, sites={record['data_sites']}"
            )
        print(
            f"PASS {len(results)} native run splices, oriented equators, "
            "two disk banks, literal child stars and ready guarded side tiles."
        )


if __name__ == "__main__":
    main()
