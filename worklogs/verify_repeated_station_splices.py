"""Native checks for repeated local two-direction splices and their complete inverse."""

from itertools import combinations, pairwise, product
from random import Random

from verify_double_colour_black_splices import cross_polytope
from verify_edge_orbit_sphere_registration import inverse, triangulation
from verify_invariant_sphere_atom_relays import station_form
from verify_odd_return_sphere_doubles import rooted_pair
from verify_zero_cost_odd_return_welds import (
    cuts,
    cycles,
    packet_join,
    packet_undo,
    sphere,
)


def union(a, b):
    return tuple(tuple(p) + tuple(len(p) + x for x in q) for p, q in zip(a, b))


def swap(pair, a, b, directions):
    result = []
    for c, row in enumerate(pair):
        p = list(row)
        if 2 * c in directions:
            p[a], p[b] = p[b], p[a]
        if 2 * c + 1 in directions:
            p = [b if x == a else a if x == b else x for x in p]
        result.append(tuple(p))
    return tuple(result)


def neighbours(pair):
    r, g = pair
    return list(zip(r, inverse(r), g, inverse(g)))


def components(adj, allowed):
    rest = set(allowed)
    result = []
    while rest:
        queue = [rest.pop()]
        for i in queue:
            for j in adj[i]:
                if j in rest:
                    rest.remove(j)
                    queue.append(j)
        result.append(set(queue))
    return result


def separators(pair):
    adj = neighbours(pair)
    result = {}
    for cc in components(adj, range(len(adj))):
        for a, b in combinations(sorted(cc), 2):
            pieces = components(adj, cc - {a, b})
            if len(pieces) < 2:
                continue
            assert len(pieces) == 2
            own = next(c for c in pieces if adj[a][1] in c)
            assert adj[b][1] not in own
            result[a, b] = tuple(i for i, x in enumerate(adj[a]) if x not in own)
    return result


def check_inverse(pair, history, choose_max):
    undone = []
    while actual := separators(pair):
        key = (max if choose_max else min)(actual)
        s = actual[key]
        pair = swap(pair, *key, s)
        undone.append((*key, s))
    assert set(undone) == set(history)
    for centre, _, _ in history:
        assert [x for x in undone if x[0] == centre] == [
            x for x in reversed(history) if x[0] == centre
        ]
    return pair


def colour_splice(left, right, selected):
    n = len(left[0])
    rows = [list(p) + [n + j for j in q] for p, q in zip(left, right)]
    for colour, a, b in selected:
        row = rows[colour]
        row[a], row[n + b] = row[n + b], row[a]
    return rows


def orbit(rows, c, d):
    back = inverse(rows[d])
    result = []
    x = 0
    while x not in result:
        result.append(x)
        x = back[rows[c][x]]
    return result


def rod(length, c, d):
    atom = cross_polytope()
    circuit = orbit(atom, c, d)
    assert len(circuit) == 2
    rows = atom
    port = circuit[1]
    last = 0
    for _ in range(1, length):
        last = len(rows[0])
        rows = colour_splice(rows, atom, [(c, port, 0)])
        port = last + circuit[1]
    marks = [(c, 0, 0), (d, 0, last)]
    return rows, marks


def rod_checks():
    seed = ((0,),) * 4
    tested = 0
    for a in range(1, 4):
        for b in range(1, 4):
            left, lmarks = rod(a, 0, 1)
            right, rmarks = rod(b, 2, 3)
            preliminary = colour_splice(seed, left, lmarks)
            output = colour_splice(preliminary, right, rmarks)
            assert triangulation(output).isSphere()
            ordinary = station_form(output)
            assert not cuts(ordinary)
            pieces = components(
                neighbours(ordinary), set(range(len(ordinary[0]))) - {0, 1}
            )
            assert sorted(len(z) for z in pieces) == sorted([16 * a, 16 * b])
            for rows, marks in ((left, lmarks), (right, rmarks)):
                # Both endpoints of each actual face are in the marked shore.
                endpoints = [(2 * x, 2 * rows[c][x] + 1) for c, _, x in marks]
                for shore in cuts(station_form(rows)).values():
                    for x, y in endpoints:
                        assert (x in shore) == (y in shore)
                    assert (endpoints[0][0] in shore) != (endpoints[1][0] in shore)
            tested += 1
    wrong, marks = rod(2, 0, 1)
    wrong = colour_splice(wrong, seed, [(2, 2, 0)])
    right, rmarks = rod(2, 2, 3)
    out = colour_splice(colour_splice(seed, wrong, marks), right, rmarks)
    assert triangulation(out).isSphere() and cuts(station_form(out))
    print("opposite-shore sphere assemblies", tested, "plus off-path control")


def page_checks():
    def body(n):
        p = tuple((i + 1) % n for i in range(n))
        return p, p

    count = branches = 0
    for k in range(2, 5):
        sites = list(range(0, 2 * k, 2))
        for shift in range(k):
            rotated = sites[shift:] + sites[:shift]
            out, offset = packet_join(body(9), body(10), 0, sites, rotated)
            assert sphere(out) and not cuts(out)
            cc = cycles(out[0])
            assert len(cc) == k and sum(len(c) % 2 for c in cc) == 1
            old, registered = packet_undo(out)
            expected = {
                (0, frozenset((x, offset + y)))
                for x, y in zip(sites, reversed(rotated))
            }
            assert registered == expected
            assert len(old[0]) == 19
            count += 1
            for c in cc:
                if len(c) % 2:
                    continue
                marked = {
                    i for cycle in cycles(out[1]) if len(cycle) == 2 for i in cycle
                }
                ordered = [
                    x for x in c[::2] if x not in marked and out[0][x] not in marked
                ]
                if len(ordered) < 2:
                    ordered = [
                        x
                        for x in c[1::2]
                        if x not in marked and out[0][x] not in marked
                    ]
                if len(ordered) < 2:
                    continue
                w, off = packet_join(out, body(8), 0, ordered[:2], [0, 2])
                assert sphere(w) and not cuts(w)
                _, data = packet_undo(w)
                assert data == expected | {
                    (0, frozenset((x, off + y))) for x, y in zip(ordered[:2], (2, 0))
                }
                branches += 1
    assert branches
    print("cyclic page shifts", count, "reused even cycles", branches)


def solve():
    rod_checks()
    page_checks()
    alphabet = list(combinations((0, 2, 3), 2))
    atom = station_form(cross_polytope())
    host = ((1, 2, 0), (1, 2, 0))
    assert not separators(atom)
    distinct = set()
    for length in range(1, 4):
        for choices in product(alphabet, repeat=length):
            if any(a == b for a, b in pairwise(choices)):
                continue
            built = atom
            for s in choices:
                root = len(built[0])
                built = swap(union(built, atom), 1, root, s)
            distinct.add(rooted_pair(*built, 0))
    assert len(distinct) == 21
    for i, s in enumerate(alphabet):
        direction = (0, 2) if s == (2, 3) else (2, 3)
        chain = atom
        history = []
        disjoint = atom
        expected = {}
        for centre, step in [(1, s), (1, direction), (17, s), (2, s), (1, s)]:
            root = len(chain[0])
            key = (centre, root)
            chain = swap(union(chain, atom), centre, root, step)
            disjoint = union(disjoint, atom)
            history.append((*key, step))
            expected = {k: v for k, v in expected.items() if centre not in k}
            expected[key] = step
            assert separators(chain) == expected
        assert check_inverse(chain, history, False) == disjoint
        assert check_inverse(chain, history, True) == disjoint
        assert not cuts(chain)
        joined = swap(union(host, chain), 0, 3, s)
        assert sphere(joined) and not cuts(joined)
        perm = list(range(len(joined[0])))
        Random(i).shuffle(perm)
        rows = tuple(tuple(perm[p[j]] for j in inverse(perm)) for p in joined)
        assert sphere(rows)
    print(
        "21 rooted repeated-centre words, 3 nested fixtures, two inverse orders; all successful hosts irreducible."
    )


if __name__ == "__main__":
    solve()
