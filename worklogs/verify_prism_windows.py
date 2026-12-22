"""Direct checks of the prism windows, their group equations and marked inverse."""

from collections import Counter
from itertools import permutations, product
from random import Random

from verify_three_letter_square_root import c, inv, mul, orbits, simplify


def indices(blocks):
    return {x: i for i, block in enumerate(blocks) for x in block}


def spanning_tree(edges, rng):
    vertices = {v for pair in edges.values() for v in pair}
    parent = {v: v for v in vertices}

    def root(x):
        while parent[x] != x:
            x = parent[x]
        return x

    keys = list(edges)
    rng.shuffle(keys)
    tree = []
    for key in keys:
        a, b = map(root, edges[key])
        if a != b:
            parent[a] = b
            tree.append(key)
    assert len(tree) == len(vertices) - 1
    return tree


def nullity(size, words):
    basis = {}
    for word in words:
        v = 0
        for i in word:
            v ^= 1 << i
        while v and v.bit_length() in basis:
            v ^= basis[v.bit_length()]
        if v:
            basis[v.bit_length()] = v
    return size - len(basis)


def decode(u, v, marks, b):
    """Erase singleton rows, using only the three types, slot and root marks."""
    keep = [i for i in range(len(v)) if v[i] != i]
    new = {x: i for i, x in enumerate(keep)}
    assert set(keep) == set(marks)
    short = []
    for i in keep:
        j = u[i]
        while j not in new:
            j = u[j]
        short.append(new[j])
    letter = indices(orbits(short))
    slot = {(letter[j], marks[i][1]): j for j, i in enumerate(keep)}
    assert len(slot) == len(keep)
    nxt = tuple(new[v[i]] for i in keep)
    prev = inv(nxt)
    roots = [letter[j] for j, i in enumerate(keep) if marks[i] == ("a", 0, True)]
    levels = {}
    for j, root in enumerate(roots):
        a = root
        for i in range(b):
            assert a not in levels
            levels[a] = (i, j)
            middle = letter[nxt[slot[a, 1]]]
            a = letter[prev[slot[middle, 0]]]
        assert a == root
    assert len(levels) == sum(marks[i][:2] == ("a", 0) for i in keep)
    sigma = [[None] * len(roots) for _ in range(b)]
    for a, (i, j) in levels.items():
        last = letter[prev[slot[a, 1]]]
        level, image = levels[letter[nxt[slot[last, 0]]]]
        assert level == i
        sigma[i][j] = image
    return tuple(map(tuple, sigma))


def check_labels(words, edges, tree, rows, lam, phi, b, h, rng):
    """Lift all small based S3 solutions, with independent coordinate changes."""
    group = tuple(permutations(range(3)))
    identity = group[0]
    free = sorted(set(edges) - set(tree))
    assignments = (
        product(group, repeat=len(free)) if len(free) <= 3 else [[identity] * len(free)]
    )
    back = [inv(p) for p in lam]
    count = 0
    for assignment in assignments:
        bare = dict.fromkeys(tree, identity)
        bare.update(zip(free, assignment))
        if any(mul(*(bare[x] for x in w)) != identity for w in words):
            continue
        count += 1
        gauge = {v: rng.choice(group) for pair in edges.values() for v in pair}
        d = {x: mul(inv(gauge[a]), bare[x], gauge[z]) for x, (a, z) in edges.items()}
        labels = {}
        for j in range(h):
            start = value = rng.choice(group)
            for i in range(b):
                value = mul(value, d[rows[i][j]])
                labels["a", i, j] = inv(value)
            assert value == start
        for cycle in orbits(inv(phi)):
            start = value = rng.choice(group)
            for k in cycle:
                for i in range(b):
                    value = mul(value, d[rows[i][back[i][k]]])
                    labels["c", i, k] = value
            assert value == start
        for i, j in product(range(b), range(h)):
            k = lam[i][j]
            labels["b", i, j] = mul(inv(labels["a", i, j]), inv(labels["c", i, k]))
            old = labels["c", (i - 1) % b, k if i else phi[k]]
            assert mul(inv(old), labels["c", i, k]) == d[rows[i][j]]
        for i, j, s in product(range(b), range(h), range(3)):
            assert (
                mul(
                    labels["a", i, j],
                    labels["b", (i + s) % b, j],
                    labels["c", i, lam[i + s][j]],
                )
                == identity
            )
    assert count
    return count


def check(sig, rng, expect_pass=False):
    b, h = len(sig), len(sig[0])
    assert b >= 4 and b % 2 == 0 and len(orbits(*sig)) == 1
    lam = [tuple(range(h))]
    for i in range(b + 1):
        lam.append(mul(lam[-1], sig[i % b]))
    phi = lam[b]
    y = indices(orbits(phi))
    parts = [orbits(sig[i], sig[(i + 1) % b]) for i in range(b)]
    H = [
        {j: ("H", i, t) for j, t in indices(blocks).items()}
        for i, blocks in enumerate(parts)
    ]
    defects = [
        h + 2 * len(parts[i]) - c(s) - c(sig[(i + 1) % b]) - c(mul(s, sig[(i + 1) % b]))
        for i, s in enumerate(sig)
    ]
    assert all(d >= 0 and d % 2 == 0 for d in defects)

    # Edges on just the H vertices, then the two original lists of closed walks.
    edges, rows = {}, []
    for i, s in enumerate(sig):
        row = [None] * h
        for cycle in orbits(s):
            k = len(edges)
            for j in cycle:
                row[j] = k
                pair = (H[i - 1][j], H[i][j])
                assert edges.setdefault(k, pair) == pair
        rows.append(row)
    tree = spanning_tree(edges, rng)
    words = [[r[j] for r in rows] for j in range(h)]
    words.extend(
        [rows[i][inv(lam[i])[k]] for k in cycle for i in range(b)]
        for cycle in orbits(inv(phi))
    )
    for w in words:
        assert all(edges[w[i - 1]][1] == edges[x][0] for i, x in enumerate(w))
    reduced = words + [[x] for x in tree]
    dim = nullity(len(edges), reduced)
    solutions = check_labels(words, edges, tree, rows, lam, phi, b, h, rng)

    # Raw occurrences, named by (role, level, name, slot).
    tags = list(product("abc", range(b), range(h), range(3)))
    pos = {t: j for j, t in enumerate(tags)}
    u = [pos[a, i, j, (s + (-1) ** i) % 3] for a, i, j, s in tags]
    v = [None] * len(tags)
    for i, j, s in product(range(b), range(h), range(3)):
        x = pos["a", i, j, s]
        z = pos["c", i, lam[i + s][j], s]
        middle = pos["b", (i + s) % b, j, s]
        v[x], v[middle], v[z] = middle, z, x
    assert c(u) == c(v) == 3 * b * h
    w = mul(inv(v), u, v)
    raw = orbits(u, w)
    comp = indices(raw)
    symbolic = []
    for a, i, j, _ in tags:
        symbolic.append(
            {"a": ("X", j), "b": ("Y", y[lam[i][j]]), "c": H[i][inv(lam[i])[j]]}[a]
        )
    assert len(raw) == len(set(symbolic)) == h + c(phi) + sum(map(len, parts))
    assert all(len({symbolic[x] for x in o}) == 1 for o in raw)
    faces = orbits(mul(inv(u), w))
    fs = Counter(comp[o[0]] for o in faces)
    got = Counter()
    for k, o in enumerate(raw):
        role = symbolic[o[0]]
        loss = len(o) // 3 + 2 - fs[k]
        if role[0] == "H":
            got[role[1]] += loss
        else:
            assert loss == 0
            length = len(o) // 3
            assert length % b == 0
            assert (
                sorted(len(f) for f in faces if comp[f[0]] == k)
                == [2] * length + [length // 2] * 2
            )
    assert [got[i] for i in range(b)] == defects

    # Add a bridge at every chosen letter and check the pinned group directly.
    prev = inv(v)
    links = {t[:3]: (comp[prev[i]], comp[i]) for i, t in enumerate(tags) if t[3] == 0}
    pins = spanning_tree(links, rng)
    for letter in pins:
        i = pos[letter + (rng.randrange(3),)]
        j = len(u)
        u.append(u[i])
        u[i] = j
        v.append(j)
    n = len(u)
    assert n == 9 * b * h + h + c(phi) + sum(map(len, parts)) - 1 <= 11 * b * h
    assert c(u) == 3 * b * h and c(v) == c(u) + len(pins)
    w = mul(inv(v), u, v)
    assert len(orbits(u, w)) == 1
    assert c(mul(inv(u), w)) == n + 2 - 2 * c(u) - sum(defects)
    var = indices(orbits(u))
    actual = [[var[i] for i in o] for o in orbits(v)]
    assert nullity(c(u), actual) == dim
    if expect_pass:
        assert not sum(defects) and not dim and solutions == 1
        for system in (reduced, actual):
            assert not simplify([[x + 1 for x in word] for word in system])

    # Relabel all sites independently of the root numbering, then erase and read.
    shuffle = list(range(n))
    rng.shuffle(shuffle)
    marks = {
        shuffle[k]: (a, s, a == "a" and i == 0 and s == 0)
        for k, (a, i, _, s) in enumerate(tags)
    }
    recovered = decode(*(mul(shuffle, p, inv(shuffle)) for p in (u, v)), marks, b)
    order = tuple(sorted(range(h), key=lambda j: shuffle[pos["a", 0, j, 0]]))
    assert recovered == tuple(mul(inv(order), p, order) for p in sig)
    return len(pins), dim, solutions, sum(defects)


def main():
    rng = Random(1067)
    f = (1, 2, 3, 4, 0)
    checks = [check(((0,),) * 4, rng, True), check((f, inv(f)) * 3, rng, True)]
    a, z = (1, 0, 2), (0, 2, 1)
    checks.append(check((a, z, z, a), rng, True))
    checks.append(check((a, z, inv(mul(a, z)), mul(a, z)), rng, True))
    checks.append(check(((1, 0), (0, 1), (0, 1), (0, 1)), rng))
    for b, h in product((4, 6, 8), (2, 3, 5, 7)):
        for _ in range(3):
            sig = [tuple(range(1, h)) + (0,)] + [
                tuple(rng.sample(range(h), h)) for _ in range(b - 1)
            ]
            checks.append(check(sig, rng))
    assert any(dim > 0 and sol > 1 for _, dim, sol, _ in checks)
    assert any(defect for *_, defect in checks)
    print(
        f"Verified {len(checks)} prism lists, including passing surpluses {[r[0] for r in checks[:4]]}."
    )


if __name__ == "__main__":
    main()
