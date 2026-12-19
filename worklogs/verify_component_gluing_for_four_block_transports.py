"""Check the two overlap systems and the rank-zero positive return presentation."""

from random import Random

from verify_binary_four_return_rank import cycle_labels, incidence, rank
from verify_full_commutator_packet_endpoints import from_order, genus, homology_dim, path
from verify_complementary_matching_forests import number
from verify_positive_tree_branch_extension import cycles, inverse


def components(*perms):
    n = len(perms[0])
    free = set(range(n))
    groups = []
    while free:
        seen = {free.pop()}
        todo = list(seen)
        while todo:
            i = todo.pop()
            for p in perms:
                j = p[i]
                if j in free:
                    free.remove(j)
                    seen.add(j)
                    todo.append(j)
        groups.append(seen)
    return groups


def positive_nullity(s, r, prime):
    generators = cycle_labels(r)
    rows = []
    for orbit in cycles(s):
        row = [0] * len(cycles(r))
        for i in orbit:
            row[generators[i]] += 1
        rows.append(row)
    pivots = []
    for row in rows:
        for j, pivot in pivots:
            a = row[j] % prime
            row = [(x - a * y) % prime for x, y in zip(row, pivot)]
        if any(x % prime for x in row):
            j = next(j for j, x in enumerate(row) if x % prime)
            scale = pow(row[j] % prime, -1, prime)
            pivots.append((j, [x * scale % prime for x in row]))
    return len(cycles(r)) - len(pivots)


def check(p, r, w):
    n = len(p)
    m = n // 2
    s = path(p, w)
    rr = path(inverse(p), r, p)
    q = path(rr, inverse(r))
    if len(cycles(q)) != 1 or genus(q, w) or genus(r, w):
        return None
    assert not genus(p, w)
    t = path(inverse(s), r, s)
    g0 = m + 1 - len(cycles(r))
    ell = n - len(cycles(path(r, r)))
    odd = sum(len(c) % 2 for c in cycles(r))
    assert ell == 2 * g0 + odd - 1
    b = homology_dim(p, r, w, 2)
    rho = rank(incidence(s, r))
    assert len(cycles(r)) - rho <= b
    islands = components(r, s)
    B = number(r, t) - len(islands)
    assert 0 <= B <= b
    reversed_genus = genus(inverse(r), t)
    assert reversed_genus <= g0 and 2 * genus(r, t) <= 2 * g0 + ell

    r2 = tuple(n + j for j in r) + tuple(r)
    s2 = tuple(s) + tuple(n + j for j in inverse(s))
    u = sum(all(len(c) % 2 == 0 for c in cycles(r) if c[0] in part) for part in islands)
    assert u <= g0 + b
    assert genus(s2, r2) + B <= ell + g0 + b
    if g0 == 0:
        for prime in (2, 3, 5):
            assert positive_nullity(s, r, prime) == homology_dim(p, r, w, prime)
    return b, g0, ell


def nc_pairs(seq, rng):
    if not seq:
        return []
    j = 2 * rng.randrange(len(seq) // 2) + 1
    return [(seq[0], seq[j])] + nc_pairs(seq[1:j], rng) + nc_pairs(seq[j + 1:], rng)


def main():
    rng = Random(49187)
    tested = passes = zero = defect = 0
    for n in range(3, 14, 2):
        p = from_order(tuple(range(n)))
        for _ in range(3000):
            r = tuple(rng.sample(range(n), n))
            w = list(range(n))
            root = rng.randrange(n)
            seq = [(root + i) % n for i in range(1, n)]
            for i, j in nc_pairs(seq, rng):
                w[i], w[j] = j, i
            result = check(p, r, w)
            if result is not None:
                b, g0, ell = result
                tested += 1
                passes += b == 0
                zero += g0 == 0
                defect += ell > 0
    print(f"{tested} full-order planar comparisons, {passes} binary passes, "
          f"{zero} zero-genus positive systems, {defect} noninvolutions")


if __name__ == "__main__":
    main()
