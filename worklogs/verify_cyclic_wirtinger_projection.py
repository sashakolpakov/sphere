"""Check the visible naked forest and the common-pole rule under arbitrary projections."""

from collections import defaultdict
from itertools import combinations
from random import Random


def atom(root, word):
    return [(v, False) for v in word] + [(root, True)] + [(-v, False) for v in reversed(word)]


def marked_forest(size, random):
    rows = []
    seeds = [1]
    for i in range(2, size + 1):
        if i < size and random.randrange(5) == 0:
            seeds.append(i)
            continue
        parent = random.randrange(1, i)
        # Each edge chooses its two conjugators and both signs independently.
        words = []
        for root in (parent, i):
            w = [random.choice((-1, 1)) * random.randrange(1, size + 1)
                 for _ in range(random.randrange(6))]
            words.append(atom(random.choice((-1, 1)) * root, w))
        rows.append((words[0] + words[1], {len(words[0]) - 1, len(words[0] + words[1]) - 1}))
    return rows, seeds


def verify_projection(rows, installed):
    naked = defaultdict(set)
    links = defaultdict(list)
    originals = defaultdict(set)
    survivors = set()
    for tag, (row, boundaries) in enumerate(rows):
        roots = [abs(v) for v, target in row if target]
        originals[roots[0]].add(roots[1])
        originals[roots[1]].add(roots[0])
        kept = [i for i, (v, _) in enumerate(row) if abs(v) not in installed]
        if not kept:
            continue
        for q, i in enumerate(kept):
            j = kept[(q + 1) % len(kept)]
            width = (j - i) % len(row) or len(row)
            count = sum((i + d) % len(row) in boundaries for d in range(width))
            x, tx = row[i]
            y, ty = row[j]
            # A turn from x to y joins the poles -x and +y.
            if tx and ty and count == 1:
                assert len(kept) == 2
                naked[-x].add(y)
                naked[y].add(-x)
            if tx:
                survivors.add(abs(x))
                links[-x].append((tag, i, y, tx and ty and count == 1))
            if ty:
                survivors.add(abs(y))
                links[y].append((tag, j, -x, tx and ty and count == 1))
    for root in survivors:
        for start in (root, -root):
            frontier = [start]
            visited = {start}
            while frontier:
                x = frontier.pop()
                for y in naked[x] - visited:
                    visited.add(y)
                    frontier.append(y)
            assert all(-x not in visited for x in visited)
            found = False
            for y in visited:
                for tag, target, other, crossed in links[y]:
                    if crossed:
                        continue
                    # The decoder marks this terminal. The oracle answers with
                    # one local dart at the common neighbour, if not a singleton.
                    matches = [neighbour for source, t, neighbour, _ in links[-y]
                               if (source, t) == (tag, target)]
                    assert len(matches) == 1
                    assert matches[0] == other or (other == -y and matches[0] == y)
                    found = True
            assert found


if __name__ == "__main__":
    random = Random(33201)
    cases = 0
    for size in range(2, 10):
        for _ in range(45):
            rows, seeds = marked_forest(size, random)
            other = sorted(set(range(1, size + 1)) - set(seeds))
            for count in range(len(other) + 1):
                for extra in combinations(other, count):
                    verify_projection(rows, set(seeds) | set(extra))
                    cases += 1
    print("Verified signed turn and terminal logic on", cases, "projections.")
