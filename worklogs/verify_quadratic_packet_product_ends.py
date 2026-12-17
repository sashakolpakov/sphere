"""Verify constant-size permutation and subgroup certificates for the packet panel."""

from collections import defaultdict


def inverse(word):
    return word[::-1].swapcase()


def reduce_word(word):
    reduced = []
    for letter in word:
        if reduced and reduced[-1] == inverse(letter):
            reduced.pop()
        else:
            reduced.append(letter)
    return "".join(reduced)


CLOCK = "RSrs"  # Apply rho^-1, sigma^-1, rho, sigma, in that order.
ROWS = [
    [("Le", ""), ("Ue", ""), ("Ve", ""), ("Pe", "")],
    [("Lo", ""), ("Ue", ""), ("Vo", ""), ("Po", "")],
    [("Lo", ""), ("Uo", ""), ("Vo", "s"), ("Oo", "")],
    [("Le", CLOCK), ("Uo", ""), ("Ve", "s" + CLOCK), ("Oo", "r")],
    [("Ue", ""), ("Ue", CLOCK)],
    [("Po", ""), ("Pe", "R" + CLOCK)],
    [("Vo", ""), ("Ue", "")],
]
TAGS = ["-AE-", "-BE-", "-AX-", "-BX-", "DC", "--", "KK"]


def rotations():
    a, b, c, occurrence_words, tags = [], [], [], [], []
    by_role = defaultdict(list)
    for row, tag_row in zip(ROWS, TAGS, strict=True):
        start = len(a)
        for slot, ((role, word), tag) in enumerate(zip(row, tag_row, strict=True)):
            dart = start + slot
            by_role[role].append(dart)
            occurrence_words.append(word)
            tags.append(tag)
            a.append(start + (slot ^ 1))
            b.append(start + (slot + (1 if slot % 2 else -1)) % len(row))
            c.append(dart)

    shifts = [""] * len(c)
    for role, darts in by_role.items():
        if len(darts) > 2:
            tagged = {tags[dart]: dart for dart in darts}
            order = {"Ue": "AKBDC", "Vo": "EKX"}[role]
            darts = [tagged[tag] for tag in order]
        for dart, target in zip(darts, darts[1:] + darts[:1], strict=True):
            c[dart] = target
            shifts[dart] = reduce_word(occurrence_words[dart] + inverse(occurrence_words[target]))
    return a, b, c, shifts


def cycle_returns(permutation, shifts):
    unseen = set(range(len(permutation)))
    words = []
    while unseen:
        vertex = min(unseen)
        word = ""
        while vertex in unseen:
            unseen.remove(vertex)
            word = reduce_word(word + shifts[vertex])
            vertex = permutation[vertex]
        while word and word[0] == inverse(word[-1]):
            word = word[1:-1]
        words.append(word)
    return words


def component_words(first, second, shifts):
    graph = defaultdict(list)
    for dart in range(len(first)):
        for target, word in ((first[dart], ""), (second[dart], shifts[dart])):
            graph[dart].append((target, word))
            graph[target].append((dart, inverse(word)))
    unseen = set(graph)
    result = []
    while unseen:
        root = min(unseen)
        gauges = {root: ""}
        queue = [root]
        returns = set()
        for dart in queue:
            for target, shift in graph[dart]:
                word = reduce_word(gauges[dart] + shift)
                if target not in gauges:
                    gauges[target] = word
                    queue.append(target)
                else:
                    cycle = reduce_word(word + inverse(gauges[target]))
                    if cycle:
                        returns.add(min(cycle, inverse(cycle)))
        unseen.difference_update(queue)
        result.append((len(queue), sorted(returns)))
    return result


def fold(words):
    """Fold the rooted directed, letter-labelled bouquets of the given words."""
    edges = []
    next_vertex = 1
    for word in words:
        vertex = 0
        for index, letter in enumerate(word):
            target = 0
            if index + 1 != len(word):
                target = next_vertex
                next_vertex += 1
            edges.extend(((vertex, letter, target), (target, inverse(letter), vertex)))
            vertex = target
    parent = list(range(next_vertex))

    def representative(vertex):
        while parent[vertex] != vertex:
            parent[vertex] = parent[parent[vertex]]
            vertex = parent[vertex]
        return vertex

    while True:
        neighbours = {}
        changed = False
        for source, letter, target in edges:
            address = representative(source), letter
            target = representative(target)
            if address in neighbours:
                prior = representative(neighbours[address])
                if prior != target:
                    parent[target] = prior
                    changed = True
            else:
                neighbours[address] = target
        if not changed:
            break
    return {(representative(source), letter, representative(target))
            for source, letter, target in edges}


def clock_cycle(word):
    return any(word in shift + shift for shift in (CLOCK, inverse(CLOCK))) and len(word) == 4


def main():
    a, b, c, shifts = rotations()
    ac = [a[i] for i in c]
    bc = [b[i] for i in c]
    ab = [a[i] for i in b]
    counts = []
    for permutation in (ac, bc):
        words = cycle_returns(permutation, shifts)
        assert all(not word or clock_cycle(word) for word in words)
        counts.append((words.count(""), sum(map(bool, words))))
    assert counts == [(2, 2), (4, 2)]
    components = component_words(ab, ac, shifts)
    assert [size for size, _ in components] == [10, 11, 1]
    for _, words in components[:2]:
        folded = fold(words)
        assert len({source for source, _, _ in folded}) == 1
        assert {letter for _, letter, _ in folded} == set("rsRS")
        print("Full free-group first returns from", words)
    assert len(components[2][1]) == 1 and clock_cycle(components[2][1][0])
    print("Both positive-genus ends recover the two permutation generators.")


if __name__ == "__main__":
    main()
