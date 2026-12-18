"""Check the neutral cycle-rank formula by erasing marked fixed sites."""

from itertools import combinations, permutations

from verify_positive_tree_branch_extension import cycles, inverse, product


def orbit_count(s, r):
    n = len(s)
    parent = list(range(n))

    def root(i):
        while parent[i] != i:
            parent[i] = parent[parent[i]]
            i = parent[i]
        return i

    for p in (s, r):
        for i, j in enumerate(p):
            parent[root(i)] = root(j)
    return len({root(i) for i in range(n)})


def rank(rows):
    basis = {}
    for row in rows:
        while row:
            j = row.bit_length()
            if j not in basis:
                basis[j] = row
                break
            row ^= basis[j]
    return len(basis)


def delete(q, exposed):
    keep = [i for i in range(len(q)) if i not in exposed]
    names = {i: j for j, i in enumerate(keep)}
    out = []
    for i in keep:
        v = q[i]
        while v in exposed:
            v = q[v]
        out.append(names[v])
    return tuple(out)


def check_chart(p, s, r):
    n = len(p)
    f = product(s, p)
    perms = p, product(r, p), f, product(r, f)
    rows = [sum(1<<i for i in row) for q in perms for row in cycles(q)]
    if rank(rows) != n:
        return []
    pinv, finv = inverse(p), inverse(f)
    eligible = [e for e in range(n) if r[e] == e and len({e, pinv[e], finv[e]}) == 3]
    types = []
    for k in range(1, min(3, len(eligible)) + 1):
        for exposed in combinations(eligible, k):
            if len(set(exposed) | {pinv[e] for e in exposed} | {finv[e] for e in exposed}) != 3*k:
                continue
            oldp, oldf, oldr = (delete(q, exposed) for q in (p, f, r))
            olds = product(oldf, inverse(oldp))
            components = orbit_count(olds, oldr)
            beta = n-k + components - len(cycles(olds)) - len(cycles(oldr))
            assert k == components - 1 + beta
            types.append((k, components, beta))
    return types


if __name__ == "__main__":
    from collections import Counter

    cases = Counter()
    for n in range(3, 7):
        clock = tuple(range(1,n))+(0,)
        opts = list(permutations(range(n)))
        for s in opts:
            r = product(clock, inverse(s))
            if len(cycles(s))+len(cycles(r)) != n+1:
                continue
            for p in opts:
                cases.update(check_chart(p,s,r))
    print("Verified fixed-site deletion types (k, components, cycle rank):", dict(sorted(cases.items())))
