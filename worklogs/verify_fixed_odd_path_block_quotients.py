"""Check the native path coordinates and three exact block inventories."""

from itertools import permutations, product
from math import factorial

from verify_polygon_interval_substitution import passes


def centered(i, n):
    return (i+n//2) % n - n//2


def to_row(t):
    k = len(t)//2
    return tuple((1-t[-(1+(-i) % k)]) % k for i in range(k))


def target_from(row):
    k = len(row)
    out = {0: 0}
    for i, j in enumerate(row):
        x, y = -(1+(-i) % k), 1+(-j) % k
        out[x], out[y] = y, x
    assert to_row(out) == tuple(row)
    return out


def block_lifts(coarse, d):
    j, h = len(coarse)//2, d//2
    b = len(coarse)
    maps = []
    maps.append([dict(zip(range(1, h+1), p)) for p in permutations(range(-h, 0))])
    for i in range(1, j+1):
        options = []
        for negative, positive in product(permutations(range(1, h+1)),
                                          permutations(range(-h, 1))):
            qmap = dict(zip(range(-h, h+1), negative+positive))
            if i != 1 or qmap[0] == 0:
                options.append(qmap)
        maps.append(options)
    for windows in product(*maps):
        t = {0: 0}
        for i, mapping in enumerate(windows):
            for x, y in mapping.items():
                s, z = i+b*x, coarse[i]+b*y
                t[s], t[z] = z, s
        yield t


def check(coords, d, negative=False):
    coarse = target_from(coords)
    b, h, j = len(coarse), d//2, len(coords)
    p = b*d
    affine = cyclic = count = 0
    for t in block_lifts(coarse, d):
        assert len(t) == p and t[0] == 0 and t[1] == -1
        assert all(t[t[x]] == x and (x == 0 or x*t[x] < 0) for x in t)
        assert all(centered(t[x], b) == coarse[centered(x, b)] for x in t)
        slopes = [{centered(t[centered(i+b*(q+1), p)] - t[i+b*q], p)//b
                   for q in range(-h, h+1)} for i in range(-j, j+1)]
        is_affine = all(len(s) == 1 for s in slopes)
        is_cyclic = len(set.union(*slopes)) == 1
        affine += is_affine
        cyclic += is_cyclic
        if is_cyclic:
            assert all(t[i+b*q] == coarse[i]-b*q
                       for i in range(-j, j+1) for q in range(-h, h+1))
        if negative:
            assert not passes(to_row(t))
        count += 1
    assert count == factorial(h)*(factorial(h)*factorial(h+1))**j//(h+1)
    assert affine == 2**(j-1) and cyclic == 1
    if negative:
        assert not passes(coords)


def original_path(k):
    # Even original labels are u_i, odd original labels are v_i.
    e = 2*k
    u = [i ^ 1 for i in range(e)] + [e]
    v = list(range(e+1))
    v[e], v[0] = 0, e
    for i in range(1, k):
        x, y = 2*i, 2*((i+1) % k)+1
        v[x], v[y] = y, x
    x = e
    coordinates = {}
    for i in range(e+1):
        coordinates[x] = centered(i, e+1)
        x = u[v[x]]
    assert x == e and len(coordinates) == e+1
    for x, i in coordinates.items():
        assert coordinates[u[x]] == centered(-i, e+1)
        assert coordinates[v[x]] == centered(-i-1, e+1)


if __name__ == '__main__':
    original_path(8)
    check((0, 2, 1), 5)
    check((0, 3, 1, 2), 3, negative=True)
    print('Checked the path coordinates, raw/affine/normalizing lifts and native descent.')
