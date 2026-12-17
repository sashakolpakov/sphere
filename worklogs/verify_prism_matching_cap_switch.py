"""Check independent replacements of two top caps on the corrected prism path."""

from itertools import combinations
from random import Random

from verify_free_cotree_prism_terminal import ordinary_chart, terminal_chart
from verify_reversing_cycle_registrations import group_from_words, signed_words


def switch(corner, r, l, j):
    n = len(r)
    m = n//4
    i, k = j-5, j-1
    assert j % 3 == 2 and j >= 5
    sq = 3*m+j
    t, rt, rb, bb = 3*sq+1, 3*r[sq], 3*(n+r[sq])+1, 3*(n+sq)
    assert corner[t] == bb and corner[rt] == rb
    aa, cc, ii, kk = (3*z+2 for z in (l, 2*m+l, 2*m+i, 3*m+k))
    assert corner[aa] == cc and corner[ii] == kk
    for a, b in ((t, rt), (rb, bb), (aa, kk), (cc, ii)):
        corner[a], corner[b] = b, a


def close_last_pair(corner, r, pi):
    n = len(r)
    m = n//4
    s, j = m-3, m-1
    assert pi[s] == j
    sq = 3*m+s
    t, rt, rb, bb = 3*sq+1, 3*r[sq], 3*(n+r[sq])+1, 3*(n+sq)
    assert corner[t] == bb and corner[rt] == rb
    aa, cc, dd = (3*z+2 for z in (j, 2*m+j, 3*m+j))
    assert corner[aa] == cc and corner[dd] == dd
    corner[cc] = cc
    for a, b in ((t, rt), (rb, bb), (aa, dd)):
        corner[a], corner[b] = b, a


def test(chart, oriented, terminal=False):
    pi, free, r, b, q, labels, old, initial = chart
    n = len(r)
    corner = initial[:]
    used = set()
    for l, j in oriented:
        assert l in free and pi[l] == j and not used.intersection((l, j))
        used.update((l, j))
        switch(corner, r, l, j)
    if terminal:
        close_last_pair(corner, r, pi)
    connected, euler = ordinary_chart(b, corner)
    assert connected
    group = group_from_words(n, [*old, *signed_words(corner, q, labels)])
    assert group.countGenerators() == len(free)//2-len(oriented)-int(terminal)
    assert group.countRelations() == 0
    return euler


class Ordered:
    def shuffle(self, indices):
        indices.sort()


def main():
    rng = Random(94102)
    count = 0
    for holes in range(2, 17, 2):
        ordered = terminal_chart(holes, Ordered())
        pi, free = ordered[:2]
        adj = [(l, pi[l]) for l in sorted(free) if l < pi[l] and pi[l]//3 == l//3+1]
        assert len(adj) == holes//2-1
        assert test(ordered, adj) == 2
        last = 3*holes-3
        assert test(ordered, adj+[(last, last+2)]) == 0
        assert test(ordered, adj, terminal=True) == 2
        count += 3

        chart = terminal_chart(holes, rng)
        pi, free = chart[:2]
        targets = [(l, j) if j % 3 == 2 else (j, l)
                   for l in sorted(free) for j in (pi[l],) if l < j]
        choices = (list(combinations(targets, 1))+[targets] if holes <= 10 else
                   [targets[:len(targets)//2], targets])
        for chosen in choices:
            test(chart, chosen)
            count += 1
    print(count, "full signed groups and connected ordinary charts under simultaneous cap switches.")


if __name__ == '__main__':
    main()
