"""Route length-one and length-two meridians for parallel angular switches.

Reads both actual polar words from verify_polar_switch_ports.py --words.
A JSON array of angular pairs supplied with --unanchored omits exactly those
bundle anchors. The union of their seed edges must be a forest. Alternatively
--trajectories realizes all regular seed words on one disk and all exceptional
seed words on the other. Output uses the checker's native north indexing.
"""

import argparse
import json
import sys
from collections import Counter, defaultdict, deque
from dataclasses import asdict, dataclass
from itertools import combinations

from find_one_letter_polar_certificate import from_json, signed


@dataclass(frozen=True)
class Curve:
    bundle: tuple
    phase: int
    pairs: tuple


def cross_or_share(first, second):
    a, b = sorted(first)
    c, d = sorted(second)
    return len({a, b, c, d}) != 4 or ((a < c < b) != (a < d < b))


def conflict(first, second):
    return any(cross_or_share(x, y) for x in first.pairs for y in second.pairs)


def prescribed_curves(data, unanchored):
    diagram = from_json(data)
    # Reading the south chart matches the common indexing E_t, R_t, even
    # when the matching itself will be drawn in the north copy.
    angular = {signed(port): port["upper"] for port in data["south"]}
    north = [signed(port) for port in data["north"]]
    bundles = defaultdict(list)
    omitted = []
    for number, positions in enumerate(diagram.positions):
        p, q = positions
        if angular[north[p]] > angular[north[q]]:
            p, q = q, p
        key = angular[north[p]], angular[north[q]]
        if key[0] == key[1]:
            raise ValueError("a switch must join different angular sheets")
        page, station = north[p][:2]
        order = (0, -station) if page == "E" else (1, station)
        bundles[key].append((order, p, q))
        if key in unanchored:
            omitted.append(number)
    if not unanchored <= bundles.keys():
        raise ValueError("an omitted angular pair is not a bundle of this input")
    if diagram.forest(omitted) is None:
        raise ValueError("the omitted bundle edges must form a forest on seeds")
    curves = []
    for key, bundle in sorted(bundles.items()):
        bundle.sort()
        assert len({order for order, _, _ in bundle}) == len(bundle)
        if key not in unanchored:
            _, p, q = bundle[0]
            curves.append(Curve(key, 0, ((p, q),)))
        for i in range(1, len(bundle)):
            _, p, q = bundle[i - 1]
            _, r, s = bundle[i]
            curves.append(Curve(key, i % 2, ((p, r), (q, s))))
    return curves


def route(curves):
    constraints = defaultdict(list)
    for curve in curves:
        constraints[curve.bundle]
        assert len(curve.pairs) < 2 or not cross_or_share(*curve.pairs)
    for a, b in combinations(curves, 2):
        if conflict(a, b):
            parity = 1 ^ a.phase ^ b.phase
            constraints[a.bundle].append((b.bundle, parity))
            constraints[b.bundle].append((a.bundle, parity))
    flip = {}
    for start in constraints:
        if start in flip:
            continue
        flip[start] = 0
        queue = deque([start])
        while queue:
            node = queue.popleft()
            for target, parity in constraints[node]:
                value = flip[node] ^ parity
                if target in flip:
                    if flip[target] != value:
                        return None
                else:
                    flip[target] = value
                    queue.append(target)
    output = {"north": {"pairs": []}, "south": {"pairs": []}}
    for curve in curves:
        side = ("north", "south")[curve.phase ^ flip[curve.bundle]]
        output[side]["pairs"].extend(curve.pairs)
    for matching in output.values():
        assert not any(cross_or_share(a, b) for a, b in combinations(matching["pairs"], 2))
    return output


def trajectory_state(data, page):
    """Double each switch of one page and join its consecutive seed passages."""
    native = [signed(port) for port in data["north"]]
    names = dict.fromkeys(port[:3] for port in native)
    multiplicities = [2 if name[0] == page else 0 for name in names]
    angular = {signed(port): port["upper"] for port in data["south"]}
    rows = defaultdict(list)
    index = 0
    for port in native:
        side, station, seeds, sign = port
        if side != page:
            continue
        before, after = seeds if sign == 1 else reversed(seeds)
        rows[angular[port]].append((station, index, before, after))
        index += 2
    # The native word can induce either orientation on the station intervals.
    for swap in range(2):
        first, last, joins = {}, {}, []
        for row in rows.values():
            row.sort()
            for previous, current in zip(row, row[1:]):
                if previous[0] == current[0] or previous[3] != current[2]:
                    raise ValueError("angular sheet does not carry a seed trajectory")
                joins.append((previous[1] + 1 - swap, current[1] + swap))
            _, start, initial_seed, _ = row[0]
            _, finish, _, final_seed = row[-1]
            if initial_seed in first or final_seed in last:
                raise ValueError("endpoint owner is repeated")
            first[initial_seed], last[final_seed] = start + swap, finish + 1 - swap
        if first.keys() != last.keys():
            raise ValueError("source and terminal seeds disagree")
        joins.extend((first[a], last[a]) for a in first)
        # Crossing-freeness also chooses which lane at a port runs north.
        partners = dict(joins + [(b, a) for a, b in joins])
        if len(partners) != index:
            raise ValueError("incomplete doubled page")
        stack = []
        for a in range(index):
            b = partners[a]
            if a < b:
                stack.append(b)
            elif not stack or stack.pop() != a:
                break
        else:
            return {"multiplicities": multiplicities, "pairs": joins}
    raise ValueError("the terminal closure does not match the polar disk order")


def trajectories(data):
    return {"north": trajectory_state(data, "R"), "south": trajectory_state(data, "E")}


def self_test():
    # For every length these test words have an antipodal crossing clique.
    # The alternating difference curves use at most two copies of any letter.
    from verify_polar_switch_ports import Port
    from check_polar_filling import disk_relators
    for length in range(1, 40):
        word = ([Port("R", j, (0, 1), 1, 0) for j in range(length)]
                + [Port("R", j, (0, 1), -1, 1) for j in range(length)])
        data = {"north": [asdict(p) for p in word], "south": [asdict(p) for p in word]}
        certificate = route(prescribed_curves(data, set()))
        assert certificate is not None
        names = {p.name(): p.station + 1 for p in word}
        relations = [r for disks in certificate.values() for r in disk_relators(word, names, disks)]
        assert len(relations) == length
        assert [set(map(abs, r)) for r in relations if len(r) == 1] == [{1}]
        assert sorted(tuple(sorted(map(abs, r))) for r in relations if len(r) == 2) == [
            (j, j + 1) for j in range(1, length)]
    print("Checked the signed matching readout at all bundle lengths 1 through 39.")
    from random import Random
    from verify_polar_switch_ports import extract
    from verify_terminal_slit_links import history

    def cyclic_class(word):
        forward = tuple(word)
        backward = tuple(-x for x in reversed(word))
        return min(w[i:] + w[:i] for w in (forward, backward) for i in range(len(w)))

    for depth in range(1, 6):
        for seed, rate in ((1, 0), (77, 0.3), (24, 1)):
            k = depth + 6
            owners, _, _ = history(3, k, depth, Random(seed), rate, synchronized=True)
            words = extract(3, k, depth, owners)
            data = {side: [asdict(port) for port in word] for side, word in words.items()}
            certificate = trajectories(data)
            names = {name: i for i, name in enumerate(dict.fromkeys(p.name() for p in words["north"]), 1)}
            for side, page in (("north", "R"), ("south", "E")):
                computed = disk_relators(words["north"], names, certificate[side])
                passages = defaultdict(list)
                for (s, station, (a, b)), letter in names.items():
                    if s == page:
                        passages[a].append((station, letter))
                        passages[b].append((station, -letter))
                expected = [[n for _, n in sorted(row)] for row in passages.values()]
                assert Counter(map(cyclic_class, computed)) == Counter(map(cyclic_class, expected))
    print("Checked the full page words from 15 Regina face tables, at depths 1 through 5.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("word", nargs="?", help="file containing both polar words")
    parser.add_argument("--unanchored", default="[]", help="JSON array of angular sheet pairs")
    parser.add_argument("--self-test", action="store_true")
    parser.add_argument("--trajectories", action="store_true", help="route both full page word systems")
    args = parser.parse_args()
    if args.self_test:
        self_test()
    elif not args.word:
        parser.error("supply the polar word JSON or --self-test")
    else:
        with open(args.word) as file:
            data = json.load(file)
        if args.trajectories:
            cert = trajectories(data)
        else:
            omitted = {tuple(sorted(pair)) for pair in json.loads(args.unanchored)}
            cert = route(prescribed_curves(data, omitted))
        print(json.dumps(cert))
        if cert is None:
            print("The prescribed adjacent-difference routes impose inconsistent pole parities.",
                  file=sys.stderr)
