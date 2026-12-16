"""Realize four binary states in one 4-role table and eliminate the reverse-edge vertices."""

from itertools import permutations, product
from random import Random

from verify_four_role_transporter_states import check as native_check
from verify_three_role_transporter_states import canonical, cycles, inverse, involution, mul, submatchings, transporters


def choose_cycle(names, b, c):
    """Find a cyclic vertex rotation with both prescribed geodesic prefixes."""
    local = {v: i for i, v in enumerate(names)}
    perms = [[local[state[i]] for i in names] for state in (b, c)]
    degree = len(names)
    for tail in permutations(range(1, degree)):
        orbit = [0, *tail]
        forward = list(range(degree))
        for i, j in zip(orbit, orbit[1:]+orbit[:1]):
            forward[i] = j
        # Both local permutations must lie on a geodesic 1 -> inverse(forward).
        if all(len(cycles(state)) + len(cycles(mul(inverse(state), inverse(forward)))) == degree+1
               for state in perms):
            return {v: names[forward[local[v]]] for v in names}
    return None


def verify(a, pi, states):
    p = len(a)
    number = {v: j for j, orbit in enumerate(cycles(a), 1) for v in orbit}
    count = len(set(number.values()))
    tails = [number[i] for i in range(p)]
    heads = [number[pi[i]] for i in range(p)]
    # Three dart types: forward e, first half of reverse e, last half of reverse e.
    tail = tails + heads + [count+1+i for i in range(p)]
    head = heads + [count+1+i for i in range(p)] + tails
    first = lambda e: p+e
    last = lambda e: 2*p+e
    triangle = list(range(p, 3*p)) + list(range(p))
    alternatives = []
    for forward, backward in ((states[0], states[1]), (states[2], states[3])):
        next_fw = mul(forward, pi)
        prev_bw = inverse(mul(backward, pi))
        transition = next_fw + list(range(2*p, 3*p)) + [first(j) for j in prev_bw]
        mu = mul(transition, inverse(triangle))
        assert all(tail[mu[i]] == tail[i] and tail[transition[i]] == head[i] for i in range(3*p))
        alternatives.append(mu)
    b, c = alternatives
    valence = {}
    for i, v in enumerate(tail):
        valence.setdefault(v, []).append(i)
    rot = list(range(3*p))
    for ports in valence.values():
        choice = choose_cycle(ports, b, c)
        if choice is None:
            return False
        for i, j in choice.items():
            rot[i] = j
    # The in/out incidence graph is a tree, not just a sparse graph.
    adjacency = {}
    for v, w in zip(tail, head):
        adjacency.setdefault((v, 0), set()).add((w, 1))
        adjacency.setdefault((w, 1), set()).add((v, 0))
    start = next(iter(adjacency)); seen, todo = {start}, [start]
    while todo:
        more = adjacency[todo.pop()] - seen
        seen.update(more); todo.extend(more)
    assert len(seen) == len(adjacency) == len(tail)+1
    native_check(rot, triangle, b, c)

    # The triangle relations eliminate each private vertex. Cyclically reduced
    # words of the two native alternatives must give exactly the four inputs.
    expected = {canonical([tails[i] for i in cycle]) for m in states
                for cycle in cycles(mul(m, pi))}
    obtained = set()
    for mu in alternatives:
        for cycle in cycles(mul(mu, triangle)):
            if cycle[0] < p:
                assert all(i < p for i in cycle)
                obtained.add(canonical([tails[i] for i in cycle]))
                continue
            i = next(k for k, x in enumerate(cycle) if p <= x < 2*p)
            cycle = cycle[i:] + cycle[:i]
            halves = list(zip(cycle[::2], cycle[1::2], strict=True))
            assert all(y == last(x-p) for x, y in halves)
            # Each reverse pair y -> Z_e -> x reads X_y Z_e = X_x^{-1}.
            obtained.add(canonical([tails[x-p] for x, _ in reversed(halves)]))
    assert obtained == expected
    return True


def allowed(a, states):
    return all(tuple(int(m[i] != i) for m in states) not in ((0,1,1,0), (1,0,0,1))
               for i in range(len(a)) if a[i] != i)


def orbit_ids(left, right):
    unseen = set(range(len(left)))
    owner = {}
    while unseen:
        root = min(unseen)
        unseen.remove(root)
        owner[root] = root
        stack = [root]
        while stack:
            i = stack.pop()
            for j in (left[i], right[i]):
                if j in unseen:
                    unseen.remove(j)
                    owner[j] = root
                    stack.append(j)
    return owner


def component_rebase(a, pi, states):
    by_pair = [orbit_ids(mul(states[j], pi), mul(states[j+1], pi)) for j in (0, 2)]
    equations = {}
    vertices = [i for i in range(len(a)) if i < a[i]]
    for i in vertices:
        bits = [m[i] != i for m in states]
        if bits[0] == bits[1] or bits[2] == bits[3]:
            continue
        c, d = (0, by_pair[0][i]), (1, by_pair[1][i])
        sign = bits[0] ^ bits[2]
        equations.setdefault(c, []).append((d, sign))
        equations.setdefault(d, []).append((c, sign))
    flips = {}
    for root in equations:
        if root in flips:
            continue
        flips[root] = False
        stack = [root]
        while stack:
            u = stack.pop()
            for v, sign in equations[u]:
                bit = flips[u] ^ sign
                if v not in flips:
                    flips[v] = bit
                    stack.append(v)
                elif flips[v] != bit:
                    return None
    revised = [list(m) for m in states]
    for j in (0, 2):
        for i in vertices:
            if states[j][i] == states[j+1][i]:
                continue
            comp = by_pair[j//2]
            assert comp[i] == comp[a[i]]
            if flips.get((j//2, comp[i]), False):
                for v in (i, a[i]):
                    revised[j][v], revised[j+1][v] = revised[j+1][v], revised[j][v]
        # Compare dart-labelled circuits, including multiplicity and cyclic orientation.
        def inventory(pair):
            return sorted(canonical(c) for m in pair for c in cycles(mul(m, pi)))
        assert inventory(states[j:j+2]) == inventory(revised[j:j+2])
    assert allowed(a, revised)
    return revised


def main():
    accepted = rejected = extra = 0
    for p in (3, 5, 7):
        a = involution(p, 0)
        ts = list(transporters(a, involution(p, 1)))
        states = list(submatchings(a))
        if p == 3:
            cases = ((pi, ms) for pi in ts for ms in product(states, repeat=4))
        else:
            rng = Random(p)
            cases = [(rng.choice(ts), tuple(rng.choices(states, k=4))) for _ in range(80)]
        for pi, quadruple in cases:
            ok = verify(a, pi, quadruple)
            assert ok == allowed(a, quadruple)
            accepted += ok
            rejected += not ok
            revised = component_rebase(a, pi, quadruple)
            if not ok and revised is not None:
                assert verify(a, pi, revised)
                extra += 1
    a = involution(7, 0)
    pi = [6, 4, 5, 2, 3, 0, 1]
    all_states = list(submatchings(a))
    case = [all_states[i] for i in (7, 1, 2, 4)]
    assert all(not allowed(a, reordering) for reordering in permutations(case))
    assert verify(a, pi, component_rebase(a, pi, case))
    print(f'{accepted} directly compatible and {extra} additional component-flipped native tables; '
          f'{rejected} initial incompatibilities checked')


if __name__ == '__main__':
    main()
