"""Check the packet order and replay the double-matching correspondence inverse."""

from itertools import permutations
from random import Random

from verify_positive_tree_branch_extension import cycles, inverse, product


def rotation(order):
    return dict(zip(order, order[1:] + order[:1], strict=True))


def switch(size, pairs):
    result = list(range(size))
    for i, j in pairs:
        result[i], result[j] = j, i
    return tuple(result)


def count(permutation):
    return len(cycles(permutation))


def first_return(permutation, keep):
    result = list(range(len(permutation)))
    omitted = 0
    for cycle in cycles(permutation):
        order = [i for i in cycle if i in keep]
        if order:
            for i, j in rotation(order).items():
                result[i] = j
        else:
            omitted += 1
    return tuple(result), omitted


def orbit_count(p, q):
    remaining = set(range(len(p)))
    total = 0
    while remaining:
        total += 1
        stack = [remaining.pop()]
        while stack:
            i = stack.pop()
            for j in (p[i], q[i]):
                if j in remaining:
                    remaining.remove(j)
                    stack.append(j)
    return total


def order_blocks(beta, t):
    r = len(t) // 2
    gamma = product(inverse(t), product(beta, t))
    blocks = {0: (0,), **{a: (beta[a], a) for a in range(1, r + 1)}}
    block_at = {i: a for a, block in blocks.items() for i in block}
    order = [0]
    tail = 0
    while gamma[tail] != tail:
        target = gamma[tail]
        a = block_at[target]
        previous = block_at[tail]
        pos = order.index(previous) + int(tail == blocks[previous][-1])
        order.insert(pos, a)
        tail = beta[target]
    used = set(order)
    for a in blocks:
        while a not in used:
            order.append(a)
            used.add(a)
            a = block_at[gamma[a]]
    perm = list(range(len(t)))
    for src, dst in rotation(order).items():
        perm[src] = dst
    ell = product(beta, perm)
    assert count(ell) == 1
    for matching in (beta, gamma):
        assert count(matching) + count(product(ell, matching)) == len(t) + 1
    return tuple(perm)


def verify_inverse(beta, reps, sigma, clock, rng):
    m = len(beta)
    reps = set(reps)
    t = tuple(rotation(clock)[i] for i in range(m))
    ports = [(i, m + i) for i in range(m)]
    edges = [(m + i, t[i]) for i in range(m)]
    c = switch(2 * m, ports)
    match = switch(2 * m, edges)
    kc = switch(2 * m, [pair for pair in ports if rng.randrange(2)])
    kt = switch(2 * m, [pair for pair in edges if rng.randrange(2)])
    g = product(kc, tuple(beta) + tuple(m + i for i in product(beta, sigma)))
    f = product(g, kt)
    assert product(f, kt) == g
    assert product(product(c, f), kt) == product(c, g)
    # Give the two records independently named darts. Packet numbers in a hub
    # are positions in the marked hub order; private cycles use just their own
    # marked starting darts. The inverse never receives a private-to-hub map.
    start = min(reps)
    order = [start]
    while sigma[order[-1]] != start:
        order.append(sigma[order[-1]])
    position = {a: j for j, a in enumerate(order)}
    ids = tuple(range(2 * m))
    names = [ids, tuple(rng.sample(ids, 2 * m))]

    def record(p, labels):
        hub = next(set(z) for z in cycles(p) if m + start in z)
        key, dart, mate, packet_size = {}, {}, {}, {}
        for a in reps:
            node = position[a]
            phase = 0
            i = a
            while True:
                for site in (i, i + m):
                    private = site not in hub
                    block = ("private", labels[a]) if private else ("hub", node)
                    tag = (block, phase, site // m)
                    key[labels[site]] = tag
                    dart[tag] = labels[site]
                    mate[labels[site]] = labels[match[site]]
                    packet_size[block] = len(next(z for z in cycles(beta) if a in z))
                i = beta[i]
                phase += 1
                if i == a:
                    break
        return key, dart, mate, packet_size

    records = [record(p, ids_) for p, ids_ in zip((g, product(c, g)), names)]
    out = decode(records, len(reps))
    assert out == {i: names[1][i] for i in ids}


def decode(records, number_of_packets):
    (key0, dart0, mate0, sizes), (key1, dart1, mate1, _) = records
    aligned, pending, private_links = {}, [], {}

    def align(x, y):
        if x in aligned:
            assert aligned[x] == y
        else:
            aligned[x] = y
            pending.append((x, y))

    def register_blocks(first, second):
        for phase in range(sizes[first]):
            for shore in (0, 1):
                x = dart0.get((first, phase, shore))
                y = dart1.get((second, phase, shore))
                if x is not None and y is not None:
                    align(x, y)

    for j in range(number_of_packets):
        block = ("hub", j)
        register_blocks(block, block)

    previous = -1
    while len(pending) + len(private_links) > previous:
        previous = len(pending) + len(private_links)
        for x, y in pending:
            align(mate0[x], mate1[y])
            (xblock, j, side) = key0[x]
            (yblock, k, shore) = key1[y]
            assert (j, side) == (k, shore)
            if xblock[0] == yblock[0] == "private":
                private_links[xblock] = yblock
                private_links[("second", yblock)] = xblock
            register_blocks(xblock, yblock)
            if xblock[0] != yblock[0]:
                if xblock[0] == "private" and xblock in private_links:
                    register_blocks(yblock, private_links[xblock])
                if yblock[0] == "private" and ("second", yblock) in private_links:
                    register_blocks(private_links[("second", yblock)], xblock)
    return aligned


def check_three_banks(k, rng):
    def mul(*perms):
        answer = tuple(range(len(perms[0])))
        for perm in reversed(perms):
            answer = product(perm, answer)
        return answer

    lam = tuple(range(1, k)) + (0,)
    alpha, rho, psi, v = (tuple(rng.sample(range(k), k)) for _ in range(4))
    f = mul(v, inverse(rho))
    p = tuple(range(k)) + tuple(2 * k + x for x in lam) + tuple(range(k, 2 * k))
    q = tuple(range(2 * k, 3 * k)) + inverse(psi) + tuple(k + x for x in psi)
    t = tuple(k + x for x in rho) + alpha + tuple(2 * k + x for x in v)
    w, h = mul(rho, v, inverse(psi)), mul(psi, alpha)
    e = mul(inverse(alpha), inverse(rho), inverse(lam), inverse(v))
    assert count(mul(p, q)) == count(psi) + count(mul(lam, psi))
    assert count(mul(q, inverse(t), p, t)) == count(mul(inverse(f), lam)) + count(f)
    assert count(mul(t, inverse(q))) == count(w) + count(h)
    assert count(mul(inverse(t), inverse(p))) == count(e)
    assert mul(w, h, e) == mul(rho, f, inverse(lam), inverse(rho), inverse(f))

    selected = {i for i in range(k) if rng.randrange(2)}
    other = set(range(k)) - selected
    join = switch(3 * k, [(k + psi[i], 2 * k + i) for i in selected])
    t_new = mul(t, join)
    x, y = mul(inverse(v), psi), mul(inverse(psi), rho, v)
    xret, hidden_x = first_return(x, other)
    yret, hidden_y = first_return(y, selected)
    first = mul(alpha, psi, yret)
    second = mul(inverse(rho), inverse(lam), xret, inverse(psi), inverse(alpha))
    for direct, expected, omitted in (
        (mul(t_new, inverse(q)), first, hidden_y),
        (mul(inverse(t_new), inverse(p)), second, hidden_x),
    ):
        compressed, closed = first_return(direct, set(range(k)))
        assert compressed[:k] == expected and closed == omitted

    # With psi=1 compare the masked scalar criterion to the two independent
    # Euler and forest tests on arbitrary unlabelled actions.
    x, y = inverse(v), mul(inverse(f), v, v)
    xret, hidden_x = first_return(x, other)
    yret, hidden_y = first_return(y, selected)
    r = mul(v, inverse(mul(xret, yret)))
    a, b = mul(x, inverse(xret)), mul(inverse(yret), y)
    roots = hidden_y + hidden_x
    extra = orbit_count(a, b) - roots
    assert count(mul(inverse(f), r)) == roots + 2 * extra
    goal = k + 2 * orbit_count(f, r)
    assert (count(f) + count(r) + roots == goal) == (
        extra == 0 and count(f) + count(r) + count(mul(inverse(f), r)) == goal
    )
    if extra == 0 and all(selected.intersection(z) for z in cycles(v)):
        same_orbits = set()
        for i in range(k):
            queue = [i]
            found = {i}
            while queue:
                a = queue.pop()
                for j in (f[a], r[a]):
                    if j not in found:
                        found.add(j)
                        queue.append(j)
            same_orbits.add(v[i] in found)
        assert same_orbits == {True}

    if k <= 5:
        inverse_f = inverse(f)
        candidates = [
            tuple(rotation((0, *p))[i] for i in range(k))
            for p in permutations(range(1, k))
        ]
        best = min(
            k - count(mul(r, lam, inverse_f))
            for lam in candidates
            if count(mul(lam, inverse_f)) + count(f) == k + 1
        )
        assert best == k + 2 * orbit_count(f, r) - count(f) - count(r) - 1


def main():
    rng = Random(840901)
    for r in (2, 3, 7, 16):
        m = 2 * r + 1
        t = tuple(range(1, m)) + (0,)
        for _ in range(8):
            beta = switch(m, zip(range(1, r + 1), rng.sample(range(r + 1, m), r)))
            sigma = order_blocks(beta, t)
            verify_inverse(beta, range(r + 1), sigma, list(range(m)), rng)

    # Two singleton representatives, nontrivial packets of both parities,
    # and two separate intervening runs before the singleton representatives.
    lengths = [1, 3, 4, 1, 5, 2, 6]
    packets = []
    for length in lengths:
        start = sum(map(len, packets))
        packets.append(list(range(start, start + length)))
    reps = [z[0] for z in packets]
    others = [i for z in packets for i in z[1:]]
    beta_dict = {i: j for z in packets for i, j in rotation(z).items()}
    beta = tuple(beta_dict[i] for i in range(len(beta_dict)))
    for _ in range(64):
        rng.shuffle(others)
        sigma_dict = rotation(rng.sample(reps, len(reps)))
        sigma = tuple(sigma_dict.get(i, i) for i in range(len(beta)))
        clock = reps[:3] + others[:5] + reps[3:] + others[5:]
        verify_inverse(beta, reps, sigma, clock, rng)
    for k in (2, 3, 5, 9, 14):
        for _ in range(8):
            check_three_banks(k, rng)
    print(
        "Verified oriented block orders and private-cycle correspondence propagation."
    )


if __name__ == "__main__":
    main()
