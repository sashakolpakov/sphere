"""Enumerate chain matchings and compare their compressed orders, words and sizes."""
from collections import Counter, defaultdict
from math import comb, factorial, prod

from verify_incidence_path_splices import cycles
from verify_mixed_face_port_maps import compose, inverse, orbit


def lengths(total, blocks):
    if blocks == 1:
        yield (total,)
        return
    for first in range(1, total-blocks+2):
        for rest in lengths(total-first, blocks-1):
            yield (first, *rest)


def matchings(items):
    if not items:
        yield ()
        return
    first, *rest = items
    for i, second in enumerate(rest):
        for pairs in matchings(rest[:i]+rest[i+1:]):
            yield ((first, second), *pairs)


def count_cycles(p):
    return len(cycles(p))


def first_return(perm, starts):
    index = {dart: i for i, dart in enumerate(starts)}
    result = []
    for dart in starts:
        candidate = perm[dart]
        while candidate not in index:
            candidate = perm[candidate]
        result.append(index[candidate])
    return tuple(result)


def marked_word_elimination(j, d):
    # Positive symbols 1..s are paired generators. Larger signed symbols are
    # the formal base differences w_t. Eliminate across the actual tree edges.
    s = len(j)
    words = {}
    chain = {}
    start = 0
    for t, size in enumerate(d):
        row = list(range(start, start+size))
        start += size
        for i in row:
            chain[i] = t
        words[t] = [min(i, j[i])+1 if i < j[i] else -(j[i]+1) for i in row] + [-(s+1+t)]
    for i, mate in enumerate(j):
        if i > mate:
            continue
        a, b = chain[i], chain[mate]
        if a == b:
            return None
        left, right = words[a], words.pop(b)
        x, y = left.index(i+1), right.index(-i-1)
        words[a] = left[x+1:] + left[:x] + right[y+1:] + right[:y]
        for dart, owner in chain.items():
            if owner == b:
                chain[dart] = a
    omega = [None]*len(d)
    for word in words.values():
        order = [-letter-s-1 for letter in reversed(word)]
        for t, u in zip(order, order[1:]+order[:1]):
            omega[t] = u
    return tuple(omega)


def ternary_catalan(n):
    return comb(3*n, n) // (2*n+1)


def expand(q, starts, chain_rotation):
    distribution = list(range(len(chain_rotation)))
    for t, i in enumerate(starts):
        distribution[i] = starts[q[t]]
    return compose(distribution, chain_rotation)


def verify(k, c):
    s = 2*(k-c)
    all_pairs = list(matchings(list(range(s))))
    order_counts = Counter()
    path_counts = defaultdict(Counter)
    # This four-arc base has cyclic simple dual. The other bases are directed polygons.
    p0 = (1, 0, 3, 2) if k == 4 else tuple((i+1) % k for i in range(k))
    rho0 = (3, 2, 1, 0) if k == 4 else p0
    sigma0 = compose(inverse(p0), rho0)
    for d in lengths(s, k):
        rotation = []
        starts = []
        for size in d:
            i = len(rotation)
            starts.append(i)
            rotation.extend([*range(i+1, i+size), i])
        p, rho = (expand(q, starts, rotation) for q in (p0, rho0))
        sigma = compose(inverse(p), rho)
        for pairs in all_pairs:
            j = list(range(s))
            for a, b in pairs:
                j[a], j[b] = b, a
            contour = compose(j, inverse(rotation))
            if count_cycles(contour) != c:
                # A nontree graph can still have the same number of boundaries;
                # the word gluing below checks the forest requirement independently.
                continue
            omega = marked_word_elimination(j, d)
            if omega is None:
                continue
            assert omega == first_return(contour, starts)
            for q, q0 in ((p, p0), (rho, rho0)):
                assert count_cycles(compose(inverse(q), j)) == count_cycles(compose(omega, inverse(q0)))
            assert ((orbit(sigma, compose(inverse(rho), j)) == s)
                    == (orbit(sigma0, compose(inverse(rho0), omega)) == k))
            order_counts[omega] += 1
            if max(d) <= 2:
                path_counts[tuple(i for i, v in enumerate(d) if v == 1)][omega] += 1
    for omega, count in order_counts.items():
        components = cycles(omega)
        assert count == prod(ternary_catalan(len(row)-1) for row in components)
        for ends, stock in path_counts.items():
            expected = 1
            for row in components:
                points = [i for i, x in enumerate(row) if x in ends]
                if len(points) != 2:
                    expected = 0
                    break
                p = points[1] - points[0] - 1
                expected *= comb(len(row)-2, p)
            assert stock[omega] == expected
    if c == 1:
        assert len(order_counts) == factorial(k-1)
    print(k, "arcs", c, "components", len(order_counts), "orders", sum(order_counts.values()), "matchings")


if __name__ == "__main__":
    for k in range(2, 7):
        for c in range(1, k//2+1):
            verify(k, c)
