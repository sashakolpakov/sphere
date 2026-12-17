"""Count ribbon-rose edge pairings with a given rotation and planar orbit map."""
from argparse import ArgumentParser
from itertools import combinations
from math import comb


def planar_orbit_count(rank, period):
    if rank < 1 or period < 1 or (2*rank)%period:
        raise ValueError("period must divide the positive number of darts")
    darts = 2*rank//period
    total = 0
    for edges in range(darts//2+1):
        if period%2 and darts != 2*edges:
            continue
        catalan = comb(2*edges,edges)//(edges+1)
        total += comb(darts,2*edges)*catalan*period**edges
    return total


def pairings(points):
    if not points:
        yield ()
        return
    first, *rest = points
    for i, partner in enumerate(rest):
        for others in pairings(rest[:i]+rest[i+1:]):
            yield ((first,partner),*others)


def direct(rank, period):
    n = 2*rank
    d = n//period
    total = 0
    for pairing in pairings(tuple(range(n))):
        mate = {}
        for a,b in pairing:
            mate[a],mate[b] = b,a
        if any(mate[(i+d)%n] != (mate[i]+d)%n for i in range(n)):
            continue
        chords = [(i,mate[i]%d) for i in range(d) if i<mate[i]%d]
        if any(a<c<b<e or c<a<e<b for (a,b),(c,e) in combinations(chords,2)):
            continue
        total += 1
    return total


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("rank",type=int)
    parser.add_argument("period",type=int)
    parser.add_argument("--verify",action="store_true",help="independently enumerate full dart pairings")
    args = parser.parse_args()
    result = planar_orbit_count(args.rank,args.period)
    if args.verify:
        assert result == direct(args.rank,args.period)
    print(result)
