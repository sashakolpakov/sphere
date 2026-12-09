"""Check two noncrossing meridian matchings on a synchronized terminal history.

The JSON certificate has north and south objects with a pairs array of disjoint
index pairs in the native north port order. Unused switches can be omitted.
For parallel copies, supply a multiplicities array indexed by switch in first
appearance order. Then pairs index the expanded word, and must cover it;
positive ends expand in increasing copy order and negative ends in reverse.
The port extractor's --words option prints the native order for the same seed.
"""

import argparse
import json
import random
from collections import defaultdict
from pathlib import Path

import regina

from verify_polar_switch_ports import extract, node_choices
from verify_terminal_slit_links import history


def disk_relators(ports, numbers, state):
    signed = [p.sign * numbers[p.name()] for p in ports]
    multiplicities = state.get("multiplicities")
    if multiplicities is None:
        ends = [(letter, 0) for letter in signed]
    else:
        if len(multiplicities) != len(numbers) or any(
            type(m) is not int or m < 0 for m in multiplicities
        ):
            raise ValueError("supply one nonnegative multiplicity per switch")
        ends = []
        for letter in signed:
            copies = range(multiplicities[abs(letter) - 1])
            for copy in copies if letter > 0 else reversed(copies):
                ends.append((letter, copy))

    partners = {}
    for a, b in state["pairs"]:
        if type(a) is not int or type(b) is not int or not (
            0 <= a < len(ends) and 0 <= b < len(ends)
        ):
            raise ValueError("disk endpoint out of range")
        if a == b or a in partners or b in partners:
            raise ValueError("each selected end needs one distinct disk partner")
        partners[a], partners[b] = b, a
    if multiplicities is not None and len(partners) != len(ends):
        raise ValueError("a parallel-copy state must match all declared ends")

    stack = []
    for point in sorted(partners):
        other = partners[point]
        if point < other:
            stack.append(other)
        elif not stack or stack.pop() != point:
            raise ValueError("the proposed disk chords cross")

    position = {end: i for i, end in enumerate(ends)}
    unused = set(partners)
    words = []
    while unused:
        start = next(iter(unused))
        point = start
        word = []
        while True:
            letter, copy = ends[point]
            opposite = position[-letter, copy]
            if opposite not in partners:
                raise ValueError("only one end of a switch arc was selected")
            unused.remove(point)
            unused.remove(opposite)
            word.append(letter)
            point = partners[opposite]
            if point == start:
                break
        words.append(word)
    return words


def seed_relators(numbers):
    at_seed = defaultdict(lambda: {"R": {}, "E": {}})
    for (page, station, (a, b)), index in numbers.items():
        for seed, letter in ((a, index), (b, -index)):
            levels = at_seed[seed][page]
            if station in levels:
                raise ValueError("overlapping transpositions at one station")
            levels[station] = letter
    relations = []
    for pages in at_seed.values():
        regular = [v for _, v in sorted(pages["R"].items())]
        exceptional = [v for _, v in sorted(pages["E"].items(), reverse=True)]
        relations.append(regular + [-v for v in exceptional])
    return relations


def verify(ports, certificate):
    names = dict.fromkeys(p.name() for p in ports)
    numbers = {name: i for i, name in enumerate(names, 1)}
    systems = [disk_relators(ports, numbers, certificate[side])
               for side in ("north", "south")]
    group = regina.GroupPresentation(len(numbers))
    for word in seed_relators(numbers) + systems[0] + systems[1]:
        relator = regina.GroupExpression()
        for letter in word:
            relator.addTermLast(abs(letter) - 1, 1 if letter > 0 else -1)
        group.addRelation(relator)
    group.simplify()
    return {
        "curves": [len(system) for system in systems],
        "switch_arc_copies": sum(len(word) for system in systems for word in system),
        "remaining_generators": group.countGenerators(),
        "sphere_certified": group.countGenerators() == 0,
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("certificate", type=Path)
    parser.add_argument("--period", type=int, default=4)
    parser.add_argument("--stations", type=int, default=9)
    parser.add_argument("--depth", type=int, default=3)
    parser.add_argument("--seed", type=int, default=17)
    parser.add_argument("--bypass-rate", type=float, default=0.15)
    parser.add_argument("--node-choices", help="JSON object of station lists indexed by binary heap node")
    args = parser.parse_args()
    if args.period < 3 or not 1 <= args.depth <= args.stations or not 0 <= args.bypass_rate <= 1:
        parser.error("use period >= 3, 1 <= depth <= stations, and a bypass rate in [0,1]")
    owners, _, _ = history(args.period, args.stations, args.depth, random.Random(args.seed),
                           args.bypass_rate, synchronized=True, prescribed=node_choices(args.node_choices))
    ports = extract(args.period, args.stations, args.depth, owners)["north"]
    try:
        result = verify(ports, json.loads(args.certificate.read_text()))
    except (ValueError, KeyError, TypeError) as error:
        parser.error(str(error))
    print(json.dumps(result))
