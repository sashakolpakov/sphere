"""Balanced sink blocks and the face-gap calculation on flag actions.

PYTHONPATH=/tmp/tetra-regina-runtime python3 -B worklogs/verify_balanced_return_blocks.py
"""

from collections import Counter
from functools import reduce
from operator import xor
from random import Random

from verify_disagreement_cycles import rank
from verify_expanding_return_blocks import TAIL
from verify_flag_block_record import components
from verify_flag_origami_realization import flag_matchings
from verify_residual_flag_actions import forest, inverse, orbits, product, regina
from verify_return_rotation_defect import check, cycles, erase, from_arrows, restrict


def bits(row):
    return reduce(xor, (1 << i for i in row), 0)


def matching(rows, rng):
    """Use all actual occurrences, including letters with even multiplicity."""
    by_letter = {}
    candidates = {i: rng.sample(row, len(row)) for i, row in rows.items()}

    def augment(i, used):
        for x in candidates[i]:
            if x in used:
                continue
            used.add(x)
            if x not in by_letter or augment(by_letter[x], used):
                by_letter[x] = i
                return True
        return False

    for i in rng.sample(list(rows), len(rows)):
        assert augment(i, set())
    assert set(by_letter.values()) == set(rows)
    return by_letter


def sinks(rows, matched):
    reach = {x: set(rows[i]) for x, i in matched.items()}
    for x in sorted(reach):
        assert x in reach[x]
        for adj in reach.values():
            if x in adj:
                adj.update(reach[x])
    # A sink component consists of mutually reachable letters and nothing else.
    return [
        adj
        for x, adj in reach.items()
        if x == min(adj) and all(reach[y] == adj for y in adj)
    ]


def compose(a, b):
    return {x: a[y] for x, y in b.items()}


def transitive(a, b):
    reached = components(a, list(a.items()) + list(b.items()))
    return len(set(reached.values())) == 1


def check_gaps(state, restricted, gone, stats):
    """Examine attachments to the V rho faces of a connected restricted map."""
    rot, link, mate = state
    rho, v, t = restricted
    r = compose(t, rho)
    faces = cycles(compose(v, rho))
    exterior = set(rot) - rho.keys()
    gaps = {}
    for x in rho:
        y = rot[x]
        gap = []
        while y not in rho:
            gap.append(y)
            y = rot[y]
        assert y == rho[x]
        gaps[x] = gap
    assert {z for gap in gaps.values() for z in gap} == gone & exterior
    for x, gap in gaps.items():
        assert [mate[y] for y in gap] == gaps[r[x]][::-1]
        stats["nonempty gaps"] += bool(gap)
        stats["long gaps"] += len(gap) >= 2

    # Each exterior port belongs either to an untouched star or to a gap
    # collapsed to the face containing the dart just before that gap.
    owner = {}
    for i, face in enumerate(faces):
        for x in face:
            for y in gaps[x]:
                assert y not in owner
                owner[y] = i
    for i, star in enumerate(cycles(rot), len(faces)):
        if star[0] not in gone:
            owner.update(dict.fromkeys(star, i))
    assert set(owner) == exterior
    joins = [(owner[x], owner[link[x]]) for x in exterior]
    graph = components(set(owner.values()) | set(range(len(faces))), joins)
    assert len({graph[i] for i in range(len(faces))}) == len(faces)
    stats["exterior links"] += len(joins) // 2
    stats["sinks with multiple occupied faces"] += (
        len({o for o in owner.values() if o < len(faces)}) > 1
    )


def check_sink(state, block, matched, tails, rows, eid, stats):
    rot, link, mate = state
    k = len(block)
    chosen = {matched[x] for x in block}
    assert {x for i in chosen for x in rows[i]} == block
    assert rank([bits(rows[i]) for i in chosen]) == k
    ports = {z for i in chosen for x in tails[i] for z in (x, link[x])}
    assert {mate[x] for x in ports} == ports
    gone = {x for x in rot if eid[x[0]] in block}
    assert ports <= gone
    restricted = tuple(restrict(g, rot.keys() - ports) for g in state)
    rho, v, t = restricted
    assert check(restricted) == 0
    m = len(v) // 2
    assert len(cycles(rho)) == 2 * k
    assert transitive(rho, v)
    theta, r = compose(v, t), compose(t, rho)
    assert len(cycles(theta)) == 2 * k
    assert all(r[y] == x and x != y for x, y in r.items())
    assert compose(theta, r) == compose(v, rho)
    assert len(cycles(compose(v, rho))) == m - 2 * k + 2
    assert transitive(theta, r)
    check_gaps(state, restricted, gone, stats)
    result = erase(state, gone)
    assert check(result) == 0
    stats["sink tests"] += 1
    stats["proper sinks"] += k < len(matched)
    stats["multi-letter sinks"] += k > 1
    stats["trivalent sinks"] += m == 3 * k
    stats["shortened sinks"] += m < 3 * k
    return result


def check_schedule(state, chosen, eid, rng, stats):
    initial = {
        i: [eid[x] for x in row if (x, TAIL) in state[0]] for i, row in chosen.items()
    }
    matched = matching(initial, rng)
    stats["even matched entries"] += sum(
        initial[i].count(x) == 2 for x, i in matched.items()
    )
    original_row = {x: i for i, row in chosen.items() for x in row}
    while matched:
        rot, link, mate = state
        assert check(state) == 0
        assert {eid[z[0]] for z in rot} == matched.keys()
        # Recover the current row walks independently of the projected matrix.
        walks = cycles({x: mate[y] for x, y in link.items() if x[1] == TAIL})
        tails = {original_row[w[0][0]]: w for w in walks}
        assert len(tails) == len(walks) == len(matched)
        assert set(tails) == set(matched.values())
        rows = {}
        for i, walk in tails.items():
            assert all(original_row[x[0]] == i for x in walk)
            rows[i] = [eid[x[0]] for x in walk]
            assert sorted(rows[i]) == sorted(x for x in initial[i] if x in matched)
        assert rank([bits(row) for row in rows.values()]) == len(matched)
        options = sinks(rows, matched)
        assert options
        # Test all available sink erasures. Follow one random order to completion.
        selected = rng.choice(options)
        for block in options:
            erased = check_sink(state, block, matched, tails, rows, eid, stats)
            if block == selected:
                next_state = erased
        state = next_state
        for x in selected:
            del matched[x]
        stats["erasures"] += 1
    assert state == ({}, {}, {})


def verify(tri, rng):
    a, u, v = flag_matchings(tri)
    b, t = product(inverse(a), u), product(inverse(a), v)
    bi = inverse(b)
    _, circles = orbits(product(bi, t))
    eid, edges = orbits(u, v)
    vertex, vertices = orbits(b, t)
    packet, packets = orbits(a, b)
    _, rows = orbits(a, t)
    graph_p = [(vertex[e[0]], vertex[u[e[0]]]) for e in edges]
    graph_q = [(packet[f[0]], packet[v[f[0]]]) for f in rows]
    stats = Counter()
    for _ in range(24):
        tree_p = forest(
            len(vertices), graph_p, rng.sample(range(len(edges)), len(edges))
        )[0]
        tree_q = forest(len(packets), graph_q, rng.sample(range(len(rows)), len(rows)))[
            0
        ]
        chosen = {}
        for i, row in enumerate(rows):
            if i not in tree_q:
                x = rng.choice(row)
                chosen[i] = x, a[x], a[a[x]]
        arrows = {x: bi[x] for group in chosen.values() for x in group}
        base = from_arrows(circles, arrows, u)
        state = erase(base, {x for x in base[0] if eid[x[0]] in tree_p})
        assert check(state) == 0
        assert len(chosen) == len(packets) + 1
        assert {eid[x[0]] for x in state[0]} == set(range(len(edges))) - tree_p
        for _ in range(3):
            check_schedule(state, chosen, eid, rng, stats)
            stats["schedules"] += 1
    return stats


if __name__ == "__main__":
    random = Random(20261222)
    total = Counter()
    for example in (
        regina.Example3.threeSphere(),
        regina.Example3.bingsHouse(),
        regina.Example3.simplicialSphere(),
        regina.Example3.poincare(),
        regina.Triangulation3.fromIsoSig("hLLMMkbdedffggabafhjmg"),
    ):
        total.update(verify(example, random))
    assert all(
        total[k]
        for k in (
            "even matched entries",
            "sinks with multiple occupied faces",
            "proper sinks",
            "multi-letter sinks",
            "trivalent sinks",
            "shortened sinks",
            "nonempty gaps",
            "long gaps",
        )
    )
    print(dict(total))
