"""Exact sphere census in the inverse-conjugate slice at one and two tetrahedra."""

from collections import Counter
from math import gcd
from regina import engine as regina

from verify_full_wreath_native_doubling import compose, cycles, triangulation
from verify_flag_origami_realization import flag_matchings


def partial_pairings(triples, n):
    row = list(range(12 * n))
    edge = [0] * (12 * n)
    pairs = []

    def visit(available):
        if not available:
            yield row, edge, pairs
            return
        i, *rest = available
        first = triples[i]
        for offset in range(3):
            for a in range(3):
                row[first[a]] = first[(offset - a) % 3]
            yield from visit(rest)
        for j in rest:
            second = triples[j]
            subsequence = [t for t in rest if t != j]
            pairs.append((first[0] // 12, second[0] // 12))
            for a, b in zip(first, second):
                edge[a], edge[b] = len(pairs), -len(pairs)
            for offset in range(3):
                for a in range(3):
                    b = second[(offset - a) % 3]
                    row[first[a]] = b
                    row[b] = first[a]
                yield from visit(subsequence)
            for a, b in zip(first, second):
                edge[a] = edge[b] = 0
            pairs.pop()

    yield from visit(range(len(triples)))


def tree_labels(n, pairs):
    roots = list(range(n))
    labels = [0]
    rank = 0
    for i, j in pairs:
        if roots[i] == roots[j]:
            rank += 1
            labels.append(rank)
        else:
            old, new = roots[j], roots[i]
            roots = [new if value == old else value for value in roots]
            labels.append(0)
    if len(set(roots)) != 1:
        return None
    return labels, rank


def classify(rank, labels, edge, u, v, x):
    if not rank:
        return True
    words = []
    for c in cycles(compose(u, x)):
        word = []
        for i in c:
            arc = edge[i]
            letter = labels[abs(arc)]
            if letter:
                word.append(letter if arc > 0 else -letter)
        if word:
            words.append(word)
    if rank == 1:
        return gcd(*(sum(w) for w in words)) == 1
    group = regina.GroupPresentation(rank)
    for w in words:
        expr = regina.GroupExpression()
        for i in w:
            expr.addTermLast(abs(i) - 1, 1 if i > 0 else -1)
        group.addRelation(expr)
    group.simplify()
    if group.countGenerators() == 0:
        return True
    if not group.abelianisation().isTrivial():
        return False
    native = triangulation((tuple(range(len(u))), u, v, x))
    return native.isValid() and not native.isIdeal() and native.isSphere()


def census(tri):
    v, u, _ = flag_matchings(tri)
    n = tri.size()
    triples = list(cycles(v))
    tally = Counter()
    for x, edge, pairs in partial_pairings(triples, n):
        tally['all'] += 1
        tree = tree_labels(n, pairs)
        if tree is None:
            continue
        labels, rank = tree
        sphere = classify(rank, labels, edge, u, v, x)
        tally[rank, 'all'] += 1
        tally[rank, 'spheres'] += sphere
    return tally


if __name__ == '__main__':
    for example in (regina.Example3.threeSphere(), regina.Example3.sphere()):
        print(example.size(), census(example), flush=True)
