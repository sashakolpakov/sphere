"""Verify five-slot dilation and its single fixed odd-path block quotient."""

from verify_fixed_odd_path_block_quotients import target_from
from verify_perfect_matching_cubic_mother import after, compare, inverse, positive
from verify_polygon_interval_substitution import concat, inflate
from verify_two_block_cubic_six_words import filled_group


def pure(x):
    n = len(x)
    y = after(inverse(x), list(range(1, n)) + [0])
    return filled_group(dict(x=x, y=y), ('x', 'y', 'yXYx'))


def dilation(x):
    l = inverse(x)
    return tuple(5*j+s for j in l for s in range(5))


def verify_dilation(x):
    assert after(x, after(x, x)) == list(range(len(x)))
    compare(pure(x), pure(dilation(x)))


def check(source):
    x = concat(inflate((1, 2, 0), (source, (), ())), (0,))
    assert x[-1] == len(x)-1
    verify_dilation(x)
    n = len(x)
    k = 5*n+2
    fine = (0,) + tuple(i+1 for i in dilation(x)) + (k-1,)
    l = [(fine[1+5*q]-1)//5 for q in range(n)]
    recovered = inverse(l)
    assert tuple(recovered[i+1]-1 for i in range(len(source))) == source
    t = target_from(fine)
    assert t[1] == -1 and all((t[j]+j) % 5 == 0 for j in t)
    assert all(t[-(5*q+i)] == 5*(n-l[n-q])+i
               for q in range(1, n+1) for i in range(-2, 3))
    u = [(-j) % (2*k+1) for j in range(2*k+1)]
    v = [(-j-1) % (2*k+1) for j in range(2*k+1)]
    a = [t[j if j <= k else j-2*k-1] % (2*k+1) for j in range(2*k+1)]
    for group in (pure(source), pure(x), pure(fine), positive(u, v, a)):
        group.simplify()
        assert group.countGenerators() == 0


if __name__ == '__main__':
    verify_dilation((2, 0, 1))
    check((1, 2, 0))
    check((1, 2, 0, 4, 5, 3))
    print('Verified the five-slot native transfer, fixed quotient and inverse.')
