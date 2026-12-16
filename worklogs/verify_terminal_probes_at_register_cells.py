"""Check terminal probes, native augmented-cell pins and the endpoint barriers."""

from verify_adaptive_cycle_certificates import (
    check_trivial_presentation,
    compose,
    length,
)
from verify_clock_cycle_substitution import cycles, inverse, transitive
from verify_complementary_register_slides import slide
from verify_swapped_register_arms import erase_earlier
from verify_dyadic_dispatch import Array, Read
from verify_one_cheap_chord_order import toggle
from verify_register_visit_return import circle, move
from verify_renewed_register_cells import check, recover


def draw(reads, owner, words, G, marker, firings, packets, answer, policy):
    d = len(packets)
    g = (G - 2) // 2
    regular = [1 + 2 * i for i in range(g)]
    probes = [2 + 2 * i for i in range(g)]
    guards = {v: marker + 1 + k for k, v in enumerate(regular)}
    degree = marker + 1 + g
    init = reads[1].state
    rotor = [
        a
        for i, cell in enumerate(init)
        for a in (([guards[i]] if i in guards else []) + list(cell))
    ]
    current = circle(words[0] + rotor, degree)
    forward = [current]
    returning = []
    forward_rows = [list(init[i]) for i in regular] + [words[0]]
    before = len(forward_rows)
    return_rows = []
    changes = []
    for i in regular:
        mid = toggle(current, [(guards[i], init[i][-1])])
        forward.extend([mid, current])
    ledger = [marker]
    visits = []
    for t, ((H, w, J), (B, _)) in enumerate(zip(packets, firings)):
        state = reads[1 + 2 * t].state
        i = owner[J[0]]
        D, R = list(state[i][:1]), list(state[i][1:])
        si = rotor.index(R[0])
        L, S = rotor[:si], rotor[si:]
        U = (S + L)[len(R) : -len(D)]
        V = U + J + R
        mid, full = move(current, rotor, S + L, ledger[0])
        conventional, end = move(full, B, J + R + [w], D[0])
        switched = toggle(full, [(w, U[-1])])
        assert toggle(switched, [(inverse(full)[w], R[-1])]) == end
        K = L
        gap = R[0]
        if t and i in regular and visits[-1] in regular:
            use_suffix = i < visits[-1] if policy is None else (policy >> t) & 1
            if use_suffix:
                K = S
                gap = ledger[0]
        midret, old = move(full, K, K, gap)
        assert old == current
        forward.extend([mid, full, switched, end])
        returning.append([conventional, full, midret, current])
        visits.append(i)
        forward_rows.extend([rotor, V])
        return_rows.append([B, K])
        changes.append((D, R, U, J, H))
        rotor = H + U + J
        ledger = R + [w] + D + ledger
        current = end
    schedule = forward + [q for row in reversed(returning) for q in row]
    switches = [compose(inverse(p), q) for p, q in zip(schedule, schedule[1:])]
    assert (
        schedule[0] == schedule[-1]
        and len(switches) == 2 * (degree - 1)
        and transitive(switches)
        and all(length(x) == 1 for x in switches)
    )
    data = Array(
        [
            Read("", (), [], r)
            for r in forward_rows + [v for r in reversed(return_rows) for v in r]
        ]
    )
    data.permutations()

    def interval_row(t):
        return len(forward_rows) + 2 * (d - 1 - t) + 1

    probe_pins = {}
    witness = {}
    for t, (D, R, U, J, H) in enumerate(changes):
        a = before + 2 * t
        v = a + 1
        slide(data, a, v, R + U)
        if t < d - 1:
            if H:
                slide(data, v, a + 2, U + J)
            else:
                erase_earlier(data, v, a + 2, U + J)
                if visits[t] in probes:
                    probe_pins[visits[t]] = v
                    witness[visits[t] - 1] = interval_row(t)
    data.permutations()
    for p, k in probe_pins.items():
        (x,) = init[p][1:]
        (pin,) = data.rows[k]
        for h, row in enumerate(data.rows):
            if h != k:
                row[:] = [v for v in row if data.names[v] != x]
        data.orders[x] = [pin]
    data.permutations()
    if d <= 12:
        check_trivial_presentation(
            data.next_name, [[data.names[s] for s in row] for row in data.rows]
        )

    def names(h):
        return [data.names[v] for v in data.rows[h]]

    for i in regular:
        p = i + 1
        s = init[p][0]
        state = reads[1 + 2 * visits.index(p)].state
        assert names(witness[i]) == [guards[i], *state[i], s]

    # Strip all possible earlier/later full reads from the return corridor.
    def segment(h, i):
        row = data.rows[h]
        o = names(h)
        p = i + 1
        s = init[p][0]
        if guards[i] not in o or s not in o:
            return None
        j = o.index(guards[i])
        k = o.index(s)
        if k <= j or any(owner.get(x) != i for x in o[j + 1 : k]):
            return None
        return row[j : k + 1]

    def attempt(h, i):
        seq = segment(h, i)
        if seq is None:
            return False
        p = data.rows[witness[i]]
        assert data.names[p[0]] == data.names[seq[0]]
        for direction in [1, -1]:
            ends = [(p[0], seq[0]), (p[-1], seq[-1])]

            def next_to(x, y):
                ring = data.orders[data.names[x]]
                return ring[(ring.index(x) + direction) % len(ring)] == y

            if all(next_to(x, y) for x, y in ends):
                assert len(seq) < len(data.rows[h])
                for x in seq:
                    data.rows[h].remove(x)
                    data.orders[data.names[x]].remove(x)
                if d <= 12:
                    data.permutations()
                return True
        return False

    jobs = [
        (interval_row(t), i)
        for t in range(d)
        for i in regular
        if visits[t] not in probes and segment(interval_row(t), i)
    ]
    start = len(jobs)
    changed = True
    while changed:
        changed = False
        for h, i in jobs:
            changed = attempt(h, i) or changed
    r, f, physical = data.permutations()
    named = {s: i for i, ring in enumerate(cycles(r)) for s in ring}
    clock = [named[physical[s]] for s in data.rows[before - 1]]
    original = {data.names[s]: named[physical[s]] for s in data.rows[before - 1]}
    records = [
        (
            [named[physical[s]] for s in data.rows[interval_row(t) - 1]],
            None if q is None else original[q],
        )
        for t, (_, q) in enumerate(firings)
    ]
    assert (
        recover(clock, original[marker], {original[w] for _, w, _ in packets}, records)
        == answer
    )
    if d <= 12:
        check_trivial_presentation(
            data.next_name, [[data.names[s] for s in row] for row in data.rows]
        )
    left = [(h, i) for h, i in jobs if segment(h, i)]
    rev = {interval_row(t): t for t in range(d)}

    def label(site):
        rows = [h for h, r in enumerate(data.rows) if site in r]
        return tuple(rev.get(h, "other") for h in rows)

    if left:
        h, i = left[0]
        p = data.rows[witness[i]]
        barrier = []
        for x in (p[0], p[-1]):
            ring = data.orders[data.names[x]]
            pos = ring.index(x)
            barrier.append([label(ring[(pos + j) % len(ring)]) for j in (1, -1)])
    else:
        barrier = None
    return start, [(rev[h], i) for h, i in left], barrier


def test(word, policy=None):
    # distinguished hub is code 0, all other positive codes denote leaves.
    codes = [x for leaf in word for x in (0, leaf)]
    g = max(codes) + 1
    visits = tuple([2 * i + 1 for i in codes] + [0] + list(range(2, 2 * g + 1, 2)))
    return check(visits, False, True, compiler=lambda *args: draw(*args, policy))


if __name__ == "__main__":
    result = test((1, 2, 1))
    total, remaining, barriers = result
    assert total == 3 and remaining == [(3, 3), (4, 3)]
    assert barriers == [[(5,), ("other",)], [(6,), ("other",)]]
    for policy in (0, 1022, 0b1010101010, 0b0101010100):
        _, remaining, _ = test((1, 3, 2, 1, 3), policy)
        for transition in (5, 6):
            assert any((transition, block) in remaining for block in (3, 7))
    for leaves in [
        (1, 2, 1),
        (2, 1, 2, 1),
        (1, 2, 3, 2, 1, 3),
        (3, 1, 3, 2, 3, 1, 3, 2),
    ]:
        total, remaining, _ = test(leaves)
        print(
            "Leaf order", leaves, "full reads", total, "cleared", total - len(remaining)
        )
