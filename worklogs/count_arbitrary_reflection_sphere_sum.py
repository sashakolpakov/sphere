"""Exact full symmetric sphere sum over the reflection pair in every odd degree."""
from argparse import ArgumentParser
from collections import Counter, defaultdict
from functools import cache
from math import factorial, gcd, isqrt, lcm, prod

from verify_coprime_noncrossing_sphere_systems import partitions
from verify_prime_power_noncrossing_sphere_sum import narayana, refinements


def denominator(parts):
    return prod(factorial(k) for k in Counter(parts).values())


@cache
def all_passports(n):
    groups = defaultdict(list)
    for shape in partitions(n):
        groups[len(shape)].append((shape,denominator(shape)))
    counts = Counter()
    for u in range(1,n+1):
        v = n+1-u
        factor = n*factorial(u-1)*factorial(v-1)
        for black,bden in groups[u]:
            for white,wden in groups[v]:
                counts[black,white] = factor//(bden*wden)
    return counts


def project(fixed,d):
    if fixed is None:
        return None
    return tuple(x % d for x in fixed[:d])


def coprime_sets(n,fixed=None):
    divisors = [d for d in range(2,n) if n%d==0 and
                (fixed is None or all(x%d==fixed[i%d]%d for i,x in enumerate(fixed)))]

    def extend(start, chosen, degree):
        for i in range(start,len(divisors)):
            d = divisors[i]
            if n%(degree*d)==0 and gcd(degree,d)==1:
                group = (*chosen,d)
                yield group
                yield from extend(i+1,group,degree*d)
    yield from extend(0,(),1)


def product_shape(a,b):
    values = []
    for x in a:
        for y in b:
            values.extend([lcm(x,y)]*gcd(x,y))
    return tuple(sorted(values))


@cache
def intersections(moduli,fixed=None):
    if len(moduli)==1:
        return primitive_passports(moduli[0],fixed)
    n = prod(moduli)
    result = Counter()
    for (a,b), k in intersections(moduli[:-1],project(fixed,prod(moduli[:-1]))).items():
        for (c,d), s in primitive_passports(moduli[-1],project(fixed,moduli[-1])).items():
            black = product_shape(a,c)
            white = product_shape(b,d)
            if len(black)+len(white)==n+1:
                result[black,white] += k*s
    return result


@cache
def fibre_shapes(b, defect):
    choices = []
    for increments in partitions(defect):
        ones = b-defect-len(increments)
        if ones<0:
            continue
        shape = (1,)*ones + tuple(x+1 for x in increments)
        numerator = b*factorial(len(shape)-1)
        weight, remainder = divmod(numerator,denominator(shape))
        assert remainder==0
        choices.append((shape,weight))
    return choices


def refined_passports(parent,b):
    if b==1:
        yield parent,1
        return
    black,white = parent
    cycles = [(0,x) for x in black]+[(1,x) for x in white]
    output = [[],[]]

    def choices(i, remaining):
        defects = (remaining,) if i == len(cycles)-1 else range(remaining+1)
        for defect in defects:
            for shape, multiplicity in fibre_shapes(b,defect):
                yield defect, shape, multiplicity

    if not cycles:
        return
    # A frame stores the output length before choosing this meridian's shape.
    frames = [(b-1, 1, 0, choices(0,b-1))]
    while frames:
        i = len(frames)-1
        remaining, weight, offset, options = frames[-1]
        side, length = cycles[i]
        del output[side][offset:]
        choice = next(options,None)
        if choice is None:
            frames.pop()
            continue
        defect, shape, multiplicity = choice
        output[side].extend(length*k for k in shape)
        new_weight = weight*multiplicity
        if i+1 == len(cycles):
            count, remainder = divmod(new_weight,b)
            assert remainder == 0
            yield tuple(tuple(sorted(row)) for row in output), count
        else:
            rest = remaining-defect
            next_side = cycles[i+1][0]
            frames.append((rest,new_weight,len(output[next_side]),choices(i+1,rest)))


@cache
def primitive_passports(n,fixed=None):
    result = all_passports(n).copy()
    for moduli in coprime_sets(n,fixed):
        b = n//prod(moduli)
        sign = (-1)**len(moduli)
        for parent, multiplicity in intersections(moduli,project(fixed,prod(moduli))).items():
            for shape, ways in refined_passports(parent,b):
                result[shape] += sign*multiplicity*ways
    assert min(result.values())>=0
    return +result


@cache
def primitive_counts(n,fixed=None):
    result = narayana(n)
    for moduli in coprime_sets(n,fixed):
        degree = prod(moduli)
        if len(moduli)==1:
            base = primitive_counts(degree,project(fixed,degree))
        else:
            base = Counter()
            for (black,_),ways in intersections(moduli,project(fixed,prod(moduli))).items():
                base[len(black)] += ways
        contribution = refinements(degree,n//degree,base)
        if len(moduli)%2:
            result.subtract(contribution)
        else:
            result.update(contribution)
    assert min(result.values())>=0
    return +result


def symmetric_count(n):
    if n<1 or n%2==0:
        raise ValueError("the retained reflection pair in this calculation has odd degree")
    if n==1:
        return 1
    if n==3:
        return 5
    counts = primitive_counts(n)
    if n%4==1:
        return sum(ways for u,ways in counts.items() if (n-u)%2)
    prime = all(n%d for d in range(2, isqrt(n)+1))
    return sum(counts.values()) - (n+2 if prime else 0)


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("degree",type=int)
    print(symmetric_count(parser.parse_args().degree))
