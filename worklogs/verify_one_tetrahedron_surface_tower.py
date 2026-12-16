"""Count rooted surface subcovers factoring through one free quotient of the seed."""
import argparse
from collections import Counter
from fractions import Fraction
from itertools import permutations
from math import factorial, prod

from regina import engine as regina
from verify_full_wreath_native_doubling import compose, cycles, inverse, triangulation
from verify_two_words_surface_subgroups import flag_matchings


def partitions(n, least=1):
    if n == 0:
        yield ()
    for i in range(least, n+1):
        for rest in partitions(n-i, i):
            yield (i, *rest)


def representative(shape):
    x = []
    for length in shape:
        start = len(x)
        x.extend(range(start+1,start+length))
        x.append(start)
    return tuple(x)


def connected_tree(cells, degree, y):
    count = max(cells)+1
    adjacency = [[] for _ in range(count)]
    for i, j in enumerate(y):
        u, v = cells[i], cells[j]
        adjacency[u].append((v,i))
        adjacency[v].append((u,i))
    seen, queue, tree = {0}, [0], set()
    for u in queue:
        for v, i in adjacency[u]:
            if v not in seen:
                seen.add(v)
                queue.append(v)
                tree.add(i)
    if len(seen) != count:
        return None
    names = []
    rank = 0
    for i in range(degree):
        if i not in tree:
            rank += 1
        names.append(0 if i in tree else rank)
    assert rank == degree-count+1
    return names


def native_sphere(x, y):
    # Undirected non-tree voltages from eliminating the four nonagons and two mv-polygons.
    r, m, v = flag_matchings(regina.Example3.threeSphere())
    labels = {(0,8):(-1,-2,-2,-1), (1,0):(1,), (1,1):(2,),
              (2,1):(-1,), (2,5):(1,), (2,6):(1,), (2,7):(-1,-2,-1)}
    letters = {1:x, 2:y, -1:inverse(x), -2:inverse(y)}
    n = len(x)
    lifted = []
    for k, row in enumerate((r,m,v)):
        turn = []
        for i,j in enumerate(row):
            word = labels.get((k,min(i,j)), ())
            if j < i:
                word = tuple(-z for z in reversed(word))
            for h in range(n):
                for z in word:
                    h = letters[z][h]
                turn.append(j*n+h)
        lifted.append(tuple(turn))
    r, m, v = lifted
    assert all(len(c) == 3 for c in cycles(compose(r,compose(m,v))))
    assert all(len(c) == 3 for c in cycles(compose(m,v)))
    table = triangulation((tuple(range(len(r))),m,r,compose(m,v)))
    table.simplify()
    return table.isSphere()


def classify(x, y, cells):
    n = len(x)
    iy = inverse(y)
    paths = []
    w = []
    for i in range(n):
        a = x[i]
        b = y[a]
        c = iy[x[y[b]]]
        w.append(c)
        paths.append((a,b,c))  # two forward y-edges and the backward y-edge at c
    rows = list(cycles(w))
    rank = n-max(cells)
    if len(rows) < rank:
        return 'rank'
    names = connected_tree(cells, n, y)
    if names is None:
        return 'disconnected'
    group = regina.GroupPresentation(rank)
    for row in rows:
        rel = regina.GroupExpression()
        for i in row:
            for edge, sign in zip(paths[i], (1,1,-1)):
                if names[edge]:
                    rel.addTermLast(names[edge]-1, sign)
        group.addRelation(rel)
    group.simplify()
    if group.countGenerators() == 0:
        return 'sphere'
    if not group.abelianisation().isTrivial():
        return 'homology'
    if any(group.enumerateCovers(k) for k in (2,3,4,5)):
        return 'finite quotient'
    return 'sphere' if native_sphere(x, y) else 'perfect nontrivial'


def census(n):
    totals = Counter()
    for shape in partitions(n):
        x = representative(shape)
        cells = [0]*n
        for j, row in enumerate(cycles(x)):
            for i in row:
                cells[i] = j
        centralizer = prod(k**v*factorial(v) for k,v in Counter(shape).items())
        local = Counter(classify(x, y, cells) for y in permutations(range(n)))
        for tag, count in local.items():
            if tag not in ('rank','disconnected'):
                totals[tag] += Fraction(n*count, centralizer)
    assert all(count.denominator == 1 for count in totals.values())
    return {tag:int(count) for tag,count in sorted(totals.items())}


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--max-degree', type=int, default=6)
    for degree in range(1, parser.parse_args().max_degree+1):
        print(degree, census(degree), flush=True)
