"""Check the two orbit costs on the original binary system and test list splicing."""

from collections import Counter
from itertools import permutations
from random import Random

from verify_bank_exchange import cycles
from verify_binary_four_return_rank import rank
from verify_cube_block_tree import y_of
from verify_two_hub_rotations import c, inv, mul, o, orbs


def contract(rotation, swap):
    def labels(p):
        unused = set(p)
        names = {}
        while unused:
            u = v = unused.pop()
            names[v] = v
            while p[u] != v:
                u = p[u]
                unused.remove(u)
                names[u] = v
        return names

    while rotation:
        names = labels(rotation)
        if len(set(names.values())) == 1:
            return rotation, swap
        i = next(i for i, j in swap.items() if names[i] != names[j])
        j = swap[i]
        old_return = {i: rotation[j] for i, j in swap.items()}
        del swap[i], swap[j]

        def first(u, old_return=old_return):
            v = old_return[u]
            while v not in swap:
                v = old_return[v]
            return v

        incoming = {v: u for u, v in rotation.items()}
        x, y = incoming[i], incoming[j]
        if x != i:
            rotation[x] = rotation[j] if y != j else rotation[i]
        if y != j:
            rotation[y] = rotation[i] if x != i else rotation[j]
        del rotation[i], rotation[j]
        new_return = {i: rotation[j] for i, j in swap.items()}
        assert new_return == {i: first(i) for i in swap}
        assert len(set(labels(old_return).values())) == max(
            1, len(set(labels(new_return).values()))
        )
    return rotation, swap


def check_lists(a, b):
    pairs = 0
    bi = inv(b)
    for row in orbs(a, b):
        sigma = {2 * i: 2 * a[i] for i in row}
        sigma.update({2 * i + 1: 2 * bi[i] + 1 for i in row})
        tau = {j: j ^ 1 for j in sigma}
        sigma, tau = contract(sigma, tau)
        sigma, tau = contract({i: sigma[j] for i, j in tau.items()}, tau)
        pairs += len(tau) // 2
    assert pairs == len(a) + 2 * o(a, b) - c(a) - c(b) - c(mul(b, inv(a)))


def cost(u, v, a, b):
    q = o(a, b)
    j = len(a) + 2 * q - c(a) - c(b) - c(mul(b, inv(a)))
    extra = c(a) + c(b) - c(u) - c(v) - q + 1
    assert j >= 0 and not j % 2 and extra >= 0
    return j + extra


def test(h, z, stats):
    n = len(h)
    y = y_of(h, z)
    d = c(mul(z, inv(y)))
    if c(z) + c(y) + d != n + 2 or o(z, y) != 1:
        return
    h2 = mul(h, h)
    h4 = mul(h2, h2)
    s = mul(z, h)
    s2 = mul(s, s)
    assert mul(s2, inv(h4)) == mul(z, inv(y))
    if stats["lists"] < 1000:
        for a, b in [(h2, z), (h4, s2)]:
            check_lists(a, b)
        stats["lists"] += 1
    p = sum(len(w) % 2 for w in cycles(h))
    r = c(h) - p - o(h2, z) + 1
    one = cost(h, z, h2, z)
    assert one == d - p - r <= d - 1
    rows = [(1 << i) ^ (1 << h[i]) ^ (1 << h2[i]) ^ (1 << z[i]) for i in range(n)]
    sums = []
    for orbit in orbs(h4, s):
        x = 0
        for i in orbit:
            x ^= rows[h[i]]
        for w in cycles(h):
            bits = {x >> i & 1 for i in w}
            assert len(bits) == 1 and (len(w) % 4 == 0 or bits == {0})
        sums.append(x)
    four = sum(len(w) % 4 == 0 for w in cycles(h))
    assert rank(sums) <= four
    two = cost(h, s, h4, s2)
    stats["actions"] += 1
    if rank(rows) != n - 1:
        stats["rank needed"] += int(two > n - d)
        return
    assert rank(sums) == len(sums) - 1
    assert o(h4, s2) <= four + 1 + c(s2) - c(s)
    assert two == n - d + o(h4, s2) + 1 - c(h) - c(s) <= n - d
    stats["binary"] += 1
    stats["first cheaper"] += int(one < two)
    stats["second cheaper"] += int(two < one)


def main():
    rng = Random(16419)
    stats = Counter()
    for n in (1, 3, 5):
        for h in permutations(range(n)):
            for z in permutations(range(n)):
                test(h, z, stats)
    for n in (7, 9, 13, 19):
        for _ in range(4000):
            h = tuple(rng.sample(range(n), n))
            z = tuple(rng.sample(range(n), n))
            test(h, z, stats)
            test(h, h, stats)
    print(stats)
    assert stats["first cheaper"] and stats["second cheaper"]


if __name__ == "__main__":
    main()
