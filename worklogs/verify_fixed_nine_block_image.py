"""Check the exact image, block systems and coefficient normalizations."""

from math import factorial
from random import Random
from subprocess import run

from verify_alternating_transport_products import many
from verify_cross_cycle_label_exchanges import reduced_group
from verify_positive_to_three import face, universal
from verify_residue_complements import cycles, inv

P, T = universal(1)
F = face(P, T)


def power(a, j):
    if j < 0:
        return power(inv(a), -j)
    return many([tuple(range(len(a)))] + [a] * j)


def lift(base, d, g):
    return tuple(base[i] * d + j for i in range(9) for j in g.get(i, range(d)))


def gap_group(p, q, expected, sizes):
    def perm(x):
        return "PermList(" + str([i + 1 for i in x]) + ")"

    commands = f"""
    g:=Group({perm(p)}, {perm(q)});;
    Print(Size(g)={expected}," ",SortedList(List(AllBlocks(g),Length))={sizes},"\\n");
    quit;
    """
    result = run(
        ["gap", "-b", "-q"], input=commands, check=True, capture_output=True, text=True
    )
    assert result.stdout.strip() == "true true", (result.stdout, result.stderr)


def verify(d, b, check=False):
    n = len(d)
    z = many([d, b])
    y = many([inv(d), inv(b), d])
    assert many([z, d, y]) == many([d, d])
    p = lift(P, n, {3: z, 8: inv(z)})
    f = lift(F, n, {1: y, 2: inv(y), 3: z, 8: inv(z)})
    t = lift(
        T, n, {i: power(d, j) for i, j in enumerate((1, -2, -1, 1, 1, -1, -1, 1, 1))}
    )
    assert face(p, t) == f
    assert len(cycles(p)) == len(cycles(t)) == 4 * n
    assert len(cycles(f)) == sum(len(cycles(v)) for v in (z, y, many([z, inv(y)])))
    e = lift(
        range(9),
        n,
        {i: power(d, j) for i, j in enumerate((0, -1, -1, 1, 0, 0, -1, 1, 0))},
    )
    u = lift(P, n, {3: b, 4: d, 7: inv(d), 8: inv(b)})
    assert many([e, u, inv(e)]) == p
    assert many([e, lift(T, n, {}), inv(e)]) == t
    if not check:
        return
    assert len(cycles(f)) == n + 2
    assert inv(y) == y and n % 2 == 0
    a = {i: k for k, c in enumerate(cycles(p), 1) for i in c}
    assert reduced_group(4 * n, [tuple(a[i] for i in c) for c in cycles(t)]) == ([], [])
    assert reduced_group(n, [(i + 1, d[i] + 1, -z[i] - 1) for i in range(n)]) == (
        [],
        [],
    )
    gap_group(y, z, factorial(n), [])
    gap_group(p, f, factorial(n) ** 9 * factorial(9) // 2, [n])
    print("Full fixed image at degree", 9 * n)


def periodic(n):
    # A single mixed Nielsen cycle, u_i -> w_i -> u_{i+1}.
    z = tuple(range(1, n)) + (0,)
    p = lift(P, n, {4: z, 7: inv(z)})
    t = lift(T, n, {})
    # The index blocks are residue classes modulo the divisors of n.
    sizes = [j for j in range(2, n + 1) if n % j == 0]
    for d in sizes:
        h = n // d
        v = tuple(range(1, h)) + (0,)
        a = lift(P, h, {4: v, 7: inv(v)})
        b = lift(T, h, {})
        for old, new in ((p, a), (t, b)):
            projection = [i // n * h + i % h for i in range(9 * n)]
            assert all(projection[j] == new[projection[i]] for i, j in enumerate(old))
            assert len(cycles(old)) == d * len(cycles(new))
        assert d * len(cycles(face(a, b))) - len(cycles(face(p, t))) == 2 * d - 2
    # F^6 acts by one step on a block and by zero on another. Its
    # conjugate differences generate all zero-sum translation tuples.
    gap_group(p, t, factorial(9) * n**8, sizes)


def main():
    rng = Random(811)
    for n in range(1, 26):
        verify(tuple(rng.sample(range(n), n)), tuple(rng.sample(range(n), n)))
    for n in (10, 12):
        z = tuple(range(1, n)) + (0,)
        b = list(range(n))
        b[0], b[1], b[2], b[-1] = 1, 0, n - 1, 2
        verify(many([z, b]), tuple(b), True)
    for n in (4, 6):
        periodic(n)
    print("Block partitions and return budgets passed.")


if __name__ == "__main__":
    main()
