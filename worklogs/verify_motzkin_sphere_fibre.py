"""Enumerate the fixed conjugate fibre, check its Euler test, recognize small outputs."""

from math import comb, factorial

from verify_two_return_port_order_mass import compose, cycles


def connectors(m):
    q = 2 * m + 1
    row = [(-i) % q for i in range(q)]
    row[0], row[1], row[-1] = 1, 0, q - 1

    def extend(remaining):
        if not remaining:
            yield tuple(row)
            return
        i, *rest = remaining
        yield from extend(rest)
        for j in rest:
            tail = [v for v in rest if v != j]
            for mate in (j, q - j):
                row[i], row[mate] = mate, i
                row[q - i], row[q - mate] = q - mate, q - i
                yield from extend(tail)
            row[i], row[q - i] = q - i, i
            row[j], row[q - j] = q - j, j
    yield from extend(list(range(2, m + 1)))


def check(m):
    q = 2 * m + 1
    a = tuple((-i) % q for i in range(q))
    b = tuple((1-i) % q for i in range(q))
    base = (1, 0, *range(2, q))
    conjugate = compose(base, compose(a, base))
    total = passed = 0
    for x in connectors(m):
        total += 1
        assert compose(x, compose(a, x)) == conjugate
        assert sum(i == j for i, j in enumerate(x)) == 1
        ax = compose(a, x)
        square = compose(ax, ax)
        assert {i for i, j in enumerate(square) if i != j} == {q - 1, 0, 1}
        sphere = 1 + len(cycles(ax)) + len(cycles(compose(b, x))) == q + 2
        if m <= 5:
            from verify_full_wreath_native_doubling import triangulation
            tri = triangulation((tuple(range(q)), a, b, x))
            assert sphere == (tri.isValid() and not tri.isIdeal() and tri.isSphere())
        passed += sphere
    r = m - 1
    assert total == sum(comb(r, 2*j) * factorial(2*j) // factorial(j) for j in range(r // 2 + 1))
    assert passed == sum(comb(r, 2*j) * (comb(2*j, j) // (j+1)) for j in range(r // 2 + 1))
    print(f'{q} sheets: {passed} spheres from {total} completions.')


if __name__ == '__main__':
    for m in (3, 5, 7, 9):
        check(m)
