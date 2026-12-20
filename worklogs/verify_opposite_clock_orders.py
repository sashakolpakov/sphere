"""Check opposite-clock coefficients, mixed powers and the group presentation."""

from math import prod
from random import Random

from verify_letter_choices import Symmetric, chart, valid
from verify_paired_activations import cycles, det


def interleave(blocks, rng):
    pending = [list(row) for row in blocks]
    result = [0]
    while pending:
        a = rng.choice(pending)
        result.append(a.pop(0))
        if not a:
            pending.remove(a)
    return result


def restriction(order, keep):
    q = list(range(len(order)))
    subset = [i for i in order if i in keep]
    for a, b in zip(subset, subset[1:] + subset[:1]):
        q[a] = b
    return q


def permutations(pi, rho, blocks, offsets):
    n, count = len(pi), len(blocks) + 1
    size = 2 * n * count
    r, p = [None] * size, [None] * size

    def pos(i, t):
        return 2 * ((t % count) * n + i)

    def neg(i, t):
        return 1 + pos(i, t)

    asc, desc = {0}, set(pi)
    powers = [0] * size
    expected = []
    for s in range(count):
        if s:
            block = blocks[s - 1]
            asc.update(block)
            a = restriction(pi, asc)
            c = restriction(rho, desc)
            desc.difference_update(block)
        else:
            a = c = list(range(n))
        expected.append((a, c))
        for i in range(n):
            r[pos(i, s)] = pos(i, s + 1)
            r[neg(i, s)] = neg(i, s - 1)
            p[pos(i, s)] = neg(a[i], s)
            p[neg(c[i], s)] = pos(i, s)
    p[0], p[1] = 0, 1
    assert chart(r, p) == (1, 2)
    for orbit in cycles(p):
        s = orbit[0] // (2 * n)
        if s == 0:
            powers[orbit[0]] = int(orbit[0] != 1)
            continue
        active = [i for i in offsets[s - 1] if pos(i, s) in orbit]
        assert len(active) == 1 and len(orbit) % 2 == 0
        i = active[0]
        x = pos(i, s)
        powers[x] = len(orbit) // 2 + offsets[s - 1][i]
        # The shifted factors reduce to u_i u_{sigma i}^{-1}.
        seq = []
        j = x
        while True:
            value = (1 + ((j // 2) % n)) * (1 if j % 2 == 0 else -1)
            if seq and seq[-1] == -value:
                seq.pop()
            else:
                seq.append(value)
            j = p[j]
            if j == x:
                break
        sigma = restriction(pi, offsets[s - 1])
        assert seq == [i + 1, -1 - sigma[i]]
    return r, p, powers, expected, pos, neg


def exponent_det(r, p, powers):
    rows = []
    n = len(r)
    for orbit in cycles(p):
        for i in orbit[1:]:
            row = [0] * n
            for j, sign in [(i, 1), (r[p[i]], 1), (r[i], -1), (p[i], -1)]:
                row[j] += sign
            rows.append(row)
        row = [int(i in orbit) for i in range(n)]
        k = sum(powers[i] for i in orbit)
        row[r[orbit[0]]] += k
        row[orbit[0]] -= k
        rows.append(row)
    return abs(det(rows))


def reconstruct(pi, rho, blocks, offsets, group, parameters):
    r, p, powers, expected, pos, neg = permutations(pi, rho, blocks, offsets)
    x = [None] * len(r)
    u = [0] * len(pi)
    for block, delta, parameter in zip(blocks, offsets, parameters):
        total = delta[0]
        for i in block:
            u[i] = group.power(parameter, total)
            total += delta[i]
        assert group.power(parameter, total) == 0
    for s, parameter in enumerate(parameters, start=1):
        a, c = expected[s]
        g = group(u[0], parameter, group.back[u[0]])
        for i, z in enumerate(u):
            x[pos(i, s)] = z
            x[neg(i, s - 1)] = group.back[z]
            if a[i] != i:
                u[i] = group(z, parameter)
                if c[i] != i:
                    assert u[i] == group(g, z)
            else:
                u[i] = group(g, z)
        assert parameter == group(group.back[x[pos(0, s)]], u[0])
    for i, z in enumerate(u):
        x[pos(i, 0)] = z
        x[neg(i, -1)] = group.back[z]
    assert valid(group, r, p, x, powers)
    if len(r) <= 72:
        assert exponent_det(r, p, powers) == abs(prod(sum(d.values()) for d in offsets))


def main():
    rng = Random(3752)
    group = Symmetric(5)
    noncommuting = False
    for sizes in ([1], [2], [1, 1], [1, 2, 1], [2, 3], [1] * 8, [4, 1, 2, 5]):
        blocks, start = [], 1
        for k in sizes:
            blocks.append(list(range(start, start + k)))
            start += k
        for mode in (0, 1, 2):
            for _ in range(3):
                pi, rho = (interleave(blocks, rng) for _ in range(2))
                parameters, offsets = [], []
                for block in blocks:
                    d = {i: rng.randrange(-4, 5) for i in block}
                    e = mode * rng.choice((-1, 1))
                    d[0] = e - sum(d.values())
                    offsets.append(d)
                    parameters.append(
                        rng.choice(
                            [i for i in range(len(group.back)) if not group.power(i, e)]
                        )
                    )
                noncommuting |= any(
                    group(a, b) != group(b, a) for a in parameters for b in parameters
                )
                reconstruct(pi, rho, blocks, offsets, group, parameters)
    assert noncommuting
    print("Checked both clocks, cyclic products, determinants and free product labels.")


if __name__ == "__main__":
    main()
