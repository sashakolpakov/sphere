"""Check the run comparison, geodesic test and excess bound against native spheres."""

from collections import Counter
from itertools import permutations
from math import comb

from verify_growing_common_power_roots import (
    compose, cycles, orbit_names, polygon_table, reduced_base_group, relative,
)


def first_returns(row, exits):
    index = {i: k for k, i in enumerate(exits)}
    out = []
    for i in exits:
        site = row[i]
        while site not in index:
            site = row[site]
        out.append(index[site])
    return tuple(out)


def inspect(rows, t, physical):
    ident, a, c, b, e = rows
    group = reduced_base_group(rows, t)
    if group is None:
        return None
    parts = cycles(b)
    block = {i: k for k, part in enumerate(parts) for i in part}
    exits = tuple(i for i in ident if block[i] != block[t[i]]) or (0,)
    entries = [t[i] for i in exits]
    u = list(t)
    for start in entries:
        i = start
        while i not in exits:
            i = t[i]
        u[i] = start
    sigma = first_returns(t, exits)
    ra, rc = [first_returns(relative(u, relative(e, row)), exits) for row in (a, c)]
    f, h = relative(sigma, ra), relative(sigma, rc)
    partner = compose(e, t)
    assert (f, h) == tuple(first_returns(relative(partner, row), exits) for row in (a, c))
    s, k = len(exits), len(parts)
    beta = s - len(cycles(f)) - len(cycles(h)) + len(set(orbit_names(f, h).values()))
    success = group.countGenerators() == 0
    if physical:
        assert polygon_table(partner, rows).isSphere() == success
    if success:
        assert beta <= s - k
    if s == k:
        rho = relative(ra, rc)
        eta = relative(ra, sigma)
        geodesic = len(cycles(eta)) + len(cycles(relative(eta, rho))) == s + len(cycles(rho))
        assert success == geodesic == (beta == 0)
    return (s - k, beta, success)


def run(j):
    c = tuple((i + 1) % j for i in range(j))
    ident = tuple(range(j))
    all_orders = [t for t in permutations(ident) if len(cycles(t)) == 1]
    def noncrossing(row, end):
        return len(cycles(row)) + len(cycles(relative(row, end))) == j + len(cycles(end))
    pages = [p for p in permutations(ident) if noncrossing(p, c)]
    step = max(1, len(pages) // 9)
    tally = Counter()
    for a in pages[::step]:
        for b in pages[::step]:
            es = [p for p in pages if noncrossing(p, b)]
            for e in es[::max(1, len(es) - 1)]:
                rows = (ident, a, c, b, e)
                for t in all_orders:
                    case = inspect(rows, t, j <= 5)
                    if case is not None:
                        tally[case] += 1
    if j % 2 == 0:
        e = tuple(i ^ 1 for i in ident)
        witness = (ident, e, c, c, e)
        successes = sum(inspect(witness, t, j <= 6) is not None for t in all_orders)
        n = j // 2
        assert successes == (1 << (n - 1)) * comb(j, n) // (n + 1)
    print(f"j={j}: corner passes {sum(tally.values())}, spheres "
          f"{sum(v for (_, _, hit), v in tally.items() if hit)}, "
          f"spheres with repeated blocks {sum(v for (g, _, hit), v in tally.items() if hit and g)}",
          flush=True)


if __name__ == "__main__":
    for j in range(2, 7):
        run(j)
