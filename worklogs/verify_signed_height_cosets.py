"""Check the signed coset readings and native Euler characteristics."""

from itertools import permutations
from math import factorial
from verify_growing_common_power_roots import compose, cycles, inverse


def check(m):
    sites = tuple(range(m+1))
    clock = (0,) + tuple(range(2, m+1)) + (1,)
    profiles = set()
    planar = 0
    genera = []
    for rest in permutations(sites[2:]):
        order = (1,) + rest
        d = list(sites)
        for i, j in zip(order, order[1:] + order[:1]):
            d[i] = j
        d = tuple(d)
        star = (1, 0) + sites[2:]
        positive, negative = [], []
        for _ in sites[1:]:
            b = compose(star, compose(inverse(d), compose(star, d)))
            positive.append(inverse(b)[0])
            negative.append(b[0])
            star = compose(clock, compose(star, inverse(clock)))
        assert positive == list(sites[1:]) and negative == list(inverse(d)[1:])
        profile = tuple(negative.index(i)+1 for i in positive)
        assert profile == d[1:]
        profiles.add(profile)
        relative = compose(inverse(clock), d)
        planar += len(cycles(relative))-1 == m
        doubled = tuple(2*(relative[i]-1)+(side ^ 1)
                        for i in sites[1:] for side in (0, 1))
        genera.append((2*m+2-3-len(cycles(doubled)))//2)
    assert len(profiles) == factorial(m-1) and planar == 1
    assert min(genera) == (m-1)//2
    print(f"m={m}, sign registrations={len(profiles)}, "
          f"planar natural marginals={planar}, minimum doubled genus={min(genera)}")


if __name__ == "__main__":
    for degree in (3, 5, 7):
        check(degree)
