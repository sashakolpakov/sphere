"""Check the all-positive six-cycle comparison, including both return maps."""

from collections import Counter
from random import Random

from verify_alternating_register_layers import reduce_word
from verify_uniform_eight_cycle import mul, perm, transitive
from verify_untwisting_six_slots import (
    components,
    coxeter,
    cycles,
    inv,
    inverse,
    prefix,
    tree,
)


def common_cycle(y, z):
    result = list(y)
    old = {i: row[0] for row in cycles(y) for i in row}
    # Greedy tree subset of a shortest transposition factorization.
    for row in cycles(mul(inv(y), z)):
        i = row[0]
        for j in reversed(row[1:]):
            u, v = old[i], old[j]
            if u != v:
                result[i], result[j] = result[j], result[i]
                old = {name: u if group == v else group for name, group in old.items()}
    assert len(cycles(result)) == 1 and prefix(y, result) and prefix(z, result)


def rotations(c, q):
    n = len(c)
    ci = inv(c)
    u = q + tuple(n + q[ci[i]] for i in range(n))
    w = tuple(n + q[ci[ci[i]]] for i in range(n)) + tuple(q[c[i]] for i in range(n))
    score = len(cycles(u)) + len(cycles(w)) - n
    assert (
        score == sum(len(cycles(x)) for x in (q, mul(q, ci), mul(q, c, q, ci, ci))) - n
    )
    return u, w, score


def compress(p, old):
    n = len(p) // 2
    keep = [i + j for j in (0, n) for i in range(old)]
    index = {i: k for k, i in enumerate(keep)}
    image = []
    for i in keep:
        j = p[i]
        while j not in index:
            j = p[j]
        image.append(index[j])
    return tuple(image), len(cycles(p)) - len(cycles(image))


def marked_readback(c, q, marks):
    # A mark gives only a type and a distinguished start on a six-cycle.
    third = {}
    named = {}
    past = {}
    for i, kind in marks.items():
        a, b, d, _e, _f, g = (
            i,
            c[i],
            c[c[i]],
            c[c[c[i]]],
            c[c[c[c[i]]]],
            c[c[c[c[c[i]]]]],
        )
        assert c[g] == i
        if kind in ("zero", "inverse"):
            past[a] = q[d if kind == "zero" else g]
        else:
            third[d] = g
            for t, letter in zip(
                (a, b, d), ("xyz" if kind == "black" else "YXZ"), strict=True
            ):
                named[t] = (i, letter)
    old = {}
    for i, key in named.items():
        target = q[third.get(i, i)]
        old[key] = named[past.get(target, target)]
    return old


def verify(rows, rng):
    a, b, c, d = rows
    m = len(a)
    ac = cycles(mul(inv(c), a))
    bd = cycles(mul(inv(d), b))
    assert all(len(row) == 2 for row in ac)
    atree = tree(components(a, b, c), components(a, c, d), ac, rng)
    btree = tree(components(a, b, d), components(b, c, d), bd, rng)
    selected = atree + [rng.choice(w) for w in ac if set(w).isdisjoint(atree)]
    specs = {}
    initial = {}
    triples = []
    marks = {}
    base_names = {}
    for i in range(m):
        x, y, z = 6 * i, 6 * i + 1, 6 * i + 2
        Y, X, Z = 6 * i + 4, 6 * i + 3, 6 * i + 5
        marks[x] = "black"
        marks[Y] = "white"
        triples.extend(((x, y, z), (Y, X, Z)))
        for j, s in enumerate("xyzXYZ"):
            base_names[6 * i + j] = (x if j < 3 else Y, s)
        initial[x] = 6 * b[i] + 5
        initial[y] = 6 * a[i] + 3
        initial[z] = 6 * c[i] + 4
        initial[6 * d[i] + 4] = z
        initial[6 * a[i] + 5] = x
        initial[6 * c[i] + 3] = y
        if i in selected:
            specs[y] = "zero"
            specs[6 * a[i] + 5] = "zero" if i in atree else "inverse"
        if i in btree:
            specs[x] = "zero"
    count = 6 * m
    c0 = perm(count, *triples)
    q0 = tuple(initial[i] for i in range(count))
    assert transitive(c0, q0)
    u0, w0, score = rotations(c0, q0)
    assert score == 2 * (len(ac) + len(btree) + 1)
    q1 = list(q0)
    blocks = []
    # Work formally over free letters for the original slots. Exactly the
    # modified equations must survive after the new variables are eliminated.
    vals = [[i + 1] for i in range(count)]
    original = []
    for i, t in enumerate(q0):
        prod = vals[i] + vals[c0[i]]
        kind = specs.get(i)
        result = [] if kind == "zero" else inverse(prod) if kind == "inverse" else prod
        original.append(reduce_word(result + inverse(vals[t])))
        if not kind:
            continue
        start = len(q1)
        marks[start] = kind
        aa, bb, cc, dd, ee, ff = range(start, start + 6)
        blocks.append([aa, bb, cc, dd, ee, ff])
        q1[i] = start
        if kind == "zero":
            q1.extend([cc, bb, t, ee, ff, dd])
            vals.extend([prod, inverse(prod), [], [], [], inverse(prod)])
        else:
            q1.extend([dd, ff, bb, ee, cc, t])
            vals.extend(
                [prod, inverse(prod), inverse(prod), [], prod, inverse(prod) * 2]
            )
    c1 = perm(len(q1), *triples, *blocks)
    q1 = tuple(q1)
    assert sorted(q1) == list(range(len(q1)))
    u1, w1, score = rotations(c1, q1)
    changed_targets = {q0[j] for j in specs}
    expected = tuple(
        (i + count) % (2 * count) if i % count in changed_targets else i for i in w0
    )
    n0 = list(specs.values()).count("zero")
    n1 = len(specs) - n0
    assert compress(u1, count) == (u0, 5 * n0 + 3 * n1)
    assert compress(w1, count) == (expected, 2 * n1)
    assert score == 2
    q2 = list(q1)
    for x, y, z in triples:
        f = len(q2)
        g, h = f + 1, f + 2
        blocks.append([x, y, z, f, g, h])
        q2.extend([g, f, q2[z]])
        q2[z] = h
        vals.extend([[], inverse(vals[z]), vals[z]])
    q2 = tuple(q2)
    n = len(q2)
    assert n == 18 * m + 6 * len(btree) and sorted(q2) == list(range(n))
    c2 = perm(n, *blocks)
    assert {len(w) for w in cycles(c2)} == {6} and transitive(c2, q2)
    u, w, score = rotations(c2, q2)
    assert score == 2
    assert compress(u, len(c1)) == (u1, 3 * len(triples))
    assert compress(w, len(c1)) == (w1, 0)
    final = [
        reduce_word(vals[i] + vals[c2[i]] + inverse(vals[q2[i]])) for i in range(n)
    ]
    assert Counter(tuple(w) for w in final if w) == Counter(
        tuple(w) for w in original if w
    )
    square = mul(c2, c2, inv(q2), inv(c2))
    assert mul(c2, c2) == mul(square, c2, q2)
    assert transitive(square, q2)
    common_cycle(square, q2)
    names = tuple(rng.sample(range(n), n))
    old = marked_readback(
        mul(names, c2, inv(names)),
        mul(names, q2, inv(names)),
        {names[k]: t for k, t in marks.items()},
    )
    relabel = {i: (names[k], s) for i, (k, s) in base_names.items()}
    assert old == {relabel[i]: relabel[j] for i, j in initial.items()}
    return n, n0, n1


def main():
    rng = Random(916)
    tests = [
        tuple(tuple(i ^ k for i in range(m)) for k in shifts)
        for m, shifts in [(2, (0, 0, 1, 0)), (4, (0, 2, 1, 2)), (8, (0, 2, 1, 4))]
    ]
    tests.append(coxeter(5))
    for case in tests:
        n, n0, n1 = verify(case, rng)
        print(
            "Six-cycles",
            n // 6,
            "slots",
            n,
            "zero substitutions",
            n0,
            "inverse substitutions",
            n1,
        )


if __name__ == "__main__":
    main()
