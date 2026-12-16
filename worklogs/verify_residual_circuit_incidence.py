"""Check the multiple-circuit reduction against the original graph relators."""

from itertools import permutations, product
from random import Random

from verify_full_cycle_coset_matchings import binary_basis
from verify_incidence_path_splices import cycles


def components(n, edges):
    groups = list(range(n))
    for a, b in edges:
        i, j = groups[a], groups[b]
        if i != j:
            groups = [i if h == j else h for h in groups]
    return groups


def xor_row(indices):
    row = 0
    for i in indices:
        row ^= 1 << i
    return row


def check(perm, masks):
    m = len(perm)
    k = m // 2
    base = cycles(perm)
    loc = {d: i for i, row in enumerate(base) for d in row}
    edges = [(loc[2 * j], loc[2 * j + 1]) for j in range(k)]
    if len(set(components(len(base), edges))) != 1:
        return False
    state_rows = []
    switched_rows = []
    for mask in (0, *masks):
        transition = [j ^ ((mask >> (j // 2)) & 1) for j in perm]
        rows = cycles(transition)
        state_rows.append(rows)
        switched_rows.append([
            xor_row(perm[i] // 2 for i in row if mask & (1 << (perm[i] // 2)))
            for row in rows
        ])
    direct = binary_basis([xor_row(row) for rows in state_rows for row in rows])
    chord_basis = binary_basis([row for rows in switched_rows for row in rows])
    assert len(direct) == len(base) + len(chord_basis)
    if len(direct) != k + 1:
        return False
    one, two, three = masks
    assert one & two & ~three == 0
    combined = []
    for i, mask in enumerate((one, two, one & two)):
        subgraph = [edge for j, edge in enumerate(edges) if mask & (1 << j)]
        parts = components(len(base), subgraph)
        combined.append(parts)
        if i < 2:
            rank = len(subgraph) - len(base) + len(set(parts))
            assert len(binary_basis(switched_rows[i + 1])) == rank

    # Route the remaining walks on the three sorts of component vertices of J.
    p1, p2, p12 = combined
    incidence = {}
    for v, component in enumerate(p12):
        for kind, parent in enumerate((p1[v], p2[v])):
            key = (component, kind, parent)
            if key not in incidence:
                incidence[key] = len(incidence)
    outer = {j: len(incidence) + i for i, j in enumerate(
        j for j in range(k) if not (one | two) & (1 << j)
    )}
    routes = []
    for j, (v, w) in enumerate(edges):
        bit = 1 << j
        if j in outer:
            routes.append(1 << outer[j])
        elif one & two & bit:
            routes.append(0)
        else:
            kind = 0 if one & bit else 1
            parent = combined[kind][v]
            routes.append((1 << incidence[p12[v], kind, parent])
                          ^ (1 << incidence[p12[w], kind, parent]))
    remaining = []
    for row in state_rows[-1]:
        word = 0
        for i in row:
            j = perm[i] // 2
            if three & (1 << j):
                word ^= routes[j]
        remaining.append(word)
    residual_rank = len(outer) + len(set(p12)) - len(set(p1)) - len(set(p2)) + 1
    assert len(binary_basis(remaining)) == residual_rank
    j_edges = [((2, c), (kind, h)) for c, kind, h in incidence]
    j_edges.extend(((2, p12[edges[j][0]]), (2, p12[edges[j][1]])) for j in outer)
    uses = [sum(bool(three & (1 << j) and routes[j] & (1 << e)) for j in range(k))
            for e in range(len(j_edges))]
    roots = {v: v for edge in j_edges for v in edge}

    def root(x):
        while x != roots[x]:
            x = roots[x]
        return x

    cotree = []
    for e in sorted(range(len(j_edges)), key=uses.__getitem__, reverse=True):
        a, b = map(root, j_edges[e])
        if a == b:
            if uses[e] >= 2:
                return 1
            cotree.append(e)
        else:
            roots[a] = b
    active = set(cotree)
    while active:
        leaves = [{e for e in active if word & (1 << e)} for word in remaining]
        singles = {next(iter(s)) for s in leaves if len(s) == 1}
        assert singles
        active -= singles
    return 2


def main():
    rng = Random(20261216)
    total = full = many = forests = 0
    for m in (3, 5, 7, 9, 13):
        k = m // 2
        perms = permutations(range(m)) if m <= 5 else (
            rng.sample(range(m), m) for _ in range(3000)
        )
        for perm in perms:
            choices = (product(range(1 << k), repeat=3) if m <= 5 else
                       [tuple(rng.randrange(1 << k) for _ in range(3))])
            for one, two, three in choices:
                if one & two & ~three:
                    continue
                total += 1
                result = check(perm, (one, two, three))
                if result:
                    full += 1
                    many += len(cycles(perm)) > 1
                    forests += result == 2
    print(f"{total} cases, {full} connected full-rank cases, {many} with multiple base circuits,"
          f" {forests} two-forest certificates")


if __name__ == "__main__":
    main()
