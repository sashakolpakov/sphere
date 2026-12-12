"""Compare the cyclic decompositions with independent Regina ball and sphere censuses."""

from argparse import ArgumentParser
from collections import Counter
from fractions import Fraction
from regina import engine as R


def population(size, boundary, visit):
    seen = set()

    def pairing(faces, autos):
        def gluing(perms):
            tri = perms.triangulate()
            if not (tri.isBall() if boundary else tri.isSphere()):
                return
            sig = tri.isoSig()
            assert sig not in seen
            seen.add(sig)
            visit(tri, len(tri.findAllIsomorphisms(tri)))
        R.GluingPermSearcher3.findAllPerms(faces, autos, True, True, R.Flags_CensusPurge(), gluing)

    R.FacetPairing3.findAllPairings(size, R.BoolSet(boundary), 2 if boundary else 0, pairing)
    return len(seen)


def count(size):
    stock = Counter()

    def ball(tri, aut):
        frontier = [f for f in tri.triangles() if f.isBoundary()]
        assert len(frontier) == 2
        side_edges = {f.edge(i).index() for f in frontier for i in range(3)}
        assert len(side_edges) == 3
        if any(not f.isBoundary() and all(f.edge(i).index() in side_edges for i in range(3))
               for f in tri.triangles()):
            return
        sizes = [len({f.vertex(i).index() for i in range(3)}) for f in frontier]
        assert sizes in ([3, 3], [2, 2])
        kind, frames = ('J', 12) if sizes == [3, 3] else ('K', 4)
        stock[kind, tri.countVertices()-3] += Fraction(frames, aut)

    def sphere(tri, aut):
        for f in tri.triangles():
            if len({f.vertex(i).index() for i in range(3)}) == 3:
                stock['E', tri.countVertices()-3] += Fraction(12, aut)
            if f.triangleType() == R.TriangleType.DunceHat:
                stock['D', tri.countVertices()-1] += Fraction(12, aut)

    balls = population(size, True, ball)
    spheres = population(size, False, sphere)
    assert all(x.denominator == 1 for x in stock.values())
    return stock, (balls, spheres)


def evaluate(stock, u):
    return tuple(sum(int(count)*u**vertices for (flag, vertices), count in stock.items()
                     if flag == name) for name in 'JKED')


def inverse_one_minus(entries):
    result = [1]
    for n in range(1, len(entries)):
        result.append(sum(entries[i]*result[n-i] for i in range(1, n+1)))
    return result


def main(through):
    stocks = [Counter()]
    for n in range(1, through+1):
        stock, population_sizes = count(n)
        stocks.append(stock)
        print(f'n={n} balls/spheres={population_sizes} (J,K,E,D)={evaluate(stock, 1)}, '
              f'no extra vertices={evaluate(stock, 0)}', flush=True)
    # Both sides at size n have degree at most 4n in the extra-vertex weight.
    # More test points than the degree verifies the identities coefficientwise.
    for weight in range(4*through+1):
        j, k, e, d = zip(*(evaluate(stock, weight) for stock in stocks))
        through_words = inverse_one_minus(j)
        unrestricted_words = inverse_one_minus([u+2*v for u, v in zip(j, k)])
        assert tuple(through_words[1:]) == e[1:]
        assert tuple(3*(a-b) for a, b in zip(unrestricted_words, through_words)) == d


if __name__ == '__main__':
    parser = ArgumentParser(description=__doc__)
    parser.add_argument('--through', type=int, default=4)
    main(parser.parse_args().through)
