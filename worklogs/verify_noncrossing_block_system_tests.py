"""Check the local exclusion count on ordinary and reflected noncrossing pages."""
from math import comb
from verify_hamilton_pair_sphere_atoms import cycle_count, noncrossing_permutations
from verify_two_return_port_order_mass import compose, inverse


def catalan(n):
    return comb(2*n, n) // (n+1)


def tests(q, d, reflected):
    used = set()
    selected = []
    for i in range(q):
        j, k = (i+1) % q, (i+d) % q
        support = {i, j, k}
        if reflected:
            mirror = {-s % q for s in support}
            if not support.isdisjoint(mirror):
                continue
            support.update(mirror)
        if used.isdisjoint(support):
            selected.append((i, j, k))
            used.update(support)
    return selected


def check(q):
    pages = noncrossing_permutations(q)
    a = tuple(-i % q for i in range(q))
    for reflected in (False, True):
        if reflected and q % 2 == 0:
            continue
        stock, n, count = pages, q, catalan
        if reflected:
            stock = [y for y in pages if compose(a, compose(y, a)) == inverse(y)]
            n = q // 2
            count = lambda m: comb(2*m+1, m)
            signed = sum((-1)**((sum(y[i] == a[i] for i in range(q))-1)//2) for y in stock)
            assert signed == catalan(n)
        assert len(stock) == count(n)
        for d in range(2, q):
            if q % d:
                continue
            sample = tests(q, d, reflected)
            avoided = preserved = 0
            for y in stock:
                hit = any(y[i] == j and y[j] == i and y[k] == k for i, j, k in sample)
                invariant = all(y[i] % d == y[(i+d) % q] % d for i in range(q))
                assert not (hit and invariant)
                avoided += not hit
                preserved += invariant
            predicted = sum((-1)**j * comb(len(sample), j) * count(n-3*j)
                            for j in range(len(sample)+1))
            if not reflected:
                b = q // d
                assert preserved == catalan(d) * comb((d+1)*b, b) // (q+1)
            assert avoided == predicted
            print(q, d, reflected, preserved, avoided)
    signed = sum((-1)**(q-cycle_count(y)) for y in pages)
    assert signed == (0 if q % 2 == 0 else (-1)**(q//2)*catalan(q//2))


if __name__ == "__main__":
    for degree in range(3, 12):
        check(degree)
