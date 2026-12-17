"""Compare the literal square links and binary presentation with the packet formulas."""

from itertools import permutations


def orbits(permutation):
    unseen = set(range(len(permutation)))
    result = []
    while unseen:
        current = min(unseen)
        orbit = []
        while current in unseen:
            unseen.remove(current)
            orbit.append(current)
            current = permutation[current]
        result.append(orbit)
    return result


def rank(vectors):
    pivots = {}
    for row in vectors:
        while row and row.bit_length() in pivots:
            row ^= pivots[row.bit_length()]
        if row:
            pivots[row.bit_length()] = row
    return len(pivots)


def parity_vector(occurrences):
    row = 0
    for index in occurrences:
        row ^= 1 << index
    return row


def check(rho, f, numerical_pages=False):
    n = len(rho)
    clock = [(i + 1) % n for i in range(n)]
    predecessor = [(i - 1) % n for i in range(n)]
    inverse_f = [f.index(i) for i in range(n)]
    s = [clock[rho[predecessor[i]]] for i in range(n)]
    addresses = [(kind, i) for i in range(n) for kind in "abcdLlX"]
    q = {}
    r = {}
    for i in range(n):
        for kind, next_kind in zip("aLbc", "LXcb"):
            q[kind, i] = next_kind, i
        q["X", i] = "a", clock[i]
        q["l", i] = "l", i
        q["d", i] = "d", f[i]
        for first, second in ["ab", "cd", "Ll"]:
            r[first, i], r[second, i] = (second, i), (first, i)
        r["X", i] = "X", rho[i]
    address_number = {address: j for j, address in enumerate(addresses)}
    packets = orbits([address_number[r[address]] for address in addresses])
    h = {addresses[j]: len(addresses) + k for k, block in enumerate(packets) for j in block}
    turns = [[] for _ in range(len(addresses) + len(packets))]
    rows = []
    partners = {}
    h_stubs = {}
    for j in addresses:
        second, third = (r[j], j) if j[0] == "d" else (j, r[j])
        first, second, third, fourth = (
            address_number[q[j]], address_number[second], address_number[third], h[q[j]]
        )
        rows.append(parity_vector([first, second, third, fourth]))
        if numerical_pages:
            q_dart = (first, 0)
            own = (address_number[j], 1)
            following = (address_number[r[j]], 2)
            if j[0] == "d":
                own, following = following, own
            hub_dart = (fourth, address_number[q[j]])
            for u, v in [(q_dart, own), (following, hub_dart)]:
                partners[u], partners[v] = v, u
            h_stubs.setdefault(fourth, []).append(hub_dart)
        for u, v in [(first, second), (third, fourth)]:
            turns[u].append(v)
            turns[v].append(u)
    def node(kind, i):
        return address_number[kind, i]
    for i in range(n):
        assert sorted(turns[node("d", i)]) == sorted([
            h["a", i], h["c", f[i]], node("c", inverse_f[i])
        ])
        assert sorted(turns[h["a", i]]) == sorted([node("X", rho[predecessor[i]]), node("d", i)])
        assert sorted(turns[h["c", i]]) == sorted([node("d", inverse_f[i]), node("a", i)])
        assert sorted(turns[h["L", i]]) == sorted([node("b", i), node("L", i)])
    unseen = set(range(len(turns)))
    link_components = []
    while unseen:
        stack = [next(iter(unseen))]
        component = set()
        while stack:
            u = stack.pop()
            if u not in unseen:
                continue
            component.add(u)
            unseen.remove(u)
            stack.extend(turns[u])
        link_components.append(component)
    core_packets = orbits(rho)
    extras = [{h["X", block[0]], *(node("l", i) for i in block)} for block in core_packets]
    rest = set(range(len(turns))) - set.union(*extras)
    assert {frozenset(part) for part in link_components} == {frozenset(part) for part in [rest, *extras]}
    if numerical_pages:
        rotation = {
            (j, k): (j, (k + (1 if i % 2 else -1)) % 3)
            for j, (_, i) in enumerate(addresses)
            for k in range(3)
        }
        for stubs in h_stubs.values():
            for k, dart in enumerate(stubs):
                rotation[dart] = stubs[(k + 1) % len(stubs)]
        darts = {dart: j for j, dart in enumerate(rotation)}
        faces = orbits([darts[rotation[partners[dart]]] for dart in darts])
        assert len(turns) - len(darts) // 2 + len(faces) == 2 * len(link_components)
        for block in packets:
            assert all(addresses[j][1] % 2 == addresses[block[0]][1] % 2 for j in block)
    num_vertices = len(packets) + len(link_components)
    literal_betti = len(turns) - num_vertices + 1 - rank(rows)
    height_rows = [parity_vector([i, f[i]]) for i in range(n)]
    height_rows.extend(parity_vector(block) for block in orbits(s))
    assert literal_betti == n - rank(height_rows)


if __name__ == "__main__":
    for n in range(1, 6):
        choices = list(permutations(range(n)))
        for rho in choices:
            for f in choices:
                check(rho, f)
        print(f"{n} sites, {len(choices) ** 2} packet and clock pairs")

    for half_size in range(1, 7):
        n = 2 * half_size
        for ordering in permutations(range(half_size)):
            f = [None] * n
            for i, j in enumerate(ordering):
                f[2 * i], f[2 * j + 1] = 2 * j + 1, 2 * i
            rho = [(f[(i + 1) % n] - 2) % n for i in range(n)]
            check(rho, f, numerical_pages=True)
        print(f"{n} sites, opposite-parity matchings with synchronized plane rotations")
