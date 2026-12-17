"""Count sphere matchings by first enumerating their planar cubic maps."""
import argparse
import json
import subprocess
import tempfile
from collections import Counter
from fractions import Fraction
from functools import cache
from itertools import product
from math import factorial
from pathlib import Path

from regina import engine as regina

from verify_simultaneous_cube_insertions import material


@cache
def trees(size, slots):
    if size == 0:
        return (None,)
    result = []

    def fill(parts, remaining):
        if len(parts) == slots:
            if remaining == 0:
                result.extend(product(*(trees(n, 2) for n in parts)))
            return
        for n in range(remaining + 1):
            fill((*parts, n), remaining - n)

    fill((), size - 1)
    return tuple(result)


@cache
def disk_matchings(size):
    if size == 0:
        return ((),)
    result = []
    for mate in range(1, size, 2):
        for inside in disk_matchings(mate - 1):
            for outside in disk_matchings(size - mate - 1):
                result.append(((0, mate), *((i + 1, j + 1) for i, j in inside),
                               *((i + mate + 1, j + mate + 1) for i, j in outside)))
    return tuple(result)


def rotation(n):
    return tuple(i - i % 3 + (i + 1) % 3 for i in range(3 * n))


def tree_ports(tree, u):
    s = []

    def build(branch, first_slot):
        root = len(s)
        s.extend([-1] * 3)
        for slot, child in enumerate(branch, first_slot):
            if child is not None:
                down = build(child, 1)
                s[root + slot], s[down] = down, root + slot
        return root

    build(tree, 0)
    first = s.index(-1)
    boundary = []
    dart = first
    while True:
        boundary.append(dart)
        dart = u[dart]
        while s[dart] != -1:
            dart = u[s[dart]]
        if dart == first:
            break
    assert len(boundary) == s.count(-1)
    return s, boundary


def rooted_code(u, s, root):
    index = {root: 0}
    queue = [root]
    code = []
    for i in queue:
        for other in (u[i], s[i]):
            if other not in index:
                index[other] = len(queue)
                queue.append(other)
            code.append(index[other])
    return bytes(code)


@cache
def connected_maps(n):
    u = rotation(n)
    seen = set()
    result = []
    for tree in trees(n, 3):
        partial, boundary = tree_ports(tree, u)
        for filling in disk_matchings(len(boundary)):
            s = partial.copy()
            for i, j in filling:
                a, b = boundary[i], boundary[j]
                s[a], s[b] = b, a
            if rooted_code(u, s, 0) in seen:
                continue
            codes = Counter(rooted_code(u, s, i) for i in range(3 * n))
            seen.update(codes)
            code = min(codes)
            result.append((code, codes[code]))
    return tuple(sorted(result))


def all_maps(n):
    catalog = [entry for size in range(2, n + 1, 2) for entry in connected_maps(size)]

    def choose(remaining, start, parts):
        if not remaining:
            yield parts
            return
        for i in range(start, len(catalog)):
            code, aut = catalog[i]
            size = len(code) // 6
            if size > remaining:
                break
            yield from choose(remaining - size, i, (*parts, (code, aut)))

    for parts in choose(n, 0, ()):
        u, s = [], []
        symmetries = 1
        for (code, aut), copies in Counter(parts).items():
            symmetries *= factorial(copies) * aut ** copies
            for _ in range(copies):
                offset = len(u)
                u.extend(offset + i for i in code[::2])
                s.extend(offset + i for i in code[1::2])
        yield tuple(u), tuple(s), symmetries, len(parts)


def presentation_status(rank, words):
    group = regina.GroupPresentation(rank)
    for row in words:
        word = regina.GroupExpression()
        for letter in row:
            word.addTermLast(abs(letter) - 1, 1 if letter > 0 else -1)
        group.addRelation(word)
    group.simplify()
    if not group.countGenerators():
        return True
    if not group.abelianisation().isTrivial():
        return False
    return None


def count(size, executable):
    darts = 12 * size
    triples = 4 * size
    stock = list(all_maps(triples))
    cache = {}
    success = Counter()
    tested = Counter()
    checked = set()
    subtotals = {}
    fallback = 0
    pairings = factorial(triples) // (2 ** (triples // 2) * factorial(triples // 2))
    choices = pairings * 3 ** (triples // 2)
    with tempfile.TemporaryFile(mode="w+") as source:
        for u, s, _, _ in stock:
            print(darts, *u, *s, file=source)
        source.seek(0)
        with subprocess.Popen([executable], stdin=source, stdout=subprocess.PIPE,
                              text=True) as child:
            for line in child.stdout:
                record = json.loads(line)
                i = record["map"]
                if record.get("done"):
                    assert i not in subtotals
                    assert record["enumerated"] == choices
                    assert tested[i] + record["positive_binary_rank"] == record["connected"]
                    subtotals[i] = record
                    continue
                u, s, _, _ = stock[i]
                key = record["rank"], tuple(map(tuple, record["relators"]))
                if key not in cache:
                    status = presentation_status(*key)
                    if status is None:
                        status = material((s, u, record["v"])).isSphere()
                        fallback += 1
                    cache[key] = status
                status = cache[key]
                if (i, status) not in checked:
                    assert status == material((s, u, record["v"])).isSphere()
                    checked.add((i, status))
                tested[i] += record["multiplicity"]
                if status:
                    success[i] += record["multiplicity"]
            assert child.wait() == 0
    assert len(subtotals) == len(stock)
    classes = sum(Fraction(darts * success[i], aut) for i, (_, _, aut, _) in enumerate(stock))
    for components in sorted(set(x[3] for x in stock)):
        winners = [i for i, item in enumerate(stock) if item[3] == components]
        best = max(success[i] for i in winners)
        classes_at_one_map = max(Fraction(darts * success[i], stock[i][2]) for i in winners)
        print("components", components, "best named registrations", best,
              "max rooted classes at one map", classes_at_one_map)
    centralizer = 6 ** (2 * size - 1) * factorial(2 * size - 1)
    assert classes.denominator == 1
    assert classes == {1: 373, 2: 1365037}[size]
    print(f"N={size}: {len(stock)} planar templates, {choices} pairings per template")
    print("Connected plane-template registrations", sum(r["connected"] for r in subtotals.values()))
    print("Binary-rank-zero registrations", sum(tested.values()), "sphere registrations", sum(success.values()))
    print("Distinct reduced presentations tested", len(cache), "recognition fallbacks", fallback)
    print("Named sphere matchings", classes * centralizer, "sphere conjugacy classes", classes)
    print("Sphere classes by number of planar components",
          {k: str(sum(Fraction(darts * success[i], aut) for i, (_, _, aut, components)
                      in enumerate(stock) if k == components)) for k in sorted(set(x[3] for x in stock))})


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("enumerator", type=Path, help="compiled count_face_chart_matchings executable")
    parser.add_argument("sizes", nargs="*", type=int, default=[1, 2])
    args = parser.parse_args()
    for size in args.sizes:
        if size not in (1, 2):
            parser.error("the matching enumerator supports N=1 and N=2")
        count(size, args.enumerator.resolve())
