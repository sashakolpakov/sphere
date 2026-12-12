"""Check two-face bivalent sewings and the finite-group residue calculation."""

from itertools import permutations, product
from math import factorial

if not __debug__:
    raise RuntimeError("Run without Python optimization; this verifier uses assertions.")


def cycles(successor):
    seen = set()
    result = []
    for start in range(len(successor)):
        if start in seen:
            continue
        cycle = []
        site = start
        while site not in seen:
            seen.add(site)
            cycle.append(site)
            site = successor[site]
        assert site == start
        result.append(tuple(cycle))
    return result


def two_face_words(h):
    """Use one oriented h-cycle pi per list starting at site 0."""
    result = []
    for rest in permutations(range(1, h)):
        tour = (0, *rest)
        inverse = [None] * h
        for site, previous in zip(tour, tour[-1:] + tour[:-1], strict=True):
            inverse[site] = previous
        u_cycles = cycles(inverse)
        v_cycles = cycles(tuple((site - 1) % h for site in inverse))
        assert len(u_cycles) == 1
        if len(v_cycles) == 1:
            result.append((u_cycles[0], tuple((site + 1) % h for site in v_cycles[0])))
    return result


def multiplication_table(elements):
    indices = {value: index for index, value in enumerate(elements)}
    assert elements[0] == tuple(range(len(elements[0])))
    return [[indices[tuple(a[i] for i in b)] for b in elements] for a in elements]


def surface_hom_counts(table, max_genus):
    """Count products of commutators by convolution, including the empty product."""
    size = len(table)
    inverse = [row.index(0) for row in table]
    commutators = [0] * size
    for a in range(size):
        for b in range(size):
            value = table[table[table[a][b]][inverse[a]]][inverse[b]]
            commutators[value] += 1
    product_counts = [1] + [0] * (size - 1)
    result = [1]
    for _ in range(max_genus):
        updated = [0] * size
        for x, first in enumerate(product_counts):
            for y, second in enumerate(commutators):
                updated[table[x][y]] += first * second
        product_counts = updated
        result.append(product_counts[0])
    return result


def native_hom_count(table, h, words):
    count = 0
    for values in product(range(len(table)), repeat=h):
        for word in words:
            state = 0
            for site in word:
                state = table[state][values[site]]
            if state != 0:
                break
        else:
            count += 1
    return count


def main():
    stocks = {}
    for h in (3, 5, 7, 9):
        stock = two_face_words(h)
        assert len(stock) * (h + 1) == 2 * factorial(h - 1)
        if h <= 5:
            stocks[h] = stock
        print(f"{h} generators, {len(stock)} oriented two-face sewings")

    s3 = list(permutations(range(3)))
    d8 = [tuple((sign * x + shift) % 4 for x in range(4)) for sign in (1, -1) for shift in range(4)]
    for name, elements in (("S3", s3), ("D8", d8)):
        table = multiplication_table(elements)
        counts = surface_hom_counts(table, 20)
        residue_cases = 0
        for p in (2, 3, 5, 7, 11):
            for genus in range(1, len(counts)):
                if len(table) % p and (2 * genus) % (p - 1) == 0:
                    assert counts[genus] % p == 1
                    residue_cases += 1
        native_cases = 0
        for h, stock in stocks.items():
            for words in stock:
                assert native_hom_count(table, h, words) == counts[(h - 1) // 2]
                native_cases += 1
        print(f"{name}, {native_cases} native word checks and {residue_cases} modular checks")


if __name__ == "__main__":
    main()
