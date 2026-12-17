"""Check the packet formula and ranks of the original three-role relations."""
from fractions import Fraction


def compose(p, q):
    return [p[j] for j in q]


def inverse(p):
    result = [0] * len(p)
    for i, j in enumerate(p):
        result[j] = i
    return result


def cycles(p):
    unseen = set(range(len(p)))
    count = 0
    while unseen:
        i = next(iter(unseen))
        count += 1
        while i in unseen:
            unseen.remove(i)
            i = p[i]
    return count


def rank_check(k, triples):
    pi = list(range(k))
    for i, j, l in triples:
        assert pi[i] == i and pi[j] == j and pi[l] == l and len({i, j, l}) == 3
        pi[i], pi[j], pi[l] = j, l, i
    h = len(triples)
    m = 9*k
    sigma = [3*(pi[j] if r < 2 else j) + r for j in range(k) for r in range(3)]
    a = [3*sigma[j]+2-t for j in range(3*k) for t in range(3)]
    b = [(i+1) % m for i in range(m)]
    c = compose(b, a)
    u = compose(a, compose(inverse(b), inverse(c)))
    v = compose(b, compose(inverse(c), inverse(a)))
    assert cycles(u) == 6*k+1 and cycles(v) == 3*k
    assert cycles(compose(v, u)) == 1
    assert all(u[i] == i for i in range(m) if i % 3)
    assert compose(v, compose(v, v)) == list(range(m))
    alpha, beta = compose(a, a), compose(b, b)
    assert m+1-cycles(alpha)-cycles(beta) == 12*h
    assert cycles(compose(inverse(beta), alpha)) == 1
    squared_readout = [alpha[9*j]//9 for j in range(k)]
    assert compose(squared_readout, squared_readout) == pi

    # Compute nullities on the 3m original generators, independently of
    # the free-product quotient in the proof.
    dimensions = []
    for modulus in (0, 3):
        pivots = {}
        for r, t in enumerate((a, b, c)):
            for i in range(m):
                one = 1 if modulus else Fraction(1)
                row = {r*m+i: one, ((r+1) % 3)*m+t[i]: one, ((r-1) % 3)*m+i: -one}
                while row:
                    lead = min(row)
                    coefficient = row[lead]
                    if lead not in pivots:
                        scale = pow(coefficient, -1, modulus) if modulus else 1/coefficient
                        pivots[lead] = {j: (v*scale) % modulus if modulus else v*scale
                                        for j, v in row.items()}
                        break
                    for j, v in pivots[lead].items():
                        value = row.get(j, 0) - coefficient*v
                        if modulus:
                            value %= modulus
                        if value:
                            row[j] = value
                        else:
                            row.pop(j, None)
        dimensions.append(3*m-len(pivots))
    assert dimensions == [4*h, 3*k-2*h]
    print(f"k={k}, h={h}, native nullities (Q, F3)={tuple(dimensions)}")


if __name__ == "__main__":
    rank_check(3, [])
    rank_check(5, [(0, 3, 2)])
    rank_check(9, [(1, 5, 7), (0, 6, 2)])
