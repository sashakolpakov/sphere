"""Check the fixed cubic image, coset reconstruction and one-word quotient."""

from math import factorial, lcm
from random import Random
from shutil import which
from subprocess import run

from verify_perfect_matching_cubic_mother import after, components, inverse, positive
from verify_two_block_cubic_six_words import filled_group


def bracket(a, b):
    return after(a, after(b, after(inverse(a), inverse(b))))


def cycle_order(sigma):
    return lcm(*(len(c) for c in components(sigma)))


def build(x, y):
    m = len(x)
    old = [0] * (3 * m)
    for i in range(m):
        a, b, c = 3 * i, 3 * x[i] + 1, 3 * y[x[i]] + 2
        old[a], old[b], old[c] = b, c, a
    prefix = [0, 2, 1] + ([3] if m % 2 == 0 else [])
    row = prefix + [len(prefix) + j for j in old]
    k = len(row)
    n = 2 * k + 1
    u = [i ^ 1 for i in range(n - 1)] + [n - 1]
    v = list(range(n))
    v[0], v[-1] = n - 1, 0
    for i in range(1, k):
        a, b = 2 * i, 2 * ((i + 1) % k) + 1
        v[a], v[b] = b, a
    t = list(range(n))
    for i, j in enumerate(row):
        t[2 * i], t[2 * j + 1] = 2 * j + 1, 2 * i
    cycle = after(u, v)
    lin = after(cycle, cycle)
    g = after(u, t)
    g = after(g, after(g, g))
    shift = after(cycle, lin)
    triple = bracket(g, after(shift, after(g, inverse(shift))))
    assert len(components(cycle)) == 1
    assert {i for i in range(n) if triple[i] != i} == {2, 4, 6}
    unit = list(range(n))
    table = [[unit] * 3, [unit, lin, v], [unit, u, t]]
    return old, table


def check(x, y):
    old, table = build(x, y)
    n = len(table[0][0])
    p, q = [], []
    for i in range(3):
        for j in range(3):
            transport = after(inverse(table[(i + 1) % 3][j]), table[i][j])
            assert (n - len(components(transport))) % 2 == 0
            for h in range(n):
                p.append(n * (3 * i + (j + 1) % 3) + h)
                q.append(n * (3 * ((i + 1) % 3) + j) + transport[h])
    assert len(components(p, q)) == 1
    w = bracket(p, q)
    rows = [[w[i * n + h] - i * n for h in range(n)] for i in range(9)]
    assert all(sorted(r) == list(range(n)) for r in rows)
    assert 1 <= sum(cycle_order(r) == n for r in rows) <= 2
    assert sum(len(components(r)) == 1 for r in rows) == 1

    # Decode the table entries via the five reference transports.
    rec = []
    for i in (1, 2):
        for j in (1, 2):
            data = []
            for h in range(n):
                v = h
                for _ in range(i):
                    v = q[v]
                for _ in range(j):
                    v = p[v]
                for _ in range(3 - i):
                    v = q[v]
                data.append(v % n)
            assert data == table[i][j]
            rec.append(data)
    b = (n - 1) // 2 - len(old)
    recovered = [rec[-1][2 * (b + i)] // 2 - b for i in range(len(old))]
    assert recovered == old
    assert [z // 3 for z in recovered[::3]] == x
    assert [z // 3 for z in recovered[1::3]] == y

    clock = list(range(1, len(old))) + [0]
    m = after(inverse(old), clock)
    original = filled_group({"l": old, "m": m}, ("l", "m", "mLMl"))
    cubic = filled_group({"p": p, "q": q}, ("p", "q", "QPqp"))
    words = positive(rec[2], rec[1], rec[3])

    for group in (original, cubic, words):
        group.simplify()
        assert group.abelianisation() == original.abelianisation()
        assert (group.countGenerators() == 0) == (original.countGenerators() == 0)

    if original.countGenerators():
        assert not original.abelianisation().isTrivial()

    if which("gap"):
        expected = 9 * (factorial(n) // 2) ** 9
        code = (
            f"p:=PermList({[a + 1 for a in p]});; q:=PermList({[a + 1 for a in q]});;\n"
        )
        code += f"Print(Size(Group(p,q))={expected});\nQUIT;\n"
        result = run(
            ["gap", "-q", "-b"],
            input=code,
            text=True,
            capture_output=True,
            check=True,
            timeout=600,
        )
        assert result.stdout.strip() == "true", result
        print("GAP verified the exact image order at block size", n)
    return original.countGenerators() == 0


if __name__ == "__main__":
    rng = Random(917)
    outcomes = {check([0], [0]), check([1, 0], [0, 1])}
    for size in (3, 4, 5):
        outcomes.add(
            check(rng.sample(range(size), size), rng.sample(range(size), size))
        )
    assert outcomes == {True, False}
    print(
        "Checked the marker, the nine commutator orders, the inverse and both outcomes."
    )
