"""Check the fragment inequalities on the 'faces' records of schreier_census --emit."""
from collections import Counter, defaultdict
from fractions import Fraction
from itertools import combinations, permutations
import sys

PERMS = tuple(permutations(range(4)))


def edge_walks(gluing):
    seen = set()
    walks = []
    for tet in range(len(gluing) // 4):
        for x, y in combinations(range(4), 2):
            if (tet, x, y) in seen:
                continue
            u, a, b = tet, x, y
            face = next(i for i in range(4) if i not in (a, b))
            walk = []
            while (u, min(a, b), max(a, b)) not in seen:
                seen.add((u, min(a, b), max(a, b)))
                other, p = gluing[4*u+face]
                dual_edge = min(4*u+face, 4*other+p[face])
                walk.append((u, dual_edge))
                u, a, b, face = other, p[a], p[b], 6-p[a]-p[b]-p[face]
            assert (u, a, b) == (tet, x, y)
            walks.append(walk)
    return walks


def simple_interval(walk, indices):
    vertices = [walk[i][0] for i in indices] + [walk[indices[0]][0]]
    return min((indices[i:j] for i in range(len(indices))
                for j in range(i+1, len(indices)+1) if vertices[i] == vertices[j]),
               key=len)


def first_two(walk):
    for j, (vertex, _) in enumerate(walk):
        for i in range(j):
            if walk[i][0] == vertex:
                return [simple_interval(walk, list(range(i, j))),
                        simple_interval(walk, list(range(j, len(walk))) + list(range(i)))]
    return []


def remaining_cycle(walk, used):
    graph = defaultdict(list)
    for i, (vertex, edge) in enumerate(walk):
        if i in used:
            continue
        other = walk[(i+1) % len(walk)][0]
        if vertex == other:
            return frozenset([edge])
        graph[vertex].append((other, edge))
        graph[other].append((vertex, edge))
    for vertex in graph:
        for other, skip in graph[vertex]:
            todo, pred = [vertex], {vertex: None}
            while todo:
                current = todo.pop()
                for target, edge in graph[current]:
                    if edge == skip or target in pred:
                        continue
                    pred[target] = (current, edge)
                    todo.append(target)
            if other in pred:
                cycle = [skip]
                while other != vertex:
                    other, edge = pred[other]
                    cycle.append(edge)
                return frozenset(cycle)
    return frozenset()


def inequalities(selected, n, elementary):
    incident = defaultdict(list)
    for original, support in selected:
        for f in support:
            incident[f].append((original, support))
    loops, surplus_total = set(), Fraction(0)
    for f, objects in incident.items():
        assert len(objects) <= 3
        weight = sum(Fraction(1, (2 if original else 4)*len(support))
                     for original, support in objects)
        q = sum(Fraction((-1)**(i+1), len(frozenset.union(*part)))
                for i in range(1, len(objects)+1)
                for part in combinations([s for _, s in objects], i))
        assert q >= weight
        surplus_total += q - weight
        if elementary and q == weight:
            originality = sum(original for original, _ in objects)
            if originality == 3:
                assert all(len(s) == n for _, s in objects)
            else:
                assert originality == 1 and len(objects) == 3
                assert all(s == {f} for _, s in objects)
                loops.add(f)
        elif elementary:
            shortest = min(len(s) for _, s in objects)
            assert q - weight >= Fraction(1, 27*shortest*(shortest+1))
    return loops, surplus_total


def check(gluing, v):
    n = len(gluing)//4
    walks = edge_walks(gluing)
    assert len(walks) == n+v
    selected, nonsimple = [], []
    for walk in walks:
        pieces = first_two(walk)
        if not pieces:
            selected.append((True, frozenset(e for _, e in walk)))
            continue
        pair = [frozenset(walk[i][1] for i in ind) for ind in pieces]
        assert all(len(s) == len(inds) for s, inds in zip(pair, pieces))
        selected.extend((False, support) for support in pair)
        nonsimple.append((walk, pieces, pair))
    loops, _ = inequalities(selected, n, True)
    vertex_corners, third = set(), 0
    for walk, pieces, pair in nonsimple:
        if not all(len(s) == 1 and s <= loops for s in pair):
            continue
        extra = remaining_cycle(walk, set(pieces[0] + pieces[1]))
        if extra:
            selected.append((False, extra))
            third += 1
        elif n > 1:
            left, right = sorted(next(iter(p)) for p in pair)
            remaining = [edge for i, (_, edge) in enumerate(walk) if i not in pieces[0]+pieces[1]]
            assert len(remaining) == 2 and remaining[0] == remaining[1] and left != right
            h = remaining[0]
            a, g = divmod(h, 4)
            b, glue = gluing[h]
            assert a != b
            bface = glue[g]
            apexes = []
            for t, external in ((a, g), (b, bface)):
                fold = [f for f in range(4) if gluing[4*t+f][0] == t]
                apex = next(i for i in range(4) if i not in fold and i != external)
                assert len(fold) == 2
                assert all(gluing[4*t+f][1][apex] == apex for f in fold)
                apexes.append(apex)
                assert (t, apex) not in vertex_corners
                vertex_corners.add((t, apex))
            assert glue[apexes[0]] == apexes[1]
    assert len(vertex_corners) <= 2*v
    inequalities(selected, n, False)
    return len(loops), third, len(vertex_corners)//2


if __name__ == '__main__':
    counts = Counter()
    for line in sys.stdin:
        if line.startswith('faces '):
            _, n, v, *entries = line.split()
            gluing = [(int(e)//24, PERMS[int(e)%24]) for e in entries]
            counts[check(gluing, int(v))] += 1
    if not counts:
        sys.exit('Expected at least one face table from schreier_census N --emit.')
    print('tables', sum(counts.values()))
    print('tables with exceptional loops', sum(x for (l, t, b), x in counts.items() if l))
    print('tables selecting a third fragment', sum(x for (l, t, b), x in counts.items() if t))
    print('tables with a barbell corner pair', sum(x for (l, t, b), x in counts.items() if b))
