"""Check intrinsic double markers and the full-label structural capacities."""

from itertools import combinations

from verify_edge_orbit_sphere_registration import triangulation
from verify_invariant_sphere_atom_relays import station_form
from verify_repeated_station_splices import colour_splice
from verify_six_doubled_colour_signatures import (
    COLOURS,
    allowed,
    as_bipartite,
    cube,
    cut_shores,
    double_pairs,
    force,
    reachable,
    union,
)
from verify_zero_cost_odd_return_welds import cuts


def matchings(rows):
    result = [[0] * (2 * len(rows[0])) for _ in rows]
    for c, row in enumerate(rows):
        for i, j in enumerate(row):
            a, b = 2 * i, 2 * j + 1
            result[c][a], result[c][b] = b, a
    return tuple(map(tuple, result))


def connected_sum(A, B, x, y):
    whole = union(A, B)
    y += len(A[0])
    live = sorted(set(range(len(whole[0]))) - {x, y})
    labels = {v: i for i, v in enumerate(live)}
    result = []
    for row in whole:
        p = list(row)
        a, b = row[x], row[y]
        p[a], p[b] = b, a
        result.append(tuple(labels[p[v]] for v in live))
    return tuple(result)


def shore_signs(rows):
    signs = {0: 0}
    queue = [0]
    for v in queue:
        for p in rows:
            w = p[v]
            if w not in signs:
                signs[w] = 1 - signs[v]
                queue.append(w)
            assert signs[w] != signs[v]
    assert len(queue) == len(rows[0])
    return signs


def separator_pairs(rows):
    live = set(range(len(rows[0])))
    return {
        (x, y)
        for x, y in combinations(sorted(live), 2)
        if len(reachable(rows, min(live - {x, y}), (x, y))) < len(live) - 2
    }


def visible(rows):
    result = {}
    for (a, b), sig in double_pairs(rows).items():
        assert len(sig) == 2
        comp = set(range(4)) - set(sig)
        left = {rows[c][a] for c in comp}
        right = {rows[c][b] for c in comp}
        sides = cut_shores(rows, {a, b}, min(left))
        if any(left <= side and not right & side for side in sides):
            result[a, b] = sig
    return result


def receive(rows, y, seps):
    blocked = set()
    for S in COLOURS:
        R = set(range(4)) - set(S)
        for H in (S, R):
            if len({rows[c][y] for c in H}) < 2:
                blocked.add(S)
        for pair in seps:
            if y in pair:
                t = next(i for i in pair if i != y)
                side = reachable(rows, rows[0][y], (t, y))
                if {c for c in range(4) if rows[c][y] in side} in (set(S), R):
                    blocked.add(S)
    assert len(blocked) in (0, 2)
    return set(COLOURS) - blocked


def inspect(rows):
    d = len(rows[0])
    signs = shore_signs(rows)
    seps = separator_pairs(rows)
    assert all(signs[x] != signs[y] for x, y in seps)
    assert not visible(rows)
    table = as_bipartite(rows)
    assert triangulation(table).isSphere() and not cuts(station_form(table))
    eligible = [set(allowed(rows, x)) for x in range(d)]
    robust = [x for x, choices in enumerate(eligible) if len(choices) == 6]
    print(
        d,
        "chambers,",
        len(double_pairs(rows)),
        "old doubles,",
        len(seps),
        "opposite separators,",
        len(robust),
        "robust punctures",
    )
    return seps, eligible, robust


def simple_opposite():
    body = as_bipartite(connected_sum(cube(), cube(), 0, 0))
    first = colour_splice(((0,),) * 4, body, [(0, 0, 0), (1, 0, 1)])
    return matchings(colour_splice(first, body, [(2, 0, 2), (3, 0, 4)]))


def check_capacity(rows, send, robust):
    d = len(rows[0])
    assert len(robust) >= d // 2 + 8
    arrivals = [set(COLOURS)] + [
        {p for p in COLOURS if p not in (s, tuple(c for c in range(4) if c not in s))}
        for s in COLOURS
        if 0 in s
    ]
    for root in range(d):
        siblings = sorted(set(robust) - {root})[:2]
        carriers = set(range(d)) - {root, *siblings}
        for colours in arrivals:
            assert sum(len(send[i] & colours) for i in carriers) >= 3 * (d + 1)
            assert sum(len(send[i] & colours) for i in siblings) >= 3 + len(colours)


def seam_check(A, B, x, y, S, aseps, bseps):
    d = len(A[0])
    rows = force(union(A, B), x, d + y, S)
    sig = tuple(S)
    assert triangulation(as_bipartite(rows)).isSphere()
    assert visible(rows) == {(x, d + y): sig}
    expected = {p for p in aseps if x not in p} | {
        (d + u, d + v) for u, v in bseps if y not in (u, v)
    }
    assert separator_pairs(rows) == expected
    source = set(range(d)) - {x}
    root = min(source)
    shores = cut_shores(rows, {x, d + y}, root)
    assert set.intersection(set(range(len(rows[0]))) - {x, d + y}, *shores) == source
    return rows


PARTITIONS = [p for p in COLOURS if 0 in p]


def centres(rows):
    result = {}
    for v in range(len(rows[0])):
        if len({row[v] for row in rows}) == 2:
            p = tuple(c for c, row in enumerate(rows) if row[v] == rows[0][v])
            assert len(p) == 2
            result[v] = p
    return result


def expand(rows, choices):
    tetra = ((1, 0),) * 4
    new = rows
    true = {}
    for v, part in choices.items():
        middle = len(new[0])
        true[middle] = (v, part)
        new = force(union(new, tetra), v, middle, part)
    return new, true


def rooted_reading(rows):
    names = {0: 0}
    order = [0]
    reading = []
    for v in order:
        for row in rows:
            w = row[v]
            if w not in names:
                names[w] = len(names)
                order.append(w)
            reading.append(names[w])
    return tuple(reading)


def check_marked_inverse(rows, new, chosen, original_choices):
    # Use only middle vertices as marks. Assign one name to the entire triple.
    representative = {v: v for v in range(len(new[0]))}
    stubs = {}
    partition = centres(new)
    for middle in chosen:
        endpoints = {p[middle] for p in new}
        assert len(endpoints) == 2 and 0 not in endpoints
        for v in endpoints:
            representative[v] = middle
        stubs[middle] = [
            next(row[v] for v in endpoints if row[v] != middle) for row in new
        ]
    live = sorted(set(representative.values()))
    labels = {v: i for i, v in enumerate(live)}
    recovered = []
    for c, row in enumerate(new):
        recovered.append(
            tuple(
                labels[representative[stubs[v][c] if v in stubs else row[v]]]
                for v in live
            )
        )
    assert rooted_reading(recovered) == rooted_reading(rows)
    # Propagate the colour-named root correspondence, independently of numbering.
    names = {0: 0}
    queue = [0]
    for v in queue:
        for c, row in enumerate(recovered):
            w = row[v]
            old = rows[c][names[v]]
            if w not in names:
                queue.append(w)
                names[w] = old
            assert names[w] == old
    assert {names[labels[m]]: partition[m] for m in chosen} == original_choices


def centre_checks(examples):
    import random

    rng = random.Random(111111)
    trials = 0
    tight = set()
    for rows in examples:
        d = len(rows[0])
        original = centres(rows)
        for _ in range(24):
            slots = rng.sample(range(1, d), rng.randint(1, min(d - 1, 8)))
            eligible = {}
            for v in slots:
                available = []
                for p in PARTITIONS:
                    other = set(range(4)) - set(p)
                    if all(len({rows[c][v] for c in H}) == 2 for H in (p, other)):
                        available.append(p)
                assert len(available) >= 2
                eligible[v] = rng.choice(available[:2])
            whole, new = expand(rows, eligible)
            assert len(centres(whole)) <= len(original) + len(slots)
            check_marked_inverse(rows, whole, new.keys(), eligible)
            trials += 1
            for p in PARTITIONS:
                forced = dict.fromkeys(slots, p)
                whole, new = expand(rows, forced)
                before = sum(q == p for q in original.values())
                after = sum(q == p for q in centres(whole).values())
                assert after <= before + 2 * len(slots)
                if after == before + 2 * len(slots):
                    tight.add(p)
                check_marked_inverse(rows, whole, new.keys(), forced)
                trials += 1
    assert set(PARTITIONS) == tight
    print(
        trials,
        "simultaneous centre expansions recovered; all three typed bounds attained",
    )


def main():
    doubled = matchings(((0, 1, 2, 3), (0, 1, 2, 3), (1, 0, 3, 2), (2, 3, 0, 1)))
    middle = matchings(
        (
            (1, 0, 2, 3, 4, 6, 5, 8, 7),
            (2, 3, 1, 0, 4, 8, 7, 6, 5),
            (5, 2, 1, 4, 3, 0, 6, 7, 8),
            (6, 4, 3, 2, 1, 7, 5, 0, 8),
        )
    )
    enlarged = connected_sum(connected_sum(middle, cube(), 3, 0), cube(), 26, 0)
    datasets = [doubled, middle, enlarged, simple_opposite()]
    inventories = [inspect(t) for t in datasets]
    for t, (_, send, robust) in zip(datasets[2:], inventories[2:]):
        check_capacity(t, send, robust)
    assert double_pairs(enlarged) and (0, 1) in inventories[2][0]
    assert (0, 1) in inventories[3][0] and not double_pairs(datasets[3])

    aseps, send, _ = inventories[0]
    bseps, _, _ = inventories[1]
    trials = 0
    for x in (0, 1):
        for y in (0, 1, 2, 3, 8):
            for S in sorted(send[x] & receive(middle, y, bseps)):
                seam_check(doubled, middle, x, y, S, aseps, bseps)
                trials += 1
    print(trials, "native seams checked at doubled, separated and ordinary roots")

    # Reassemble in two orders, allowing neighbouring used hubs. Recognize all
    # planted doubles and undo each possible terminal cut via its root class.
    S = min(send[0] & receive(middle, 0, bseps))
    T = min(set(allowed(middle, 2)) & receive(doubled, 1, aseps))
    original = union(union(doubled, middle), doubled)
    e, f = (0, 8), (10, 27)
    whole = force(force(original, *e, S), *f, T)
    assert whole == force(force(original, *f, T), *e, S)
    assert visible(whole) == {e: S, f: T}
    assert triangulation(as_bipartite(whole)).isSphere()
    print("two planted seams recovered in the presence of old parallel pairs")

    # The three coloured doubled four-cycles also attain the +2 typed estimate.
    small = []
    for p in PARTITIONS:
        small.append(matchings(tuple((0, 1) if c in p else (1, 0) for c in range(4))))
    centre_checks([*small, doubled, middle, enlarged])


if __name__ == "__main__":
    main()
