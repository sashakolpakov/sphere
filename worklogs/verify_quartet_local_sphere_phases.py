"""A short signed certificate and native sphere recognition for all eight-position pairings."""

import argparse
from collections import Counter
from itertools import permutations, product

from regina import engine as regina
from census_crossing_triples_above_seven_sites import sphere
from verify_tree_shore_positive_cycles import compose, cycles, inverse, native_table

LOCAL_ORDERS = tuple(permutations(range(4)))


CERTIFICATES = """
0AAAA 0AAAD 0AAAA 0AADA 0AAFL 0AADA 0AAAA 0AAAA 0AAFD 0AAAD 0AAAI 0AADA 0AAAA 0AAAF 0AAAA
0ADAA 0ADAD 0ADAA 0AFLA 0ADCC 0AFLA 0ADAA 0ADCC 0AFAA 0AFAL 0ADVF 0AFLA 0ADAA 1AEAF 0ADAA
0AAAA 0AAAD 0AAAA 0AAAA 0AAPF 0AAAA 0AFDA 0AAAL 1ACCU 0CPAF 0BAAU 0AAAA 0AFDA 0AFFP 0AFDA
0AADA 0AAFL 0AADA 0AAIA 0AAOA 0AAIA 0ADAA 0AAAD 0AALA 0AFAL 0AACA 0AAFI 0ADAA 0AFIB 0ABGD
0AAAA 0AAAA 0AAFD 0AAFA 8CLCA 0AMAD 0AAAA 0AAIB 0AAOI 0AAAA 0AAEV 0AAAA 0AFAD 0AFIC 0AFDA
0AAAD 0AAAI 0AADA 8IOAA 0BFOF 0AAIA 0AAAD 0AAFI 0ACVE 0AAAI 0AAAD 0AAIA 0ADAA 0ADAF 0ADAA
0AAAA 0AAAF 0AAAA 0AAFA 0AFOF 0AAFA 0AAAA 0AAAA 0AFOO 0AAAF 0AFFO 0AAFA 0AAAA 0AAAF 0AAAA
""".split()


def fixed_point_free_pairings(n):
    return [p for p in permutations(range(n))
            if all(p[i] != i and p[p[i]] == i for i in range(n))]


def local_rows(pairing, certificate):
    red_count = len(pairing)
    n = 2 * red_count
    phases = int(certificate[0], 16)
    a, b = [0] * n, [0] * n
    red = tuple(i ^ 1 for i in range(n))
    blue = tuple(i if i in (0, n - 1) else 1 + ((i - 1) ^ 1) for i in range(n))
    small = [i for i in range(red_count) if i < pairing[i]]
    for j, i in enumerate(small):
        partner = pairing[i]
        quartet = (2 * i, 2 * i + 1, 2 * partner, 2 * partner + 1)
        order = LOCAL_ORDERS[ord(certificate[1+j]) - ord('A')]
        for k, x in enumerate(quartet):
            a[x] = quartet[k ^ 2 ^ ((phases >> j) & 1)]
            b[x] = quartet[order[k]]
    return red, blue, tuple(a), tuple(b)


def local_group(pairing, r, v, a, b):
    n = len(r)
    p = compose(b, a)
    pinv = inverse(p)
    # Cross-family surface vertices labelled by the old red positions.
    base = list(range(len(pairing)))
    for s in range(n):
        source = base[pinv[s] // 2]
        target = base[v[s] // 2]
        if source != target:
            base = [source if i == target else i for i in base]
    assert len(cycles(compose(p, v))) + len(cycles(compose(compose(p, r), v))) + len(pairing) - n == 2 * len(set(base))
    keep = {i: j for j, i in enumerate(i for i in range(len(pairing)) if i != base[i])}
    young = [i for i, target in enumerate(pairing) if i < target]
    group = regina.GroupPresentation(len(keep) + len(young))
    for orbit in cycles(b):
        word = regina.GroupExpression()
        for s in orbit:
            u, w = pinv[s] // 2, v[s] // 2
            if u in keep:
                word.addTermLast(keep[u], -1)
            if w in keep:
                word.addTermLast(keep[w], 1)
            old = young.index(min(w, pairing[w]))
            word.addTermLast(len(keep) + old, 1 if w < pairing[w] else -1)
        group.addRelation(word)
    return group


def unsigned_census(m):
    choices = ''.join(chr(65 + i) for i in range(24))
    total = covered = 0
    n = 2*m
    new = tuple(range(n, 2*n))
    for pairing in fixed_point_free_pairings(m):
        count = 0
        for code in product(choices, repeat=m//2):
            r, v, a, b = local_rows(pairing, '0' + ''.join(code))
            t = a + tuple(n + x for x in b)
            count += sphere(r + new, new + v, t)
        total += count
        covered += bool(count)
        print(pairing, count, flush=True)
    assert (covered, total) == {6: (15, 1750), 8: (101, 29896)}[m]
    print("pairings admitting a sphere", covered, "sphere registrations", total)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--unsigned-census", type=int, choices=(6, 8))
    args = parser.parse_args()
    if args.unsigned_census:
        unsigned_census(args.unsigned_census)
        raise SystemExit
    signatures = set()
    counts = Counter()
    pairings = fixed_point_free_pairings(8)
    assert len(CERTIFICATES) == len(pairings) == 105
    for pairing, certificate in zip(pairings, CERTIFICATES):
        r, v, a, b = local_rows(pairing, certificate)
        group = local_group(pairing, r, v, a, b)
        group.simplify()
        counts[group.countGenerators()] += 1
        n = len(r)
        new = tuple(range(n, 2*n))
        table = native_table(r + new, new + v, a + tuple(n + x for x in b))
        assert table.isSphere()
        signatures.add(table.isoSig())
    assert counts[0] == 105
    print("pairings", len(pairings), "distinct unmarked outputs", len(signatures),
          "local presentations simplified to trivial", counts[0])
