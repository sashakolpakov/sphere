"""Erase passive one-lap cells and check open clockwise endpoints in native arrays."""

from collections import Counter
from functools import partial
from itertools import permutations

from verify_clock_cycle_substitution import cycles
from verify_pinned_register_cores import erase, verify
from verify_renewed_register_cells import check


def erase_copy(data, pin, h, sites, side):
    """Erase one cyclic copy of a literal relator on the indicated side."""
    template = data.rows[pin]
    row = data.rows[h]
    cut = row.index(sites[0])
    assert (row[cut:] + row[:cut])[:len(sites)] == sites
    for origin, copy in zip(template, sites, strict=True):
        name = data.names[origin]
        assert data.names[copy] == name
        ring = data.orders[name]
        assert ring[(ring.index(origin) + side) % len(ring)] == copy
    for site in sites:
        data.orders[data.names[site]].remove(site)
        row.remove(site)


def shorten(data, states, ais, guard, visits, reps, definitions, representative_pins, back):
    g = len(guard)
    first_return = ais[-1] + 2
    rows_by_visit = []
    cursor = first_return
    for step in reversed(back):
        rows_by_visit.append(list(range(cursor, cursor + len(step))))
        cursor += len(step)
    rows_by_visit.reverse()
    ordinary_returns = sorted(h for group in rows_by_visit for h in (group[0], group[-1]))
    initial = set(states[0][:g])
    n_removed = 0
    for core, name in reps.items():
        assert core in initial or len(core) == 1
        direction = -1 if core in initial else 1
        for h in (reversed(ordinary_returns) if direction < 0 else ordinary_returns):
            row = data.rows[h]
            starts = [j for j, site in enumerate(row) if data.names[site] == core[0]]
            if not starts:
                continue
            j, = starts
            sites = (row[j:] + row[:j])[:len(core)]
            if tuple(data.names[s] for s in sites) == core:
                erase_copy(data, definitions[name], h, sites, direction)
                n_removed += len(sites)
        if len(core) == 1:
            erase(data, representative_pins[name], ais[-1])
    data.permutations()

    origin = g
    for i, group in zip(visits, rows_by_visit, strict=True):
        L = group[-1]
        target_pin = len(group) == 3
        if target_pin:
            pin = group[1]
            e, u = [data.names[s] for s in data.rows[pin]]
            assert e == guard[i]
            row = data.rows[L]
            cut, = [k for k, s in enumerate(row) if data.names[s] == e]
            sites = (row[cut:] + row[:cut])[:2]
            assert [data.names[s] for s in sites] == [e, u]
            erase_copy(data, pin, L, sites, 1)
        expected = []
        j = (origin + 1) % (g + 1)
        while j != i:
            if j < g:
                expected.append(guard[j])
            j = (j + 1) % (g + 1)
        if i < g and not target_pin:
            expected.append(guard[i])
        observed = [data.names[s] for s in data.rows[L] if data.names[s] in guard]
        assert observed == expected
        origin = i
    r, f, physical = data.permutations()
    if any(len(group) == 3 for group in rows_by_visit):
        variable = {site: name for name, ring in enumerate(cycles(r)) for site in ring}
        face = {site: row for row in cycles(f) for site in row}
        ledger = data.rows[ais[-1]]
        spatial = {physical[s] for s in ledger if data.names[s] in guard}
        first, = [physical[s] for s in ledger if data.names[s] == guard[0]]
        row = face[first]
        j = row.index(first)
        numerical = [variable[s] for s in row[j:] + row[:j] if s in spatial]
        number = {key: j for j, key in enumerate(numerical)}
        firing = {variable[physical[data.rows[a + 1][0]]]: variable[physical[data.rows[a + 1][-1]]]
                  for a in ais[:-1]}
        initial_by_suffix = {}
        for core in states[0][:g]:
            real_pin = data.rows[definitions[reps[core]]]
            first_site, _, last_site = real_pin
            initial_by_suffix[variable[physical[last_site]]] = variable[physical[first_site]]
        guard_by_prefix = {}
        for group in rows_by_visit[:-1]:
            e, u = data.rows[group[1]]
            guard_by_prefix[variable[physical[u]]] = variable[physical[e]]
        anchor = physical[data.rows[g][0]]
        clock = face[anchor]
        j = clock.index(anchor)
        times = [variable[s] for s in (clock[j:] + clock[:j])[::-1] if variable[s] in firing]
        decoded = [number[guard_by_prefix[initial_by_suffix[firing[t]]]] for t in times]
        assert decoded == visits[:-1]
    all_sites = [s for row in data.rows for s in row]
    nonguard_cost = sum(data.names[s] not in guard for s in all_sites)
    assert nonguard_cost <= 60 * (g + 1)
    return n_removed, nonguard_cost


if __name__ == '__main__':
    for target in (False, True):
        tally = Counter()
        for g in range(1, 6):
            for order in permutations(range(g)):
                removed, retained = check(order, False, True,
                                          compiler=partial(verify, open_targets=target, inspect=shorten))
                tally['cases'] += 1
                tally['native site deletions'] += removed
                tally['max non-guard sites'] = max(tally['max non-guard sites'], retained)
        print('open targets' if target else 'original targets', dict(tally), flush=True)
