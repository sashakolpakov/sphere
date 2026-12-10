"""Price one explicit alternating-run ball-splice tree construction.

The input is a named word from verify_bounded_run_shuffle_words.  Its final
site indices are immutable clock labels.  Each hemisphere is an ordered
tile tree: a positive integer is an adjacent tile, ~i is site i, and zero
is a temporary unglued hinge.  Every list is a cyclic boundary rotation.

At each binary alphabet merge, select a hemisphere in each child, carve
the minimal subtree containing its run-end windows, and retain every
nonempty cyclic gap as a shielding tile.  Insert those tiles on the other
child's untouched hemisphere with the alternating-run annulus convention.
Both resulting tree contours must equal the actual merged site sequence.

This computes a CONSTRUCTIVE UPPER PRICE for this policy, not a lower bound
on the optimal geometric cost.  Reported units are n + sum(subtree sizes)
+ sum(run windows); no tetrahedron constant or native topology is tested.
The default contains exhaustive small source checks and two larger exact
profiles.  Profiles are individual deterministic sources, not a theorem
about typical or worst-case cost.  Standard library; no files are written.

Examples:
  python3 -B worklogs/price_sparse_run_splice_trees.py
  python3 -B worklogs/price_sparse_run_splice_trees.py --depths 4,6,8
  python3 -B worklogs/price_sparse_run_splice_trees.py --depths 5 --scale 2 \
      --variant independent --pattern alternating --policy first
  python3 -B worklogs/price_sparse_run_splice_trees.py --depths 2 --scale 1 \
      --variant complementary --code 0,1,1,0
"""

from __future__ import annotations

import argparse
import json
from collections import Counter
from itertools import count, groupby, product

from verify_bounded_run_shuffle_words import Config, generate, inverse


class Bank:
    """A plane tree of tiles with sites in its oriented boundary contour."""

    def __init__(self, sites, identifiers):
        self.identifiers = identifiers
        self.cells = {next(identifiers): [~site for site in sites]}

    def check(self, sites):
        """Check the literal tree, all reciprocal sides, and its full contour."""
        cells = self.cells
        assert cells and all(cells.values())
        markers = []
        directed_edges = 0
        for vertex, rotation in cells.items():
            assert len(rotation) == len(set(rotation))
            for entry in rotation:
                assert entry != 0, "an unglued shielding hinge survived"
                if entry < 0:
                    markers.append(~entry)
                else:
                    assert entry != vertex and cells[entry].count(vertex) == 1
                    directed_edges += 1
        assert Counter(markers) == Counter(sites)
        assert len(markers) == len(set(markers))
        root = min(cells)
        reached, pending = {root}, [root]
        for vertex in pending:
            for other in cells[vertex]:
                if other > 0 and other not in reached:
                    reached.add(other)
                    pending.append(other)
        assert len(reached) == len(cells)
        assert directed_edges == 2 * (len(cells) - 1)

        # Walk each directed side and each site exactly once.  Crossing a
        # side continues just AFTER its reciprocal entry in the next tile.
        vertex, slot = root, 0
        contour, states = [], set()
        for _ in range(sum(map(len, cells.values()))):
            assert (vertex, slot) not in states
            states.add((vertex, slot))
            entry = cells[vertex][slot]
            slot = (slot + 1) % len(cells[vertex])
            if entry < 0:
                contour.append(~entry)
            else:
                old = vertex
                vertex = entry
                slot = (cells[vertex].index(old) + 1) % len(cells[vertex])
        assert (vertex, slot) == (root, 0)
        start = contour.index(sites[0])
        assert contour[start:] + contour[:start] == list(sites)

    def subtree(self, cuts, edge_check_limit):
        """Union of owner-to-root paths; independently verify by edge cuts."""
        owners = {v for v, ring in self.cells.items() if cuts.intersection(ring)}
        assert owners and sum(
            x in cuts for ring in self.cells.values() for x in ring
        ) == len(cuts)
        root = min(owners)
        parent, order = {root: None}, [root]
        for vertex in order:
            for other in self.cells[vertex]:
                if other > 0 and other != parent[vertex]:
                    assert other not in parent
                    parent[other] = vertex
                    order.append(other)
        assert len(order) == len(self.cells)
        selected = set(owners)
        for vertex in reversed(order[1:]):
            if vertex in selected:
                selected.add(parent[vertex])

        checked = len(self.cells) <= edge_check_limit
        if checked:
            # Separate traversal for EVERY edge, without the parent paths.
            # It belongs iff deleting it leaves owners on both sides.
            expected, edge_count = set(owners), 0
            for a, ring in self.cells.items():
                for b in ring:
                    if b <= a:
                        continue
                    reached, pending = {a}, [a]
                    for vertex in pending:
                        for other in self.cells[vertex]:
                            if other <= 0 or {vertex, other} == {a, b}:
                                continue
                            if other not in reached:
                                reached.add(other)
                                pending.append(other)
                    if owners.intersection(reached) and owners.difference(reached):
                        expected.update((a, b))
                        edge_count += 1
            assert selected == expected
            assert len(selected) == 1 + edge_count
        return selected, int(checked)

    def carve(self, subtree, cuts):
        """Remove the subtree and cuts; return ordered shielding-gap hinges.

        For every marked occurrence (an internal side or a selected site),
        store the gap after it.  The next occurrence either crosses an
        internal side or stays at a site.  This traces the subtree contour.
        Each nonempty gap retains its old order and has a fresh hinge FIRST.
        """
        gaps, following = {}, {}
        for vertex in sorted(subtree):
            ring = self.cells[vertex]
            marks = [i for i, x in enumerate(ring) if x in subtree or x in cuts]
            assert marks
            for j, i in enumerate(marks):
                k = marks[(j + 1) % len(marks)]
                key, nxt = (vertex, ring[i]), ring[k]
                gaps[key] = ring[i + 1 : k] if i < k else ring[i + 1 :] + ring[:k]
                following[key] = (nxt, vertex) if nxt > 0 else (vertex, nxt)

        first = min(key for key in gaps if key[1] < 0)
        current, visited, after_cut = first, set(), {}
        targets = None
        for _ in range(len(gaps)):
            assert current not in visited
            visited.add(current)
            vertex, marker = current
            if marker < 0:
                assert marker in cuts and marker not in after_cut
                targets = after_cut[marker] = []
            contents = gaps[current]
            if contents:
                shield = next(self.identifiers)
                self.cells[shield] = [0, *contents]
                targets.append(shield)
                for other in contents:
                    if other > 0:
                        assert other not in subtree
                        ring = self.cells[other]
                        ring[ring.index(vertex)] = shield
            current = following[current]
        assert current == first and set(after_cut) == cuts
        for vertex in subtree:
            del self.cells[vertex]
        return after_cut

    def insert(self, carved, gaps, assignments):
        """Insert the other child's ordered gaps at retained run-end sites.

        assignment[cut] = (preceding_other_cut, ending_other_cut).
        The new annulus tile has rotation [old owner, cut, gap hinges, end].
        Thus the untouched child's next run follows the other child's end.
        """
        assert self.identifiers is carved.identifiers
        assert self.cells.keys().isdisjoint(carved.cells)
        self.cells.update(carved.cells)
        owners = {
            x: v for v, ring in self.cells.items() for x in ring if x in assignments
        }
        assert set(owners) == set(assignments)
        used_hinges = set()
        for cut, (after, end) in assignments.items():
            old_owner = owners[cut]
            tile = next(self.identifiers)
            hinges = gaps[after]
            self.cells[tile] = [old_owner, cut, *hinges, end]
            ring = self.cells[old_owner]
            ring[ring.index(cut)] = tile
            for shield in hinges:
                assert shield not in used_hinges and self.cells[shield][0] == 0
                used_hinges.add(shield)
                self.cells[shield][0] = tile
        assert used_hinges == {v for shields in gaps.values() for v in shields}


def price(config, parameters, policy="min", edge_check_limit=48):
    """Run the construction on this exact source, checking every merge."""
    word = generate(config, parameters)
    assert inverse(config, word) == tuple(parameters)
    identifiers = count(1)
    groups = []
    for letter in range(config.letters):
        sites = [i for i, x in enumerate(word) if x == letter]
        banks = [Bank(sites, identifiers), Bank(sites, identifiers)]
        for bank in banks:
            bank.check(sites)
        groups.append((sites, banks))
    levels, edge_checks, merges = [], 0, 0
    for level in range(1, config.depth + 1):
        outputs = []
        fee = windows = tiles = 0
        for (a_sites, a_banks), (b_sites, b_banks) in zip(groups[::2], groups[1::2]):
            sequence = sorted(a_sites + b_sites)
            a_set = set(a_sites)
            runs = [
                (side, list(items))
                for side, items in groupby(
                    sequence, key=lambda site: int(site not in a_set)
                )
            ]
            assert all(side == i % 2 for i, (side, _) in enumerate(runs))
            assert all(
                config.scale <= len(sites) <= 2 * config.scale for _, sites in runs
            )
            a_cuts = [~sites[-1] for side, sites in runs if side == 0]
            b_cuts = [~sites[-1] for side, sites in runs if side == 1]
            assert len(a_cuts) == len(b_cuts)

            def split(banks, ordered_cuts):
                nonlocal edge_checks
                cuts = set(ordered_cuts)
                requests = [bank.subtree(cuts, edge_check_limit) for bank in banks]
                edge_checks += sum(checked for _, checked in requests)
                chosen = (
                    int(len(requests[1][0]) < len(requests[0][0]))
                    if policy == "min"
                    else 0
                )
                subtree = requests[chosen][0]
                gaps = banks[chosen].carve(subtree, cuts)
                return banks[1 - chosen], banks[chosen], gaps, len(subtree)

            a_outer, a_carved, a_gaps, a_price = split(a_banks, a_cuts)
            b_outer, b_carved, b_gaps, b_price = split(b_banks, b_cuts)
            a_outer.insert(
                b_carved,
                b_gaps,
                {x: (b_cuts[i - 1], b_cuts[i]) for i, x in enumerate(a_cuts)},
            )
            b_outer.insert(
                a_carved,
                a_gaps,
                {
                    x: (a_cuts[i], a_cuts[(i + 1) % len(a_cuts)])
                    for i, x in enumerate(b_cuts)
                },
            )
            a_outer.check(sequence)
            b_outer.check(sequence)
            assert a_outer.cells.keys().isdisjoint(b_outer.cells)
            outputs.append((sequence, [a_outer, b_outer]))
            fee += a_price + b_price
            windows += len(a_cuts) + len(b_cuts)
            tiles += len(a_outer.cells) + len(b_outer.cells)
            merges += 1
        groups = outputs
        levels.append(
            {
                "level": level,
                "subtree_price": fee,
                "run_windows": windows,
                "remaining_tiles": tiles,
            }
        )
    assert len(groups) == 1 and groups[0][0] == list(range(config.length))
    assert merges == config.letters - 1
    assert sum(row["run_windows"] for row in levels) == config.runs
    total = sum(row["subtree_price"] for row in levels)
    return {
        "L": config.depth,
        "s": config.scale,
        "B": config.copies,
        "variant": config.variant,
        "policy": policy,
        "n": config.length,
        "subtree_price": total,
        "run_windows": config.runs,
        "upper_price_units": config.length + total + config.runs,
        "price_per_site": round(total / config.length, 6),
        "edge_split_crosschecks": edge_checks,
        "merges": merges,
        "levels": levels,
    }


def source_parameters(config, pattern):
    s = config.scale
    if pattern == "zero":
        return (0,) * config.dimensions
    if pattern == "max":
        return (s,) * config.dimensions
    if pattern == "alternating":
        return tuple(s * (i % 2) for i in range(config.dimensions))
    if pattern == "ramp":
        return tuple(i % (s + 1) for i in range(config.dimensions))
    assert pattern == "mixed"
    # Fixed arithmetic input, used only for reproducible individual profiles.
    return tuple(
        ((i + 1) * 2654435761 ^ ((i + 1) >> 3)) % (s + 1)
        for i in range(config.dimensions)
    )


def exhaustive_small(edge_check_limit):
    cases = merges = checks = 0
    for depth, scale in ((1, 1), (1, 2), (2, 1)):
        for variant in ("independent", "complementary"):
            config = Config(depth, scale, 1, variant)
            for code in product(range(scale + 1), repeat=config.dimensions):
                for policy in ("min", "first"):
                    row = price(config, code, policy, edge_check_limit)
                    cases += 1
                    merges += row["merges"]
                    checks += row["edge_split_crosschecks"]
    return {
        "exhaustive_policy_runs": cases,
        "checked_merges": merges,
        "edge_split_crosschecks": checks,
    }


def main():
    parser = argparse.ArgumentParser(
        description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter
    )
    parser.add_argument("--depths", help="comma-separated profile depths; default: 3")
    parser.add_argument("--scale", type=int, help="default: the profile depth")
    parser.add_argument("--copies", type=int, default=1)
    parser.add_argument(
        "--variant", choices=("both", "independent", "complementary"), default="both"
    )
    parser.add_argument(
        "--pattern",
        choices=("zero", "max", "alternating", "ramp", "mixed"),
        default="mixed",
    )
    parser.add_argument("--policy", choices=("min", "first"), default="min")
    parser.add_argument(
        "--edge-check-limit",
        type=int,
        default=48,
        help="independently edge-cut every requested tree up to this size",
    )
    parser.add_argument("--code", help="one explicit comma-separated parameter vector")
    parser.add_argument(
        "--exhaustive", action="store_true", help="also run small exhaustive suite"
    )
    args = parser.parse_args()
    if args.depths is None or args.exhaustive:
        print(json.dumps(exhaustive_small(args.edge_check_limit), sort_keys=True))
    depths = [int(x) for x in (args.depths or "3").split(",")]
    if args.code is not None and (len(depths) != 1 or args.variant == "both"):
        parser.error("--code requires one depth and one explicit variant")
    for depth in depths:
        for variant in ("independent", "complementary"):
            if args.variant not in ("both", variant):
                continue
            config = Config(
                depth, depth if args.scale is None else args.scale, args.copies, variant
            )
            parameters = (
                tuple(int(x) for x in args.code.split(","))
                if args.code is not None
                else source_parameters(config, args.pattern)
            )
            row = price(config, parameters, args.policy, args.edge_check_limit)
            row["source"] = "explicit" if args.code is not None else args.pattern
            print(json.dumps(row, sort_keys=True))
    print(
        "PASS: both oriented contours after every merge; prices concern this construction only."
    )


if __name__ == "__main__":
    main()
