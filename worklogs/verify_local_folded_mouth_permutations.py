"""Enumerate small folded-mouth incidences and their block/ancestor token inverses."""

from collections import Counter
from itertools import combinations, permutations
from math import factorial, prod

from verify_folded_mouth_permutations import partitions


def verify_graph(degrees, perm):
    owners = [v for v, degree in enumerate(degrees) for _ in range(degree)]
    rotors = [-1] * len(perm)
    total = len(degrees)
    for edge in range(len(perm)):
        if rotors[edge] == -1:
            i = edge
            while rotors[i] == -1:
                rotors[i] = total
                i = perm[i]
            total += 1
    adjacency = [[] for _ in range(total)]
    for i, (u, v) in enumerate(zip(owners, rotors)):
        adjacency[u].append((v, i))
        adjacency[v].append((u, i))
    parents = {0: None}
    tree = set()

    def search(v):
        for w, edge in adjacency[v]:
            if w not in parents:
                parents[w] = v
                tree.add(edge)
                search(w)

    search(0)
    if len(parents) != total:
        return False
    deleted = sorted(set(range(len(perm))) - tree)
    if not deleted:
        return 0

    def ancestor(v, w):
        while parents[w] is not None:
            w = parents[w]
            if w == v:
                return True
        return False

    # Independently find blocks by generating all simple cycles, including 2-cycles.
    cycle_neighbours = [set() for _ in perm]

    def extend(v, target, blocked, path, vertices):
        if v == target:
            for i in path:
                cycle_neighbours[i].update(path)
            return
        for w, i in adjacency[v]:
            if i != blocked and w not in vertices:
                extend(w, target, blocked, path + [i], vertices | {w})

    for edge, (u, v) in enumerate(zip(owners, rotors)):
        extend(u, v, edge, [edge], {u})
    block = {}
    for edge in range(len(perm)):
        if edge not in block:
            stack = [edge]
            block[edge] = edge
            for i in stack:
                for other in cycle_neighbours[i]:
                    if other not in block:
                        block[other] = edge
                        stack.append(other)

    # The decoder sees only the partitions of incident tree edges at each vertex.
    same_block = {i: set() for i in tree}
    for neighbours in adjacency:
        for _, i in neighbours:
            if i in tree:
                same_block[i].update(k for _, k in neighbours if k in tree and block[k] == block[i])
    restored = {}
    for i in tree:
        if i not in restored:
            stack = [i]
            restored[i] = i
            for k in stack:
                for other in same_block[k]:
                    if other not in restored:
                        restored[other] = i
                        stack.append(other)
    assert {(i, k) for i in tree for k in tree if restored[i] == restored[k]} == {
        (i, k) for i in tree for k in tree if block[i] == block[k]
    }
    labels = []
    for i in deleted:
        ends = []
        for v in (owners[i], rotors[i]):
            choices = {restored[k] for _, k in adjacency[v] if k in tree and block[k] == block[i]}
            assert len(choices) == 1
            ends.append(choices.pop())
        assert ends[0] == ends[1]
        labels.append(ends[0])

    deeper_left = [ancestor(rotors[i], owners[i]) for i in deleted]
    for i, flag in zip(deleted, deeper_left):
        assert flag != ancestor(owners[i], rotors[i])
    heights = [sum(ancestor(w, v) for w in parents) for v in parents]
    ancestor_load = Counter(rotors[i] if flag else owners[i] for i, flag in zip(deleted, deeper_left))
    block_choices = depth_choices = 0
    for slots in permutations(range(len(deleted))):
        block_choices += all(labels[a] == labels[b] for a, b in enumerate(slots))
        good = True
        for a, b in enumerate(slots):
            left, right = owners[deleted[a]], rotors[deleted[b]]
            if deeper_left[a] != deeper_left[b]:
                good = False
                break
            if not (ancestor(right, left) if deeper_left[a] else ancestor(left, right)):
                good = False
                break
        depth_choices += good
    assert block_choices == prod(factorial(n) for n in Counter(labels).values())
    assert 1 <= depth_choices <= max(heights) ** len(deleted) * prod(
        factorial(n) for n in ancestor_load.values()
    )

    sphere = list(range(len(perm)))
    target_anchor = {}
    for i in tree:
        x = perm[i]
        while x not in tree:
            target_anchor[x] = i
            x = perm[x]
        sphere[i] = x

    def component_labels(n, edges):
        labels = list(range(n))
        for u, v in edges:
            old, new = labels[u], labels[v]
            if old != new:
                labels = [new if label == old else label for label in labels]
        return labels

    tree_degrees = Counter(rotors[i] for i in tree)
    possible = [i for i in tree if tree_degrees[rotors[i]] >= 2]
    tested_sectors = 0
    for k in range(min(2, len(possible)) + 1):
        for cuts in combinations(possible, k):
            if len({rotors[i] for i in cuts}) != k:
                continue
            sectors = component_labels(total, ((owners[i], rotors[i]) for i in tree if i not in cuts))
            cut_faces = {i for i, end in enumerate(sphere) if i in cuts or end in cuts}
            assert len(cut_faces) == 2 * k
            dual = component_labels(len(degrees), ((owners[i], owners[end]) for i, end in enumerate(sphere)
                                                   if i not in cut_faces))
            for i in range(len(degrees)):
                for other in range(len(degrees)):
                    assert (dual[i] == dual[other]) == (sectors[i] == sectors[other])
            for i in deleted:
                anchor = target_anchor[i]
                bank = sphere[anchor] if anchor in cuts else anchor
                assert sectors[owners[bank]] == sectors[rotors[i]]
                assert (dual[owners[i]] == dual[owners[bank]]) == (sectors[owners[i]] == sectors[rotors[i]])
            tested_sectors += 1
    return tested_sectors


def main():
    checked = sectors = 0
    for b in range(1, 7):
        for degrees in partitions(b):
            for perm in permutations(range(b)):
                count = verify_graph(degrees, perm)
                sectors += count
                checked += bool(count)
    print(f"{checked} connected positive-rank graphs, {sectors} blind sector partitions through six mouths")


if __name__ == "__main__":
    main()
