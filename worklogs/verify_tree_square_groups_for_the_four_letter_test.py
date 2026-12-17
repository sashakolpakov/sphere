"""Census the phase-five residual at the transitive two-colour tree threshold."""

from collections import Counter
from math import comb

from verify_full_wreath_native_doubling import compose, cycles, inverse
from verify_modular_socket_chain import all_pairings
from verify_reversing_cycle_registrations import group_from_words


def noncrossing_names(k):
    """Restricted-growth strings with no i,j,i,j subsequence for i != j."""
    names = [0] * k

    def extend(pos):
        if pos == k:
            yield tuple(names)
            return
        prefix = names[:pos]
        for label in range(2 + max(prefix)):
            if label in prefix:
                previous = pos - 1 - prefix[::-1].index(label)
                if set(prefix[:previous]) & set(prefix[previous+1:]):
                    continue
            names[pos] = label
            yield from extend(pos+1)

    yield from extend(1)


def rooted_trees(k):
    contour = tuple((i+1) % k for i in range(k))
    for names in noncrossing_names(k):
        a = list(range(k))
        for name in set(names):
            block = [i for i, t in enumerate(names) if t == name]
            for i, j in zip(block, block[1:] + block[:1]):
                a[i] = j
        a = tuple(a)
        b = compose(inverse(a), contour)
        assert len(list(cycles(a))) + len(list(cycles(b))) == k+1
        yield a, b


def n_matchings(k):
    for fixed in (range(k) if k % 2 else (None,)):
        for pairs in all_pairings(tuple(i for i in range(k) if i != fixed)):
            n = list(range(k))
            for i, j in pairs:
                n[i], n[j] = j, i
            yield tuple(n)


def square_group(a, b, n):
    u = compose(inverse(b), compose(inverse(a), b))
    v = compose(inverse(a), compose(b, a))
    d = compose(u, compose(n, v))
    if compose(d, n) != compose(n, d):
        return None
    labels = [0] * len(n)
    pairs = [(i,j) for i,j in enumerate(n) if i < j]
    for name, (i,j) in enumerate(pairs, 1):
        labels[i], labels[j] = name, -name
    rows = [[letter for letter in (labels[i], labels[v[j]], -labels[d[i]], -labels[v[i]])
             if letter] for i,j in pairs]
    return group_from_words(len(pairs), rows)


def main():
    expectations = {3: (3,0,0), 4: (14,0,6), 5: (40,15,0),
                    6: (96,0,24), 7: (504,42,28), 8: (1518,0,286)}
    for k, expected in expectations.items():
        matchings = list(n_matchings(k))
        count = Counter()
        for a,b in rooted_trees(k):
            count['trees'] += 1
            for n in matchings:
                group = square_group(a,b,n)
                if group is None:
                    continue
                count['commuting'] += 1
                homology = group.abelianisation()
                if group.countGenerators() == 0:
                    count['trivial'] += 1
                elif group.countGenerators() == 1 and homology.rank() == 0:
                    count['nontrivial finite cyclic'] += 1
                    count['C2'] += str(homology) == 'Z_2'
                count['zero binary rank'] += homology.rank() == 0 and homology.torsionRank(2) == 0
        assert count['trees'] == comb(2*k,k)//(k+1)
        assert tuple(count[key] for key in ('commuting','trivial','C2')) == expected
        print(k, 'trees', count['trees'], 'matchings per tree', len(matchings),
              'commuting', count['commuting'], 'zero binary rank', count['zero binary rank'],
              'trivial', count['trivial'], 'nontrivial finite cyclic', count['nontrivial finite cyclic'],
              'C2', count['C2'])
    example = ((1,2,0,4,3), (0,1,4,3,2), (2,1,0,4,3))
    assert square_group(*example).countGenerators() == 0


if __name__ == '__main__':
    main()
