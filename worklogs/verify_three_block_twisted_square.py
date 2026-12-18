"""Check the fixed three blocks and both presentations using permutation words."""

from math import factorial
from random import Random
from subprocess import run

from regina import engine as regina
from verify_complementary_positive_systems import below, positive_group
from verify_fixed_paired_prefix_transfer import fixed_prefixes
from verify_four_block_quartet_image import gap_row
from verify_positive_tree_branch_extension import cycles, inverse, product, word_rows


def anchor(n):
    # Three consecutive blocks b,c,e.
    t = (
        tuple((i + 1) % n for i in range(n))
        + tuple(range(2 * n, 3 * n))
        + tuple(range(n, 2 * n))
    )
    u = (
        tuple(range(n, 2 * n))
        + tuple(range(n))
        + tuple(2 * n + (i + 1) % n for i in range(n))
    )
    assert len(cycles(product(u, inverse(t)))) == n
    return t, u


def rows(p):
    t, u = anchor(len(p) // 3)
    return p, product(t, p), product(u, p)


def word_group(n, d, z):
    group = regina.GroupPresentation(n)
    for i in range(n):
        rel = regina.GroupExpression()
        rel.addTermLast(i, 1)
        rel.addTermLast(d[i], 1)
        rel.addTermLast(z[i], -1)
        group.addRelation(rel)
    group.simplify()
    return group


def check_equation(b, c):
    n = len(b)
    full = tuple((i + 1) % n for i in range(n))
    d = product(c, b)
    z = product(inverse(b), d)
    y = product(d, inverse(c))
    assert product(d, d) == product(y, product(d, z))
    assert product(d, inverse(z)) == b and product(inverse(y), d) == c
    if not (below(full, y) and below(full, z)):
        return None
    a = inverse(d)
    p = tuple(n + i for i in b) + tuple(2 * n + i for i in c) + a
    pp, tp, up = rows(p)
    assert len(cycles(tp)) == len(cycles(up)) == n + 1

    # Free group alphabet for b,c. Eliminate e first.
    bs = [(1 + i,) for i in range(n)]
    cs = [(1 + n + i,) for i in range(n)]
    es = [(-n - 1 - b[i], -1 - i) for i in a]
    alphabet = bs + cs + es
    assert not word_rows(pp, alphabet)
    ux = [bs[i] + es[b[i]] for i in range(n)]
    vx = [es[i] + cs[a[i]] for i in range(n)]
    assert word_rows(tp, alphabet) == word_rows(c, cs) + word_rows(
        product(full, inverse(z)), ux
    )
    assert word_rows(up, alphabet) == word_rows(b, bs) + word_rows(
        product(full, inverse(y)), vx
    )
    # The missing two cycle systems give the old words backwards.
    assert word_rows(inverse(z), ux) == word_rows(
        inverse(c), [(-n - 1 - i,) for i in range(n)]
    )
    assert word_rows(inverse(y), vx) == word_rows(
        inverse(b), [(-1 - i,) for i in range(n)]
    )

    # In the other direction use just the c alphabet.
    zi = inverse(z)
    small = [cs[zi[i]] for i in range(n)] + cs + [(-n - 1 - i,) for i in a]
    # The mixed rows vanish literally. The separate rows telescope
    # after applying the p equations in their two directions.
    assert word_rows(tp, small) == word_rows(c, cs)
    assert word_rows(up, small) == word_rows(b, small[:n])
    assert not word_rows(b, [(i + 1, -1 - b[i]) for i in range(n)])
    bi = inverse(b)
    assert not word_rows(c, [(-1 - bi[i], 1 + z[bi[i]]) for i in range(n)])
    from collections import Counter

    from verify_positive_tree_branch_extension import cyclic_word

    assert word_rows(pp, small) == Counter(
        cyclic_word([1 + n + i, 1 + n + d[i], -1 - n - z[i]]) for i in range(n)
    )

    g = positive_group((pp, tp, up))
    small_g = word_group(n, d, z)
    assert g.abelianisation() == small_g.abelianisation()
    if not g.countRelations() and not small_g.countRelations():
        assert g.countGenerators() == small_g.countGenerators()
    return not small_g.countGenerators()


def image_test(old):
    n = len(old) + 5
    a0, c0 = fixed_prefixes(len(old) // 4)
    a, c = [list(x) + list(range(n - 5, n)) for x in (a0, c0)]
    a[-5:-2] = [n - 4, n - 3, n - 5]
    if (n - 5 - len(cycles(old))) % 2 == 0:
        a[-2:] = a[-2:][::-1]
    if (n - len(cycles(c))) % 2:
        c[-2:] = c[-2:][::-1]
    b = tuple(old) + tuple(range(n - 5, n))
    ia, ib, ic = map(inverse, (a, b, c))
    p = ia + tuple(n + i for i in ib) + tuple(2 * n + i for i in ic)
    assert tuple(i for i in inverse(ib)[: n - 5]) == tuple(old)
    g = positive_group(rows(p))
    old_g = positive_group((old, product(a0, old), product(c0, old)))
    assert g.abelianisation() == old_g.abelianisation()
    if not g.countRelations() and not old_g.countRelations():
        assert g.countGenerators() == old_g.countGenerators()
    command = ",".join(gap_row(x) for x in (*anchor(n), p))
    return "Print(Size(Group(" + command + ')), "\\n");', 6 * factorial(n) ** 3


def verify():
    # Test noncommutative identities independently of the normal-generation outcome.
    rng = Random(32911)
    samples = [((0,), (0,)), ((1, 0), (1, 0)), ((1, 0, 2), (2, 1, 0))]
    for n in range(3, 12):
        full = tuple((i + 1) % n for i in range(n))
        samples.extend([(tuple(range(n)), full), (full, full)])
        for _ in range(50):
            samples.append(
                (tuple(rng.sample(range(n), n)), tuple(rng.sample(range(n), n)))
            )
    results = [check_equation(b, c) for b, c in samples]
    assert True in results and False in results
    print("Free word and stabilizer checks", sum(r is not None for r in results))

    probes = [tuple(range(4)), (0, 3, 2, 1), (1, 0, 2, 3)]
    probes.extend(tuple(rng.sample(range(4 * r), 4 * r)) for r in (2, 3, 4, 5))
    tests = [image_test(p) for p in probes]
    proc = run(
        ["gap", "-q", "-b", "-x", "512"],
        text=True,
        capture_output=True,
        check=True,
        input="\n".join([cmd for cmd, _ in tests] + ["QUIT;"]),
    )
    assert [int(line) for line in proc.stdout.split()] == [g for _, g in tests], (
        proc.stderr
    )
    print("Exact three-block group orders", len(tests))


if __name__ == "__main__":
    verify()
