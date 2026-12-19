"""Check the inverse for rooted ordered products in the pure cubic square."""

from itertools import product

from verify_commuting_port_rigidity import first, rotate, switch
from verify_long_coprime_changes import marker, validate
from verify_three_moved_letters import cycles, inverse, mul, orbit_labels


def union(*parts):
    a = []
    for part in parts:
        shift = len(a)
        a.extend(shift + i for i in part)
    return tuple(a)


def singleton(n):
    m = rotate(n, [n - 3, n - 1])
    z = rotate(n, list(range(n)))
    y = rotate(n, [0, n - 2])
    validate(mul(m, z), y, z)
    a, b, c = marker(m, y, z, n - 3, n - 1, 0)
    validate(mul(a, c), b, c)
    a = union(a, (0, 3, 4, 1, 2))
    b = union(b, (4, 2, 1, 3, 0))
    c = union(c, (1, 2, 3, 0, 4))
    join = rotate(n + 8, [n + 2, n + 3])
    c = mul(c, join)
    k = mul(a, c)
    validate(k, b, c)
    assert [i for i, j in enumerate(c) if i == j] == [n + 7]
    end = next(i for i, j in enumerate(c) if i == j)
    zero, two = b[end], a[end]
    three, one = c[two], inverse(c)[two]
    assert [zero, one, two, three, end] == list(range(n + 3, n + 8))
    f = inverse(c)[one]
    assert (a[b[f]], b[f], f) == (n, n + 1, n + 2)
    # Read off the old endpoints after undoing the final switch.
    c0 = mul(c, join)[: n + 3]
    i, j = inverse(c0)[n], inverse(c0)[n + 2]
    recovered = mul(c0, rotate(n + 3, [i, n]))
    recovered = mul(recovered, rotate(n + 3, [j, n + 1]))
    assert recovered[:n] == z and b[:n] == y and mul(k, inverse(c))[:n] == m
    return k, b, c, inverse(k)[n + 7]


def ports(k, y, z, s):
    def at(a):
        return next(set(c) for c in cycles(a) if s in c)

    w = mul(inverse(y), z)
    return {i for i in at(z) & at(w) if z[k[i]] == k[i]}


def check(items):
    k, y, z = (union(*perms) for perms in list(zip(*items))[:3])
    marks = []
    size = 0
    for a, b, c, s in items:
        assert ports(a, b, c, s) == {s}
        marks.append(size + s)
        size += len(a)
    arranged = rotate(size, marks)
    kk, zz = switch(k, y, z, set(marks), arranged)
    validate(kk, y, zz)
    given = ports(kk, y, zz, marks[0])
    assert given == set(marks)
    order = first(zz, given)
    assert order == arranged == first(mul(inverse(y), zz), given)
    cut_k, cut_z = switch(kk, y, zz, given, inverse(order))
    assert (cut_k, cut_z) == (k, z)
    assert orbit_labels(y, cut_z)[1] == len(items)


def main():
    stock = [singleton(n) for n in (4, 7, 8)]
    for n in (2, 3):
        k = rotate(n, list(range(n)))
        stock.append((k, k, tuple(range(n)), 0))
    for length in range(1, 4):
        for row in product(stock, repeat=length):
            check(row)
    print(
        "Verified the single fixed point transfer and the ordered inverse including repeated inputs."
    )


if __name__ == "__main__":
    main()
