"""Inspect actual short corridors between the two AQ pieces after rail joining.

This is a diagnostic of the current candidate, not a persistence theorem.
"""
from collections import deque
from runpy import run_path

s = run_path('worklogs/verify_reordered_private_rail_joins.py')
tri, rows = s['tri'], s['rs']
physical_edge = s['physical_edge']
r, w = s['r'], s['w']
eb = physical_edge(tri, rows, s['loopbcell'], 'A', s['qn'])
ew = physical_edge(tri, rows, s['site'], 'A', s['qn'])
start = {e.simplex().index() for e in eb.embeddings()}
finish = {e.simplex().index() for e in ew.embeddings()}


def corridor(allowed):
    todo = deque(i for i in start if allowed(i))
    previous = {i: None for i in todo}
    while todo:
        i = todo.popleft()
        if i in finish:
            path = []
            while i is not None:
                path.append(i)
                i = previous[i]
            return path[::-1]
        t = tri.tetrahedron(i)
        for face in range(4):
            other = t.adjacentTetrahedron(face)
            if other is not None:
                j = other.index()
                if j not in previous and allowed(j):
                    previous[j] = i
                    todo.append(j)
    return None


for name, allowed in [
    ('unrestricted', lambda i: True),
    ('omit rw cells', lambda i: not {r, w} <= set(rows[i])),
    ('omit working U cells', lambda i: not {'U+', 'U-'} & set(rows[i])),
    ('omit rw and working U cells',
     lambda i: not {r, w} <= set(rows[i]) and not {'U+', 'U-'} & set(rows[i])),
]:
    path = corridor(allowed)
    print('CORRIDOR', name, None if path is None else len(path)-1, flush=True)
    if path is not None:
        print([(i, rows[i], [tri.tetrahedron(i).vertex(k).index()
                             for k in range(4)]) for i in path], flush=True)

common = set.intersection(*[
    {tri.tetrahedron(i).edge(k).index() for i in cells for k in range(6)}
    for cells in (start, finish)
])
print('COMMON PHYSICAL EDGES IN THE TWO CLOSED STARS',
      [(i, tri.edge(i).degree(),
        [tri.edge(i).vertex(k).index() for k in (0, 1)])
       for i in sorted(common)], flush=True)
