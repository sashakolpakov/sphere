"""Check the layer character and frozen square systems of octahedral sphere flags."""
from collections import defaultdict
from itertools import combinations, product

from verify_full_wreath_native_doubling import compose, inverse, triangulation
from verify_incidence_path_splices import cycles
from verify_independent_signed_caps import bank, fundamental_group, open_rows
from verify_splicing_crossing_sphere_orders import rows


def flags(quads):
    data = []
    for cell, square in enumerate(quads):
        for top in (-1, -2):
            for i,col in enumerate(square):
                face = tuple(sorted((col,square[i-1],top)))
                for edge in combinations(face,2):
                    for vertex in edge:
                        data.append((vertex, edge, face, cell))
    ops = []
    for j in range(4):
        rest = defaultdict(list)
        for i,flag in enumerate(data):
            rest[flag[:j]+flag[j+1:]].append(i)
        op = [None]*len(data)
        for i,k in rest.values():
            op[i], op[k] = k, i
        ops.append(tuple(op))
    return ops


def potential(ops, weights):
    value = [None]*len(ops[0])
    value[0] = 0
    queue = [0]
    for i in queue:
        for p,w in zip(ops,weights):
            j = p[i]
            wanted = value[i]^w
            if value[j] is None:
                value[j] = wanted
                queue.append(j)
            assert value[j] == wanted
    assert None not in value
    return value


def check(quads):
    ops = flags(quads)
    bank_colour = potential(ops, (1,1,1,1))
    layer_colour = potential(ops, (1,1,0,0))
    black = tuple(i for i,c in enumerate(bank_colour) if c == 0)
    white = {i:j for j,i in enumerate(i for i,c in enumerate(bank_colour) if c == 1)}
    f0,f1,f2,f3 = (tuple(white[p[i]] for i in black) for p in ops)
    v = compose(inverse(f3), f1)
    r0 = compose(inverse(f2), f0)
    x = compose(inverse(f3), f2)
    first = tuple(j for j,i in enumerate(black) if layer_colour[i] == 0)
    idx = {j:i for i,j in enumerate(first)}
    a,b,r = (tuple(idx[p[j]] for j in first)
              for p in (x,compose(v,compose(x,v)), compose(v,r0)))
    n = len(first)
    table = tuple(range(n)), a, compose(b,r), r
    data, ncols = open_rows(table)
    assert ncols == n == len(data) and all(k is not None for row in data for k in row)
    red, blue = (bank(data,n,f) for f in (False,True))
    assert red[-1] and blue[-1]
    conn,g = fundamental_group(data,n,red[2],blue[2])
    assert conn and g.countGenerators() == 0
    assert triangulation(rows(a,b,r)).isSphere()
    return n,len(cycles(r))


def box(n):
    vertices = list(product(range(n+1), range(2), range(2)))
    result = []
    for j, k in combinations(range(3),2):
        h = 3-j-k
        for a in range((n,1,1)[j]):
            for b in range((n,1,1)[k]):
                for c in (0, (n,1,1)[h]):
                    quad = []
                    for x, y in ((0,0),(0,1),(1,1),(1,0)):
                        v = [None]*3
                        v[j],v[k],v[h] = a+x,b+y,c
                        quad.append(vertices.index(tuple(v)))
                    result.append(quad)
    return result


if __name__ == '__main__':
    for length in (1,2,3):
        print(length, check(box(length)))
