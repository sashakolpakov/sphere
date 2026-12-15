"""Enumerate all two-tree registrations with both shore rotation groups S_p for p=3,5,7."""

import argparse
from collections import Counter, defaultdict
from itertools import permutations
from math import factorial, prod

from verify_tree_shore_positive_cycles import compose, cycles, inverse, native_table


def masks(permutation):
    return tuple(sum(1 << i for i in part) for part in cycles(permutation))


def canonical_tree(r, face):
    """Return the least red rotation in face order, and the chosen old-to-new labels."""
    n = len(r)
    order = [0]
    for _ in range(n - 1):
        order.append(face[order[-1]])
    best = None
    for _ in range(n):
        labels = inverse(order)
        rotation = tuple(labels[r[i]] for i in order)
        if best is None or rotation < best[0]:
            best = rotation, labels
        order = order[1:] + order[:1]
    return best


def full_symmetric(r, c):
    ident = tuple(range(len(r)))
    seen = {ident}
    frontier = [ident]
    for row in frontier:
        for generator in (c, r):
            other = compose(generator, row)
            if other not in seen:
                seen.add(other)
                frontier.append(other)
    return len(seen) == factorial(len(r))


def vertex_index(parts, n):
    return tuple(next(i for i, mask in enumerate(parts) if mask >> x & 1) for x in range(n))


def inner_splits(red, blue):
    """Name the red-end side of every edge cut with at least two vertices on either side."""
    n = len(red)
    red_count = max(red) + 1
    adjacency = [[] for _ in range(n + 1)]
    for r, b in zip(red, blue):
        b += red_count
        adjacency[r].append(b)
        adjacency[b].append(r)
    parent = [-1] * len(adjacency)
    order = [0]
    for i in order:
        for j in adjacency[i]:
            if j != parent[i]:
                parent[j] = i
                order.append(j)
    assert len(order) == len(adjacency)
    subtree = [1 << i for i in range(n + 1)]
    full = (1 << (n + 1)) - 1
    splits = set()
    for i in reversed(order[1:]):
        side = subtree[i]
        if 1 < side.bit_count() < n:
            splits.add(side if i < red_count else full ^ side)
        subtree[parent[i]] |= side
    return splits


def surviving_letters(rows, n):
    alive = (1 << n) - 1
    while True:
        before = alive
        for row in rows:
            letters = row & alive
            if letters and not letters & (letters - 1):
                alive ^= letters
        if before == alive or alive == 0:
            return alive


def rank_mod_two(rows):
    pivots = {}
    for x in rows:
        while x:
            bit = x.bit_length()
            if bit not in pivots:
                pivots[bit] = x
                break
            x ^= pivots[bit]
    return len(pivots)


def short_tietze(n, words):
    """Only remove a generator through a signed relation of length one or two."""
    rels = [tuple(i+1 for i in cycle) for word in words for cycle in cycles(word)]
    remaining = n
    while remaining:
        row = next((word for word in rels if len(word) == 1 or
                    (len(word) == 2 and abs(word[0]) != abs(word[1]))), None)
        if row is None:
            return False
        first = row[0]
        image = -row[1] if len(row) == 2 else 0
        reduced = []
        for word in rels:
            stack = []
            for x in word:
                if abs(x) == abs(first):
                    x = image if x == first else -image
                if not x:
                    continue
                if stack and stack[-1] == -x:
                    stack.pop()
                else:
                    stack.append(x)
            while len(stack) >= 2 and stack[-1] == -stack[0]:
                stack = stack[1:-1]
            if stack:
                reduced.append(tuple(stack))
        rels = reduced
        remaining -= 1
    return True


def run(n, all_native=False):
    ident = tuple(range(n))
    c = tuple((i + 1) % n for i in ident)
    perms = list(permutations(ident))
    rows = {q: masks(q) for q in perms}
    anchors = {}
    for r in perms:
        v = compose(c, r)
        if len(rows[r]) + len(rows[v]) != n + 1 or r != canonical_tree(r, c)[0]:
            continue
        if full_symmetric(r, c):
            anchors[r] = v
    totals = Counter()
    checks = Counter()
    maximum = Counter()
    witness = {}
    for r, v in anchors.items():
        rinv = inverse(r)
        red = vertex_index(rows[r], n)
        blue = vertex_index(rows[v], n)
        old_cuts = inner_splits(red, blue)
        per_pair = defaultdict(Counter)
        star_sets = defaultdict(set)
        white_name = {}
        split_cache = {}
        tree_total = 0
        for t in perms:
            tv = compose(t, v)
            w = compose(tv, inverse(t))
            if w not in white_name:
                face = compose(w, rinv)
                white_name[w] = canonical_tree(r, face) if len(rows[face]) == 1 else None
            if white_name[w] is None:
                continue
            tree_total += 1
            shape, rename = white_name[w]
            if shape not in anchors:
                continue
            record = per_pair[shape]
            record["candidates"] += 1
            parts = (rows[t], rows[tv], rows[compose(t, rinv)], rows[compose(t, c)])
            relations = sum(parts, ())
            g = (n + 1 - len(parts[0]) - len(parts[3])) // 2
            h = (n + 1 - len(parts[1]) - len(parts[2])) // 2
            alive = surviving_letters(relations, n)
            if not alive:
                sphere, method = True, "singleton"
            elif min(g, h) == 0:
                sphere, method = True, "surface"
            elif rank_mod_two(relations) < n:
                sphere, method = False, "homology"
            else:
                sphere, method = native_table(r, v, t).isSphere(), "native"
            checks[method, sphere] += 1
            if all_native and method != "native":
                assert sphere == native_table(r, v, t).isSphere()
            if not sphere:
                continue
            record["spheres"] += 1
            # A tuple of target star masks, using one canonical labelling on white.
            star_key = tuple(sum(1 << rename[i] for i in ident if part >> i & 1) for part in rows[r])
            star_key += tuple(sum(1 << rename[t[i]] for i in ident if part >> i & 1) for part in rows[v])
            star_sets[shape, "viable"].add(star_key)
            if min(g, h) == 0:
                continue
            record["both_positive"] += 1
            key = shape, star_key
            if key not in split_cache:
                white_red = tuple(red[t[i]] for i in ident)
                split_cache[key] = not (old_cuts & inner_splits(white_red, blue))
            if not split_cache[key]:
                continue
            record["unsplit_positive"] += 1
            star_sets[shape, "unsplit_bijections"].add(star_key)
            if alive:
                record["unsplit_core"] += 1
                if short_tietze(n, (t, tv, compose(t, rinv), compose(t, c))):
                    record["short_tietze"] += 1
                if "unsplit_core" not in witness:
                    witness["unsplit_core"] = (r, v, t, shape, g, h, alive.bit_count())
        expect = factorial(len(rows[r]) - 1) * factorial(len(rows[v]) - 1)
        expect *= prod(part.bit_count() for part in rows[r] + rows[v])
        assert tree_total == expect
        for shape, record in per_pair.items():
            for name in ("viable", "unsplit_bijections"):
                record[name] = len(star_sets[shape, name])
            totals.update(record)
            totals["pairs"] += 1
            for name, count in record.items():
                if maximum[name] < count:
                    maximum[name] = count
                    if name == "unsplit_bijections":
                        witness["best_pair"] = (r, shape, dict(record))
    print("sites", n, "templates", len(anchors), flush=True)
    print("totals", dict(sorted(totals.items())), flush=True)
    print("maxima per ordered tree pair", dict(sorted(maximum.items())), flush=True)
    print("classification", dict(sorted(checks.items())), flush=True)
    print("witness", witness, flush=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("size", nargs="*", type=int, default=[3, 5, 7])
    parser.add_argument("--all-native", action="store_true")
    opts = parser.parse_args()
    for size in opts.size:
        run(size, opts.all_native)
