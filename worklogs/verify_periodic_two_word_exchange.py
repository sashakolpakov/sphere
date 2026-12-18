"""Read two free-group sheet words from the actual interval-exchange wheel."""

from random import Random

from verify_permutation_cycle_splits import native_table
from verify_interval_exchange_marked_orbits import (
    marked_data, matching_rows, native, prefix, presentation,
)
from verify_short_marked_interval_returns import input_data, interval_at, width
from verify_wheel_registration_counts import compose, cycles, inverse


def registers(d, a, step, lam, sigma):
    n = len(lam)
    phases = [j*step % d for j in range(d)]
    split = phases.index(a)
    into = phases[1:] + [0]
    segments = into[:split], into[split:]
    end_maps, lifted = [], []
    for segment in segments:
        destinations = []
        for i in range(n):
            sheet = i
            word = []
            for z in segment:
                word.append(sheet if z < a else n+sheet)
                sheet = lam[sheet] if z < a else sigma[sheet]
            lifted.append(word)
            destinations.append(sheet)
        end_maps.append(tuple(destinations))
    return end_maps, lifted


def slot_clock(d, a, step, lam, sigma):
    n = len(lam)
    slot = (0, 0)
    relabel = {}
    for x in range(d*n):
        assert slot not in relabel
        relabel[slot] = x
        sheet, phase = slot
        z = (phase+step) % d
        slot = (lam[sheet] if z < a else sigma[sheet], z)
    assert slot == (0, 0)
    k = [None]*(d*n)
    for (i, z), x in relabel.items():
        k[x] = relabel[i, (z+1) % d]
    starts = sorted(x for (i, z), x in relabel.items() if z in (0, a))
    return relabel, tuple(k), starts


def verify_one(d, a, step, lam, sigma):
    n = len(lam)
    (p, q), words = registers(d, a, step, lam, sigma)
    assert len(cycles(compose(q, p))) == 1
    relabel, k, targets = slot_clock(d, a, step, lam, sigma)
    starts, order, mu, arcs = input_data(k, targets)
    m = n*d
    for x in range(m):
        i = interval_at(starts, x)
        assert k[x] == (targets[order[i]] + x-starts[i]) % m
    admissible = len(cycles(q)) + len(cycles(p)) == n+1
    assert prefix(mu, tuple((j-1) % (2*n) for j in range(2*n))) == admissible
    if not admissible:
        return None

    g = presentation(2*n, words)
    arc_group = presentation(2*n, arcs)
    sizes = [width(targets, j, m) for j in range(2*n)]
    wheel = native(targets, sizes, k, mu)
    assert g.abelianisation() == arc_group.abelianisation() == wheel.abelianisation()
    assert (g.countGenerators() == 0) == (arc_group.countGenerators() == 0)
    assert (g.countGenerators() == 0) == (wheel.countGenerators() == 0)

    # Use the wheel rows, without the starting numerical coordinates of the sheets.
    a_row, b_row, c_row = matching_rows(targets, sizes, k, mu)
    reciprocal = inverse(c_row)
    table = native_table(reciprocal, compose(a_row, reciprocal), compose(c_row, b_row))
    assert table.size() == 4*m and table.isSphere() == (g.countGenerators() == 0)
    random = Random(341913)
    left, right = [tuple(random.sample(range(2*m), 2*m)) for _ in range(2)]
    matchings = (tuple(range(2*m)), inverse(a_row), inverse(c_row), b_row)
    named = [compose(right, compose(row, inverse(left))) for row in matchings]
    identity, reciprocal_a, reciprocal_c, b_row = [compose(inverse(named[0]), row) for row in named]
    assert identity == tuple(range(2*m))
    a_row, c_row = inverse(reciprocal_a), inverse(reciprocal_c)
    f = compose(c_row, inverse(a_row))
    bank_matching = compose(a_row, b_row)
    root = next(orbit for orbit in cycles(f) if len(orbit) == m)
    read_k = compose(a_row, bank_matching)
    chart = {x: i for i, orbit in enumerate(cycles(f)) for x in orbit}
    back_a = inverse(a_row)
    read_starts = {x for j, x in enumerate(root)
                   if chart[back_a[x]] != chart[back_a[root[j-1]]]}
    _, runs, _ = marked_data(sorted(read_starts), read_k, list(range(2*m)))
    if a != d-a:
        registration = {}
        for x, run in zip(sorted(read_starts), runs):
            if len(run) != a:
                continue
            y = x
            for z in range(d):
                registration[y] = x, z
                y = read_k[y]
        assert len(registration) == m
        zero = [left[relabel[i, 0]] for i in range(n)]
        sheet = {x: i for i, x in enumerate(zero)}
        for x in root:
            token, z = registration[x]
            destination, phase = registration[f[x]]
            assert phase == (z+step) % d
            assert sheet[destination] == (lam if phase < a else sigma)[sheet[token]]
    if (d, a, step) == (9, 4, 2):
        x = compose(inverse(sigma), compose(p, sigma))
        y = compose(x, compose(p, x))
        assert compose(y, sigma) == q
        assert compose(q, compose(x, inverse(q))) == compose(y, compose(p, inverse(y)))
    return g.countGenerators() == 0


def verify():
    # The two four-sheet rows have branching at both words and noninvolutive σ.
    cases = [
        (9, 4, 2, (0,), (0,)),
        (9, 4, 2, (0, 1), (1, 0)),
        (9, 4, 2, (1, 0), (1, 0)),
        (9, 4, 2, (0, 1, 3, 2), (1, 2, 3, 0)),
        (9, 4, 2, (0, 1, 3, 2), (2, 3, 1, 0)),
        (9, 4, 2, (0, 1, 3, 4, 2), (1, 2, 4, 0, 3)),
        (5, 2, 1, (0,), (0,)),
        (5, 2, 4, (0,), (0,)),
        (4, 2, 1, (0,), (0,)),
    ]
    values = [verify_one(*case) for case in cases]
    assert values[3:5] == [True, False]
    print(f'{len(cases)} periodic transfer checks, {values.count(True)} trivial native groups.')


if __name__ == '__main__':
    verify()
