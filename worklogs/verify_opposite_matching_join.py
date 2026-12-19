"""Construct the simultaneous join and verify its numerical and word tests."""

from collections import Counter
from itertools import combinations
from random import Random

from verify_common_flag_forest import common, parallel
from verify_flag_origami_realization import decode_triangulation
from verify_paired_path_differences import block_maps, compatible
from verify_positive_tree_branch_extension import cyclic_word, invert_word
from verify_universal_order_three_pin import (
    components,
    count,
    cycles,
    flag_matchings,
    iv,
    mul,
    prefix,
    regina,
)


def reduce_word(*words):
    result = []
    for word in words:
        for x in word:
            if result and x == -result[-1]:
                result.pop()
            else:
                result.append(x)
    return tuple(result)


def words(v, phi, x0, x, pins, ks):
    n = len(v) // 3
    labels = components(v)
    # Invert the old letters. Erase a tree joining the original pair orbits.
    reached = {ks[0]}
    erased = set()
    while len(reached) < len(pins):
        j = next(
            j for j in range(len(v)) if (ks[j] in reached) != (ks[phi[j]] in reached)
        )
        reached.update([ks[j], ks[phi[j]]])
        erased.add(labels[j])
    u = [() if j in erased else (-(j + 1),) for j in labels]
    d = components(x0)
    vals = {d[pins[0]]: ()}
    todo = set(range(n))
    rels = Counter()
    while todo:
        base = next(i for i in todo if any(d[i + t * n] in vals for t in range(3)))
        todo.remove(base)
        (i,) = [base + t * n for t in range(3) if d[base + t * n] in vals]
        k, l = phi[i], phi[phi[i]]
        vals[d[k]] = reduce_word(u[i], vals[d[i]])
        vals[d[l]] = reduce_word(u[k], vals[d[k]])
        rels[cyclic_word(invert_word(u[l] + u[k] + u[i]))] += 1
    original = Counter(
        cyclic_word(invert_word(u[i + 2 * n] + u[i + n] + u[i])) for i in range(n)
    )
    assert original == rels
    t = {ks[i]: invert_word(vals[d[i]]) for i in pins}
    g = components(x)
    merged = {}
    new = []
    for i, j in enumerate(phi):
        val = reduce_word(t[ks[i]], vals[d[i]])
        assert merged.setdefault(g[i], val) == val
        new.append(reduce_word(t[ks[j]], u[i], invert_word(t[ks[i]])))
    assert not merged[g[pins[0]]]
    assert all(new[v[i]] == w for i, w in enumerate(new))
    root = merged[g[0]]
    out = [reduce_word(merged[a], invert_word(root)) for a in g]
    assert not out[0]
    residual = Counter(
        cyclic_word(invert_word(new[i] + out[i] + invert_word(out[j])))
        for i, j in enumerate(phi)
    )
    assert residual == original + Counter({(): 2 * n})


def check(tri, rng):
    assert tri.countVertices() == 1
    rows = flag_matchings(tri)
    v, x0 = parallel(rows), parallel(common(rows, 1))
    h, n = len(v), len(rows[0])
    phi = tuple((i + n) % h for i in range(h))
    w = mul(phi, mul(v, iv(phi)))
    ks = components(v, w)
    assert components(mul(v, x0)) == ks
    assert len(set(components(v, phi))) == 1
    assert len(set(ks)) == 4 * tri.size() + 1
    r = mul(iv(x0), iv(phi))
    (order,) = cycles(r)
    chosen = {}
    for i in rng.sample(range(h), h):
        chosen.setdefault(ks[i], i)
    selected = set(chosen.values())
    pins = [i for i in order if i in selected]
    u = list(range(h))
    for i, j in enumerate(pins):
        u[pins[i - 1]] = j
    u = tuple(u)
    assert prefix(u, r)
    x = mul(x0, u)
    clock = mul(v, x)
    assert count(clock) == 1 and prefix(v, clock) and prefix(w, clock)
    assert count(mul(x, phi)) == len(pins)
    assert count(v) + count(x) == h + 1
    a, b, c = block_maps(x, iv(v), iv(phi))
    assert all(compatible(p, q) for p, q in combinations([a, b, c], 2))
    for p in [c, mul(iv(a), b)]:
        assert set(map(len, cycles(p))) == {2}
    assert a[:h] == clock and mul(b, b)[:h] == x
    d = components(b)
    assert all(d[c[phi[i]]] == d[i] for i in range(h))
    words(v, phi, x0, x, pins, ks)
    z = tuple(i - h for i in a[h:])
    y = mul(z, tuple(i - h for i in c[:h]))
    assert y == iv(phi)
    old = iv(z)
    recovered = tuple(tuple(j % n for j in old[k * n : (k + 1) * n]) for k in range(3))
    assert decode_triangulation(recovered).isoSig() == tri.isoSig()
    print(
        "Verified block degree, joined cycles and words for input with H1",
        h,
        len(pins),
        tri.homology(1),
    )


if __name__ == "__main__":
    rng = Random(9892)
    ex = regina.Example3
    for tri in [ex.threeSphere(), ex.lens(5, 2), ex.poincare()]:
        check(tri, rng)
