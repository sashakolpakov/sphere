"""Recover split choices after arbitrarily renaming the final permutation triple."""
from math import comb
from random import Random

from verify_positive_tree_branch_extension import cycles, dual, extend, inverse, product, systems

SEED = ((1, 2, 0), (1, 0, 2), (2, 1, 0))


def orbit(p, t):
    row = [t]
    while p[row[-1]] != t:
        row.append(p[row[-1]])
    return row


def relabel(chart, names):
    return tuple(product(product(names, p), inverse(names)) for p in chart)


def delete_sites(p, removed):
    sites = [i for i in range(len(p)) if i not in removed]
    index = {i: j for j, i in enumerate(sites)}
    small = []
    for i in sites:
        j = p[i]
        while j in removed:
            j = p[j]
        small.append(index[j])
    return tuple(small)


def decode(chart, steps):
    back = []
    for _ in range(steps):
        p, s, r = dual(*chart)
        first, second, split, last = systems(p, s, r)
        assert all(i != j for i, j in enumerate(second))
        f, = [i for i, j in enumerate(last) if i == j]
        assert all(sum(i == j for i, j in enumerate(q)) <= 1 for q in (first, split))
        e = r[f]
        assert e == p[f] and e != f and s[f] == f
        back.append(len(orbit(split, f)))
        chart = tuple(delete_sites(q, {e, f}) for q in (p, s, r))
    return tuple(reversed(back))


def forest_count(steps, roots):
    return roots * comb(3*steps + roots, steps) // (3*steps + roots)


def choices(chart, t):
    p, s, r = chart
    row = orbit(product(s, p), t)
    for u in row[1:]:
        ext = extend(p, s, r, t, u)
        f = len(p) + 1
        yield dual(*ext), f, len(orbit(product(ext[1], ext[0]), f))


def run():
    rng = Random(75919)
    active = [(SEED, 2, ())]
    checked = 0
    for step in range(1, 7):
        active = [(chart, t, trace + (a,)) for prev, site, trace in active
                  for chart, t, a in choices(prev, site)]
        traces = set()
        for chart, _, trace in active:
            names = list(range(len(chart[0])))
            rng.shuffle(names)
            assert decode(relabel(chart, names), step) == trace
            traces.add(trace)
        expected = forest_count((step+1)//2, 1) * forest_count(step//2, 4)
        assert len(active) == len(traces) == expected
        checked += expected
    for _ in range(16):
        chart, t, trace = SEED, 2, []
        for step in range(40):
            chart, t, a = rng.choice(list(choices(chart, t)))
            trace.append(a)
        names = list(range(len(chart[0])))
        rng.shuffle(names)
        assert decode(relabel(chart, names), 40) == tuple(trace)
        c = [len(cycles(q)) for q in systems(*chart)]
        h = len(names)
        assert h == 83 and (h+1-c[0]-c[1], h+1-c[2]-c[3]) == (42, 40)
    print(f"Recovered all {checked} histories through six insertions and 16 of length 40.")


if __name__ == "__main__":
    run()
