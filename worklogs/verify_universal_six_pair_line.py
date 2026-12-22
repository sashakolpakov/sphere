"""Check the equal-length marking, line of six pairs and lifted word identities."""

from itertools import pairwise, permutations
from random import Random

from verify_residue_complements import prefix
from verify_restored_targets import read_prefix, reduce_word
from verify_two_hub_rotations import c, cyc, inv, mul, o, orbs, plane
from verify_two_name_targets import coeff, restore


def inverse_word(word):
    return tuple(-i for i in reversed(word))


def bare(p):
    return p, ((),) * len(p)


def compose(p, *others):
    a, u = p
    for b, v in others:
        u = tuple(reduce_word(v[i] + u[j]) for i, j in enumerate(b))
        a = mul(a, b)
    return a, u


def inverse(p):
    a, u = p
    b = inv(a)
    return b, tuple(inverse_word(u[i]) for i in b)


def edge_order(A, B, I):
    """Compute pi, checking the matched representatives and their lengths."""
    pi = [None] * len(A)
    back = inv(A)
    for i in I:
        x = y = i
        while True:
            assert pi[x] is None
            pi[x] = y
            x, y = back[x], B[y]
            assert (x == i) == (y == i)
            if x == i:
                break
    assert sorted(pi) == list(range(len(A)))
    assert mul(pi, back, inv(pi)) == B
    return tuple(pi)


def extend(rho):
    n = len(rho) // 2
    d = 18 * n

    def z(k):
        return 18 * (k // 2) + 7 + k % 2

    old_A, old_B, new_A, new_B, marks = [], [], [], [], set()
    changes = []
    for i in range(n):
        a, b, u, gu, gw, xu, xw, zu, zw, e, ell, f, g, h, s, tau, r, v = range(
            18 * i, 18 * i + 18
        )
        fixed = [(b, u, xw), (gu, z(rho[2 * i])), (gw, z(rho[2 * i + 1]))]
        old_A += fixed + [(a, xu)]
        new_A += fixed + [(a, ell, xu), (g, s, r), (h, v), (e, tau, f)]
        fixed = [(a, b, gu), (xu, zu), (xw, zw)]
        old_B += fixed + [(u, gw)]
        new_B += fixed + [(u, gw, e), (ell, f, g), (h, s), (tau, r, v)]
        marks.update((a, u, zu, zw, g, h, tau))
        changes += [
            (z(rho[2 * i]), g, s, zu),
            (z(rho[2 * i + 1]), v, tau, zw),
            (e, h, ell, e),
        ]
    A0, B0, A, B = (cyc(d, *lists) for lists in (old_A, old_B, new_A, new_B))
    for old, new in [(A0, A), (B0, B)]:
        assert (
            cyc(d, *(tuple(i for i in row if i % 18 < 9) for row in orbs(new))) == old
        )
        assert sorted(map(len, orbs(new))) == [2] * (3 * n) + [3] * (4 * n)
    aa = {j: row for row in orbs(A) for j in row}
    bb = {j: row for row in orbs(B) for j in row}
    triples = {j for j in marks if len(aa[j]) == 3}
    gs = {j for j in triples if all(len(aa[k]) == 3 for k in bb[j])}
    taus = {j for j in triples if all(len(bb[k]) == 3 for k in aa[j])}
    fresh = {k for j in gs | taus for k in aa[j] + bb[j]} | {B[A[j]] for j in gs}
    assert fresh == {i for i in range(d) if i % 18 >= 9}
    q0 = mul(inv(B0), A0, B0, inv(A0))
    q = mul(inv(B), A, B, inv(A))
    expected = list(q0)
    for path in changes:
        for i, j in pairwise(path):
            expected[i] = j
    assert tuple(expected) == q
    assert c(q) == c(q0) - 9 * n + 3 * n
    assert o(A, B) == o(A0, B0) - 9 * n
    assert len(marks) == 7 * n

    # After eliminating the three extra letters, compare all words in old
    # generators, retaining the generators of the old doublets.
    names = {j: row[0] + 1 for row in orbs(A0) for j in row if j % 18 < 9}
    old_words = [tuple(names[j] for j in row) for row in orbs(B0) if row[0] % 18 < 9]
    for i in range(n):
        a = 18 * i
        letter = names[a]
        additions = (0, letter, 0, -letter, letter, -letter, 0, -letter, letter)
        names.update({a + j + 9: x for j, x in enumerate(additions)})
    assert all(len({names[j] for j in row}) == 1 for row in orbs(A))
    images = [reduce_word(names[j] for j in row) for row in orbs(B)]
    assert [row for row in images if row] == old_words
    return A, B, marks


def line(A, B, I, pi):
    d = len(A)
    F = mul(B, A, inv(B))
    # The copy numbered 2j is +j and 2j+1 is -j.
    D, Z = [], []
    for i in range(12 * d):
        role, k = divmod(i, d)
        if role in (0, 11):
            Z.append(i)
        else:
            Z.append(i + (d if role % 2 else -d))
        if role == 0:
            D.append(i + d)
        elif role == 11:
            D.append(10 * d + inv(F)[k])
        elif role == 2:
            D.append(A[k])
        else:
            D.append(i + (2 * d if role % 2 else -2 * d))
    D, Z = tuple(D), tuple(Z)
    W = mul(Z, D)
    assert o(D, Z) == o(A, F)
    assert (c(D), c(Z), c(W)) == (c(mul(A, inv(F))), 7 * d, 4 * d + c(A) + c(F))
    assert plane(inv(D), Z) == plane(A, F)
    for marked_live in (True, False):
        # Independent free letters u. First test all residual equations before
        # the holonomy argument, then specialize u=1 at the representatives.
        u = tuple((i + 1,) if marked_live or i not in I else () for i in range(d))
        v = tuple(inverse_word(u[i]) if i in I else () for i in range(d))
        a, b = [(pi, u)], [(tuple(range(d)), v)]
        for j in range(1, 6):
            a.append(compose(a[-1], b[-1]))
            b.append(
                compose(
                    bare(inv(A)) if j == 1 else bare(tuple(range(d))), inverse(a[j - 1])
                )
            )
        G = compose(inverse(a[1]), inverse(a[2]), a[1])
        assert G == compose(inverse(b[0]), bare(A))
        assert a[2][0] == B and a[5][0] == F
        assert a[5] == compose(a[2], G, inverse(a[2]))
        for row in orbs(A):
            (mark,) = I.intersection(row)
            assert reduce_word(x for j in row for x in G[1][j]) == u[mark]
        t, labs = [], []
        for j in range(6):
            for pair, role in [(a[j], 2 * j + 1), (b[j], 2 * j)]:
                t.extend(role * d + k for k in pair[0])
                labs.extend(pair[1])
        t = tuple(t)
        assert mul(t, t) == mul(inv(D), t, Z)
        for i in range(len(t)):
            lhs = reduce_word(labs[i] + labs[t[i]])
            if i < 11 * d:
                assert lhs == (() if i in I else labs[Z[i]])
            else:
                assert lhs == reduce_word(labs[i] + a[5][1][b[5][0][i % d]])
        if not marked_live:
            w = a[2][1]
            recovered = [None] * d
            for i in I:
                recovered[i] = ()
                j = i
                while True:
                    k = inv(A)[j]
                    word = reduce_word(recovered[j] + w[pi[j]])
                    if k == i:
                        assert not word
                        break
                    recovered[k] = word
                    j = k
            assert tuple(recovered) == u
            for i in range(d):
                assert a[5][1][B[i]] == reduce_word(inverse_word(w[i]) + w[A[i]])

    J = read_prefix(mul(Z, t), {Z[i] for i in I})
    assert J == cyc(12 * d, *[(i, i + 2 * d) for i in I])
    assert prefix(J, W)
    tp, zp = restore(t, Z, I)
    dp, wp = coeff(tp, zp)
    if all(i != j for i, j in enumerate(A)):
        t2 = mul(tp, tp)
        bs = {
            i
            for i in range(len(tp))
            if zp[i] == i and t2[i] == i and t2[zp[tp[i]]] == zp[tp[i]]
        }
        assert bs == set(range(12 * d + 1, len(tp), 2))
        assert {zp[tp[i]] for i in bs} == I
    assert len(tp) == 12 * d + 2 * len(I)
    assert c(wp) == c(W) + len(I)
    assert plane(inv(dp), zp) == plane(A, F)
    assert o(dp, zp) == o(D, Z)
    return D, Z, t


def decode(A, B, I, pi, D, Z, t, rng):
    d = len(A)
    perm = tuple(rng.sample(range(12 * d), 12 * d))
    D, Z, t = (mul(perm, p, inv(perm)) for p in (D, Z, t))
    pins = {perm[i] for i in I}
    # All roles follow from any mark, using all marks also works on the
    # extra (possibly disconnected) general tests.
    roots = {min(pins)} if o(D, Z) == 1 else pins
    roles = dict.fromkeys(roots, 0)
    queue = list(roots)
    role_d = cyc(12, (0, 1, 3, 5, 7, 9, 11, 10, 8, 6, 4, 2))
    role_z = cyc(12, (1, 2), (3, 4), (5, 6), (7, 8), (9, 10))
    for i in queue:
        for perm0, r in [(D, role_d), (Z, role_z)]:
            j = perm0[i]
            if j not in roles:
                roles[j] = r[roles[i]]
                queue.append(j)
            assert roles[j] == r[roles[i]]
    assert roles == {perm[i]: i // d for i in range(12 * d)}
    # Decode from a completely unrelated labelling of the output.
    sites = sorted(i for i, role in roles.items() if role == 0)
    copies = [None] * 12
    copies[0] = sites
    copies[1] = list(map(D.__getitem__, sites))
    for j in range(1, 11, 2):
        copies[j + 1] = [Z[i] for i in copies[j]]
        copies[j + 2] = [D[i] for i in copies[j]]
    assert all(roles[i] == j for j, row in enumerate(copies) for i in row)
    aa = tuple(sites.index(D[i]) for i in copies[2])
    ff = inv(tuple(copies[10].index(D[i]) for i in copies[11]))
    pp = tuple(copies[1].index(t[i]) for i in sites)
    bb = mul(pp, inv(aa), inv(pp))
    assert mul(bb, aa, inv(bb)) == ff
    ii = {j for j, i in enumerate(sites) if i in pins}
    assert edge_order(aa, bb, ii) == pp

    # Now decode onto a fixed pair representative by trying all images of 0.
    F = mul(B, A, inv(B))
    answers = set()
    for first in range(d) if o(A, F) == 1 else []:
        image = {0: first}
        queue = [0]
        for i in queue:
            for f, g in [(aa, A), (ff, F)]:
                if f[i] not in image:
                    queue.append(f[i])
                    image[f[i]] = g[image[i]]
        mapping = tuple(image[j] for j in range(d))
        if (
            len(set(mapping)) == d
            and all(mul(mapping, f) == mul(g, mapping) for f, g in [(aa, A), (ff, F)])
            and {mapping[i] for i in ii} == I
        ):
            answers.add(mul(mapping, pp, inv(mapping)))
    if o(A, F) == 1:
        assert pi in answers and len(answers) <= d
    naming = tuple(perm.index(i) for i in sites)
    assert all(
        mul(naming, f) == mul(g, naming) for f, g in [(aa, A), (bb, B), (pp, pi)]
    )


def main():
    rng = Random(260207)
    count = 0

    def check(A, B, I):
        nonlocal count
        pi = edge_order(A, B, I)
        D, Z, t = line(A, B, I, pi)
        decode(A, B, I, pi, D, Z, t, rng)
        count += 1

    for n in (1, 2, 3):
        for rho in permutations(range(2 * n)):
            data = extend(rho)
            if n <= 2 or rng.randrange(80) == 0:
                check(*data)
    for n in (1, 2, 3, 5, 8):
        # rho(u_i)=w_i and rho(w_i)=u_(i+1) gives a trivial Nielsen group.
        A, B, I = extend(tuple(range(1, 2 * n)) + (0,))
        F = mul(B, A, inv(B))
        assert c(mul(A, inv(F))) == 4 * n + 2
        assert o(A, F) == 1 and plane(A, F)
        check(A, B, I)
    for d in range(1, 21):
        for _ in range(6):
            A = tuple(rng.sample(range(d), d))
            I = {rng.choice(row) for row in orbs(A)}
            left = sorted(set(range(d)) - I)
            perm = dict(zip(left, rng.sample(left, len(left))))
            pi = tuple(perm.get(i, i) for i in range(d))
            check(A, mul(pi, inv(A), inv(pi)), I)
    print(f"Verified 746 equal-length extensions and {count} lifted lines.")


if __name__ == "__main__":
    main()
