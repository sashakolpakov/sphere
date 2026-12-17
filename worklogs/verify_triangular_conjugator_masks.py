"""Audit inverse-conjugator recovery from unpaired marks on literal witness rows."""

from collections import Counter
from itertools import permutations, product


def inverse(permutation):
    result = [0] * len(permutation)
    for i, j in enumerate(permutation):
        result[j] = i
    return tuple(result)


def cycles(permutation):
    unseen = set(range(len(permutation)))
    result = []
    while unseen:
        i = min(unseen)
        row = []
        while i in unseen:
            unseen.remove(i)
            row.append(i)
            i = permutation[i]
        result.append(tuple(row))
    return result


def certificates(variables, rows):
    """Enumerate all distinct-row triangular choices and all preferred occurrences."""
    owner = {i: a for a, block in enumerate(variables) for i in block}
    support = [{owner[i] for i in row} for row in rows]
    choices = [[j for j, cell in enumerate(support) if a in cell]
               for a in range(len(variables))]
    for witness in product(*choices):
        if len(set(witness)) != len(witness):
            continue
        available = set()
        while True:
            extended = available | {
                a for a, j in enumerate(witness) if support[j] <= available | {a}
            }
            if extended == available:
                break
            available = extended
        if len(available) != len(variables):
            continue
        hits = [tuple(i for i in rows[j] if owner[i] == a) for a, j in enumerate(witness)]
        for preferred in product(*hits):
            yield preferred, hits


def decode(r, s, preferred, predecessors, visits=None, seeds=()):
    """Return the recovered f-inverse, or None on an unresolved/malformed certificate."""
    preferred = set(preferred)
    pending = set(predecessors)
    visits = preferred if visits is None else set(visits)
    back = {}
    occupied = set()

    def register(p, q):
        if p in back or q in occupied:
            return False
        source, target = p, q
        while source not in back and target not in occupied:
            back[source] = target
            occupied.add(target)
            source, target = r[source], s[target]
        return source == p and target == q

    for p, q in seeds:
        if not register(p, q):
            return None
    while pending:
        progressed = False
        for q in sorted(pending):
            hit = q
            walked = set()
            while hit not in visits and hit in back and hit not in walked:
                walked.add(hit)
                hit = back[hit]
            if hit not in visits:
                continue
            orbit = [hit]
            x = r[hit]
            while x != hit:
                orbit.append(x)
                x = r[x]
            pivots = preferred.intersection(orbit)
            if len(pivots) != 1 or hit in back or q in occupied:
                return None
            if not register(pivots.pop(), q):
                return None
            pending.remove(q)
            progressed = True
        if not progressed:
            return None
    if len(back) < len(r):
        return None
    return tuple(back[i] for i in range(len(r)))


def run(limit=5):
    counts = Counter()
    for size in range(1, limit + 1):
        perms = list(permutations(range(size)))
        blocks = {p: cycles(p) for p in perms}
        for r in perms:
            for f in perms:
                counts["inputs"] += 1
                fi = inverse(f)
                s = tuple(fi[r[f[i]]] for i in range(size))
                full = strict = False
                for pivot, hits in certificates(blocks[r], blocks[f]):
                    full = True
                    predecessor = {fi[p] for p in pivot}
                    marked = {i for block in hits for i in block}
                    assert decode(r, s, pivot, predecessor, marked) == fi
                    if len(marked) == len(pivot):
                        strict = True
                        assert decode(r, s, pivot, predecessor) == fi
                        counts["strict"] += 1
                    else:
                        counts["repeated"] += 1

                    # Seed one variable through one registered dart, then
                    # recover every other registration from unpaired marks.
                    seed, *remaining = pivot
                    assert decode(r, s, remaining, predecessor - {fi[seed]},
                                  marked - set(hits[0]), [(seed, fi[seed])]) == fi
                    counts["seeded"] += 1
                counts["inputs with certificate"] += full
                counts["inputs with strict certificate"] += strict

    # A two-visit pivot can stall the two-mask algorithm with no extra visits.
    swap, identity = (1, 0), (0, 1)
    assert decode(swap, swap, {0}, {1}) is None
    assert decode(swap, swap, {0}, {1}, {0, 1}) == swap
    # One mixed row on two singleton variables supplies no full certificate.
    assert not list(certificates(cycles(identity), cycles(swap)))
    return counts


if __name__ == "__main__":
    for item, number in run().items():
        print(f"{item}: {number}")
