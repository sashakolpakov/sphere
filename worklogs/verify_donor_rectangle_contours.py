"""Count reduced inclusive-basis letters and turns by southwest rectangle recursion."""

from collections import Counter
from functools import cache
from itertools import pairwise, permutations

import networkx as nx
from verify_dual_portal_cocore_words import evaluate
from verify_dynamic_portal_packets import inverse, multiply


def ends(first, second):
    """-first is the terminal germ and second is the initial germ."""
    return tuple(sorted((-first, second)))


class RectangleWords:
    def __init__(self, values):
        if sorted(values) != list(range(len(values))):
            raise ValueError("expected a permutation of zero through n-1")
        self.values = tuple(values)
        self.rules = {}
        self.summary = {}
        self.occurrences = Counter()

    def build(self, rectangle):
        """Inclusive prefix bounds are expressed as half-open inequalities."""
        if rectangle in self.summary:
            return
        time, ceiling = rectangle
        maxima = []
        for t in reversed(range(time)):
            v = self.values[t]
            if v < ceiling and (not maxima or v > self.values[maxima[-1]]):
                maxima.append(t)
        maxima.reverse()
        parts = []
        for i, t in enumerate(maxima):
            if i:
                corner = (maxima[i - 1] + 1, self.values[t] + 1)
                self.build(corner)
                if self.summary[corner][0]:
                    parts.append(corner)
            parts.append(t + 1)
        self.rules[rectangle] = parts
        length = sum(1 if isinstance(x, int) else self.summary[x][0] for x in parts)
        first, last = (parts[0], parts[-1]) if parts else (0, 0)
        self.summary[rectangle] = length, first, last

    def strict(self):
        return list(enumerate(self.values))

    def traffic(self):
        """Propagate query multiplicities through the shared expression graph."""
        uses = Counter(self.strict())
        for q in self.strict():
            self.build(q)
        turns = Counter()
        self.occurrences.clear()
        # Both coordinate bounds strictly decrease at an intersection.
        for q in sorted(self.rules, reverse=True):
            if not uses[q]:
                continue
            last = 0
            for x in self.rules[q]:
                if isinstance(x, int):
                    first, final = x, x
                    self.occurrences[x] += uses[q]
                else:
                    uses[x] += uses[q]
                    _, a, b = self.summary[x]
                    first, final = -b, -a
                if last:
                    turns[ends(last, first)] += uses[q]
                last = final
        return turns


def forest_chart(n, turns):
    """Identify a maximum-weight forest of signed turns between generator edges."""
    components = nx.utils.UnionFind(range(1, n + 1))
    links = nx.utils.UnionFind([v for x in range(1, n + 1) for v in (x, -x)])
    for (a, b), _ in sorted(turns.items(), key=lambda item: -item[1]):
        if components[abs(a)] != components[abs(b)]:
            components.union(abs(a), abs(b))
            links.union(a, b)
    forest = nx.Graph()
    for x in range(1, n + 1):
        forest.add_edge(links[x], links[-x])
    assert not n or nx.is_forest(forest)
    potentials = {}
    next_name = 1
    for component in nx.connected_components(forest):
        for i, v in enumerate(sorted(component)):
            potentials[v] = (next_name,) if i else ()
            next_name += bool(i)
    assert next_name == n + 1
    images = {
        x: multiply(inverse(potentials[links[x]]), potentials[links[-x]])
        for x in range(1, n + 1)
    }
    omitted = sum(w for (a, b), w in turns.items() if links[a] != links[b])
    return omitted, images


def partition_chart(n, groups, turns, occurrences):
    """Pool the prescribed ends, paying separately for generator cycles."""
    vertices = set(groups.values())
    components = nx.utils.UnionFind(vertices)
    tree = nx.Graph()
    tree.add_nodes_from(vertices)
    chords = []
    for x in sorted(range(1, n + 1), key=occurrences.__getitem__, reverse=True):
        u, v = groups[x], groups[-x]
        if components[u] == components[v]:
            chords.append(x)
        else:
            components.union(u, v)
            tree.add_edge(u, v)
    potentials = {}
    name = 1
    for component in nx.connected_components(tree):
        for i, v in enumerate(sorted(component)):
            potentials[v] = (name,) if i else ()
            name += bool(i)
    middle = {x: (name + i,) for i, x in enumerate(chords)}
    assert name + len(middle) == n + 1
    images = {
        x: multiply(
            inverse(potentials[groups[x]]), middle.get(x, ()), potentials[groups[-x]]
        )
        for x in range(1, n + 1)
    }
    breaks = sum(w for (a, b), w in turns.items() if groups[a] != groups[b])
    omitted = sum(1 + occurrences[x] for x in chords)
    return 2 * breaks + omitted, images


def audit(p):
    n = len(p)
    rows = RectangleWords(p)
    turns = rows.traffic()
    original = {}
    # Independently invert H_t=G_t y_t in increasing chronological order.
    for t, target in enumerate(p):
        before = tuple(s + 1 for s in range(t) if p[s] < target)
        g = evaluate(before, original)
        original[t + 1] = multiply(inverse(g), (t + 1,))

    @cache
    def literal(q):
        rows.build(q)
        return multiply(
            *(
                (x,) if isinstance(x, int) else inverse(literal(x))
                for x in rows.rules[q]
            )
        )

    seen = Counter()
    queries = []
    for t in range(n + 1):
        for v in range(n + 1):
            raw = tuple(s + 1 for s in range(t) if p[s] < v)
            word = evaluate(raw, original)
            assert literal((t, v)) == word
            assert rows.summary[t, v][0] == len(word)
            if t < n and v == p[t]:
                queries.append(word)
                seen.update(ends(a, b) for a, b in pairwise(word))
    assert +turns == seen
    assert rows.occurrences == Counter(abs(a) for w in queries for a in w)
    omitted, chart = forest_chart(n, turns)
    cost = sum(len(evaluate(w, chart)) for w in queries)
    assert cost <= 2 * (sum(bool(w) for w in queries) + omitted)
    partition = nx.utils.UnionFind([s for x in range(1, n + 1) for s in (x, -x)])
    for turn in turns:
        partition.union(*turn)
    groups = {s: partition[s] for x in range(1, n + 1) for s in (x, -x)}
    penalty, chart = partition_chart(n, groups, turns, rows.occurrences)
    cost = sum(len(evaluate(w, chart)) for w in queries) + sum(map(len, chart.values()))
    assert cost <= 2 * (sum(bool(w) for w in queries) + n) + penalty
    return sum(map(len, queries)), omitted


if __name__ == "__main__":
    cases = 0
    for n in range(1, 7):
        for p in permutations(range(n)):
            audit(p)
            cases += 1
    print(
        f"{cases} permutations checked on all rectangle words, compressed turn weights and forest bounds"
    )
