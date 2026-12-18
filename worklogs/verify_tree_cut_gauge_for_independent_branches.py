"""Check the exact independent-anchor group change as cyclic free words."""

from itertools import permutations

from verify_independent_comparison_branch import extension, system_rows
from verify_positive_tree_branch_extension import cycles, inverse, product, word_rows


def verify(p, s, r, source, t, u):
    n = len(p)
    a, b, c = p[source], p[t], p[u]
    cut = list(s)
    cut[a], cut[b] = cut[b], cut[a]
    if not any(a in row and b in row for row in cycles(s)):
        return
    # One full orbit per component of the split comparison tree.
    detached = next(set(row) for row in cycles(product(r, cut)) if b in row)
    if c in detached:
        return
    old = system_rows(p, s, r)
    new = system_rows(*extension(p, s, r, source, t, u))
    z = n + 1
    labels = [(i + 1,) for i in range(n)]
    transformed = []
    for i in range(n):
        left = (z,) if i in detached else ()
        right = (-z,) if p[i] in detached else ()
        source_suffix = (-z,) if i == source else ()
        transformed.append(left + labels[i] + right + source_suffix)
    transformed.extend(((z,), ()))
    for j in (0, 1, 3):
        assert word_rows(old[j], labels) == word_rows(new[j], transformed)

    cut_face = list(old[2])
    cut_face[t], cut_face[u] = cut_face[u], cut_face[t]
    cut_labels = labels.copy()
    cut_labels[t] += (-z,)
    cut_labels[u] += (z,)
    assert word_rows(cut_face, cut_labels) == word_rows(new[2], transformed)
    return "split" if len(cycles(new[2])) > len(cycles(old[2])) else "join"


if __name__ == "__main__":
    checked = {"split": 0, "join": 0}
    for n in range(3, 6):
        clock = tuple(range(1, n)) + (0,)
        perms = list(permutations(range(n)))
        for s in perms:
            r = product(clock, inverse(s))
            if len(cycles(s)) + len(cycles(r)) != n + 1:
                continue
            for p in perms:
                for source, t, u in permutations(range(n), 3):
                    result = verify(p, s, r, source, t, u)
                    if result:
                        checked[result] += 1
    print("Exact cyclic free-word checks", checked)


def verify_batch(p, s, r, triples):
    n, k = len(p), len(triples)
    abc = [(p[source], p[t], p[u]) for source, t, u in triples]
    cut = list(s)
    for a, b, _ in abc:
        cut[a], cut[b] = cut[b], cut[a]
    if len(cycles(cut)) != len(cycles(s)) + k:
        return False
    components = cycles(product(r, cut))
    if len(components) != k + 1:
        return False
    owner = {i: j for j, comp in enumerate(components) for i in comp}
    # Use independent vertex names in the tree gauge, with one global root.
    h = {i: (n + owner[i],) if owner[i] else () for i in range(n)}

    def inv(word):
        return tuple(-v for v in reversed(word))

    split = list(product(s, p))
    pn, fn, rn = list(p) + list(range(n, n+2*k)), split + list(range(n, n+2*k)), list(r)
    labels = [(i+1,) for i in range(n)]
    reduced = labels.copy()
    changed = [h[i]+labels[i]+inv(h[p[i]]) for i in range(n)]
    for j, ((source, t, u), (a, b, c)) in enumerate(zip(triples, abc)):
        e, f = n+2*j, n+2*j+1
        z = h[b]+inv(h[a])
        pn[source], pn[f], pn[e] = f, e, p[source]
        fn[t], fn[f], fn[u], fn[e] = f, split[u], e, split[t]
        rn.extend((f, e))
        changed[source] += inv(z)
        changed.extend((z, ()))
        reduced[t] += inv(h[b])+h[c]
        reduced[u] += inv(h[c])+h[b]
    sn = product(fn, inverse(pn))
    if len(cycles(product(rn, sn))) != 1:
        return False
    assert len(cycles(sn))+len(cycles(rn)) == n+2*k+1
    before = system_rows(p, s, r)
    after = system_rows(pn, sn, rn)
    for j in (0, 1, 3):
        assert word_rows(before[j], labels) == word_rows(after[j], changed)
    for _, t, u in triples:
        split[t], split[u] = split[u], split[t]
    assert word_rows(split, reduced) == word_rows(after[2], changed)
    return True


if __name__ == "__main__":
    from random import Random

    rng = Random(2237)
    n = 6
    p = r = tuple(range(n))
    s = tuple(range(1,n))+(0,)
    entangled = [(2, 0, 4), (5, 3, 1)]
    assert all(verify(p, s, r, *part) is None for part in entangled)
    assert verify_batch(p, s, r, entangled)
    checked = 0
    for _ in range(6000):
        sites = rng.sample(range(n), n)
        triples = [(sites[0],sites[1],sites[2]),(sites[3],sites[4],sites[5])]
        q = tuple(rng.sample(range(n),n))
        checked += verify_batch(q, s, r, triples)
    print("Simultaneous two-cut free-word checks", checked)
