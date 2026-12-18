"""Check the rank argument and the literal diagonal return-word transfer."""

from verify_arbitrary_guard_permutations import on_cycles
from verify_quartic_symmetric_series import SEED, native_word
from verify_ribbon_obstruction_for_one_short_return import compose, inverse, native_betti, orbits


def table(g, s, f, r):
    n = len(r)
    a = tuple(g) + tuple(2*n+i for i in f)
    a += tuple(n+i for i in inverse(f)) + tuple(3*n+i for i in s)
    t = tuple(range(n, 4*n)) + tuple(r)
    return a, t


def count(p):
    return len(orbits(range(len(p)), p))


def check_bound(g, s, r):
    n = len(r)
    a, t = table(g, s, tuple(range(n)), r)
    assert len(orbits(range(4*n), a, t)) == 1
    b0 = compose(g, r)
    theta = compose(r, compose(s, inverse(r)))
    b = compose(theta, b0)
    components0 = len(orbits(range(n), g, r))
    old_rank = n - count(g) + components0 - count(b0)
    beta = n - count(g) - count(s) + len(orbits(range(n), g, s))
    twice_mergers = n - count(s) + count(b0) - count(b)
    assert twice_mergers >= 2*(components0-1)
    assert native_betti(a, t) >= old_rank + beta + twice_mergers + 1-components0


def reduced_append(word, letter):
    if word and word[-1] == -letter:
        word.pop()
    else:
        word.append(letter)


def check_diagonal(f, old_t):
    n = len(f)
    back = inverse(f)
    r = compose(old_t, compose(back, back))
    a, t = table(f, f, f, r)
    assert len(orbits(range(4*n), a, t)) == 1
    assert native_betti(a, t) == native_betti(f, old_t)
    big_w = native_word(a, t)
    old_w = native_word(f, old_t)
    for start in range(n):
        site = start
        seen = []
        for sign in (2, 1, -2, 1, 2) * 2:
            role, i = divmod(site, n)
            if sign == 1:
                reduced_append(seen, -(1+back[i]) if role == 2 else 1+i)
                site = a[site]
            elif sign == 2:
                if role == 3:
                    reduced_append(seen, n+1+i)
                site = t[site]
            else:
                site = inverse(t)[site]
                if site >= 3*n:
                    reduced_append(seen, -(1+site-2*n))
        expected = []
        i = start
        for sign in (1, 1, 2, 1, -2, 1, 2):
            if sign == 1:
                reduced_append(expected, 1+i)
                i = f[i]
            elif sign == 2:
                reduced_append(expected, n+1+i)
                i = r[i]
            else:
                i = inverse(r)[i]
                reduced_append(expected, -(n+1+i))
        assert seen == expected and site == old_w[start] == i
        assert big_w[n+start] == n+start and big_w[2*n+start] == 2*n+start


if __name__ == "__main__":
    check_diagonal(*SEED)
    for n in (4, 9, 17):
        clock = on_cycles(n, list(range(n)))
        g = on_cycles(n, [0, 1, 2])
        s = on_cycles(n, list(reversed(range(2, n))))
        check_bound(g, s, clock)
        check_bound(tuple(range(n)), clock, tuple(range(n)))
        check_diagonal(s, clock)
    print("Four-role rank bounds and literal diagonal return words agree at every tested site.")
