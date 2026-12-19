"""Read the two factor actions on a single matched list of cyclic orbits."""

from random import Random

from verify_involution_square_trees import construct
from verify_pure_square_trees import address
from verify_three_matched_returns import (
    compose,
    cycles,
    flag_matchings,
    inverse,
    old_table,
    regina,
)


def verify(sphere):
    a, u, v = flag_matchings(sphere)
    m = len(a)
    ident = list(range(m))
    rows = (v, ident, u, a)
    k, y, z, w, j = old_table(rows)
    bb, _, zz, _, _ = construct(rows)
    kk = compose(bb, zz)
    zi = inverse(zz)
    pins = {zi[h]: kk[h] for h in range(30 * m, len(zz))}
    names = list(range(30 * m))
    Random(9321).shuffle(names)
    by_role = [[names[address(r, i, m)] for i in ident] for r in range(30)]

    def move(p):
        return compose(names, p, inverse(names))

    pins = {names[x]: names[t] for x, t in pins.items()}
    y, z, w, j = map(move, (y, z, w, j))
    next7 = compose(w, w, w)
    next19 = inverse(next7)
    match = {}

    def add(i, x):
        for _ in range(3):
            assert match.setdefault(i, x) == x
            i, x = next7[i], next19[x]

    for x, target in pins.items():
        if x in by_role[8]:
            add(y[target], inverse(w)[x])
    n = sphere.size()
    assert len(match) == 3 * (3 * n - 1)
    entries = 0
    for i in sorted(by_role[7]):
        if i not in match:
            add(i, j[i])
            entries += 1
    assert entries == n + 1 and [match[i] for i in by_role[7]] == by_role[19]
    src = sorted(by_role[7])
    dst = [match[i] for i in src]
    steps = {"Y": y, "Z": z, "z": inverse(z)}

    def read(base, word):
        p = compose(*(steps[r] for r in word[::-1]))
        return [base.index(p[i]) for i in base]

    aa = read(src, "ZYZYZY")
    assert aa == read(dst, "YzYZYz")
    vv = read(src, "YZYZ")
    uu = read(dst, "ZYZYzYZ")
    b = compose(inverse(aa), uu)
    t = compose(inverse(aa), vv)
    assert compose(b, b, b) == compose(t, t) == ident
    assert compose(uu, uu) == compose(vv, vv) == ident
    assert all(len(c) == 3 for c in cycles(aa))
    kb, yb, zb, _, _ = old_table((vv, ident, uu, aa))
    image = {}
    todo = []

    def attach(i, x):
        if i not in image:
            image[i] = x
            todo.append(i)
        assert image[i] == x

    for r, base in [(7, src), (19, dst)]:
        for i, x in enumerate(base):
            attach(address(r, i, m), x)
    ki = inverse(kb)
    incoming = {t: i for i, t in pins.items()}
    for i in todo:
        x = image[i]
        attach(yb[i], y[x])
        attach(zb[i], z[x])
        if x in pins:
            attach(kb[i], pins[x])
        if x in incoming:
            attach(ki[i], incoming[x])
    assert len(image) == len(set(image.values())) == len(k)
    target = move(k)
    assert all(target[x] == image[kb[i]] for i, x in image.items())
    print(
        f"{n} packets, {3 * n - 1} tree orbits, {entries} remaining entries, {len(image)} names recovered."
    )


if __name__ == "__main__":
    for tri in (regina.Example3.threeSphere(), regina.Example3.simplicialSphere()):
        verify(tri)
