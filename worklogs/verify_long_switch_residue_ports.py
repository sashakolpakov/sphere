"""Verify coarse residue changes and recover every strand from the run packets."""

from itertools import combinations
from random import Random

from verify_homogeneous_dyadic_switches import equatorial, schedule


def exchange_coarse(site, start, half, n):
    offset = (site - start) % n
    if offset < half:
        return (site + half) % n
    if offset < 2 * half:
        return (site - half) % n
    return site


def check(j, depth, a, gates, chosen):
    q = 1 << a
    n = j // q
    switches = [(start, size) for key, start, size in gates if key in chosen]
    assert all(size % q == 0 for _, size in switches)
    root_matching = equatorial(j, depth, chosen)
    rows = []
    for residue in range(q):
        row = list(range(n))
        for start, size in switches:
            column, cut = divmod(start, q)
            first = column + (residue < cut)
            row = [exchange_coarse(x, first, size // q, n) for x in row]
        rows.append(row)
        for x, y in enumerate(row):
            # The equatorial matching applies its one-step shift first.
            assert root_matching[(q*x + residue + 1) % j] == q*y + residue

    runs = []
    for x in range(n):
        first = 0
        for r in range(1, q + 1):
            if r == q or rows[r][x] != rows[first][x]:
                runs.append((x, rows[first][x], first, r))
                first = r
    assert len(runs) <= n + 3*len(chosen)
    defects = 0
    for v in range(1, q):
        coarse = list(range(n))
        for start, size in switches:
            u, residue = divmod(start, q)
            if residue == v:
                coarse = [exchange_coarse(x, u, size // q, n) for x in coarse]
        defects += sum(coarse[(x+1) % n] != (y+1) % n for x, y in enumerate(coarse))
    assert len(runs) == n + defects

    source_sort = sorted(runs, key=lambda run: run[1])
    target = sorted(runs, key=lambda run: (run[1], run[2]))
    target_sort = sorted(target, key=lambda run: (run[1], run[0]))
    assert source_sort == target_sort
    reconstructed = [None]*j
    for x, y, first, stop in source_sort:
        for r in range(first, stop):
            reconstructed[(q*x+r+1) % j] = q*y+r
    assert reconstructed == root_matching

    correction = list(range(j))
    for source in range(0, j, q):
        landing = source
        for _ in range(q):
            landing = root_matching[landing]
        assert landing % q == 0
        correction[landing] = (source + q) % j
    corrected = [correction[y] for y in root_matching]
    visited = set()
    x = 0
    for step in range(j):
        if step % q == 0:
            assert x == step
        assert x not in visited
        visited.add(x)
        x = corrected[x]
    assert x == 0 and len(visited) == j


def main():
    rng = Random(521)
    tested = 0
    for h in range(2, 8):
        j = 1 << h
        for depth in range(1, h+1):
            gates, pinned = schedule(j, depth)
            for a in range(depth):
                eligible = [key for key, _, size in gates
                            if key not in pinned and size >= 1 << a]
                if len(eligible) <= 8:
                    samples = (set(p) for k in range(len(eligible)+1)
                               for p in combinations(eligible, k))
                else:
                    samples = (set(rng.sample(eligible, rng.randrange(len(eligible)+1)))
                               for _ in range(9))
                for chosen in samples:
                    check(j, depth, a, gates, chosen)
                    tested += 1
    print(f"Recovered every actual strand in {tested:,} long-switch schedules.")


if __name__ == "__main__":
    main()
