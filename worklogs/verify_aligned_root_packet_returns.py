"""Check active packet words, orbitwise variation and the degree-two transfer."""

from collections import Counter
from itertools import permutations, product
from random import Random

from verify_complementary_positive_systems import positive_group
from verify_fixed_paired_prefix_transfer import native_positive
from verify_wheel_registration_counts import compose, cycles, inverse


def length(row):
    return len(row) - len(cycles(row))


def interval(left, right, row):
    return (length(compose(inverse(left), row))
            + length(compose(inverse(row), right))
            == length(compose(inverse(left), right)))


def canonical(word):
    word = tuple(word)
    return min(word[j:] + word[:j] for j in range(len(word)))


def block_rotation(states):
    d, k = len(states) - 1, len(states[0])
    row = [None] * (d*k)
    for i in range(k):
        block = [d*state[i] + j for j, state in enumerate(states[:-1])]
        for x, y in zip(block, block[1:] + block[:1]):
            row[x] = y
    return tuple(row)


def check_variation(stages):
    size = len(stages[0])
    changes = [compose(right, inverse(left)) for left, right in zip(stages, stages[1:])]
    remaining = set(range(size))
    while remaining:
        orbit = {min(remaining)}
        while True:
            enlarged = orbit | {row[i] for row in stages for i in orbit}
            if enlarged == orbit:
                break
            orbit = enlarged
        remaining -= orbit
        cost = sum(len(orbit) - sum(block[0] in orbit for block in cycles(row))
                   for row in changes)
        assert cost == 2*(len(orbit) - 1)


def check_table(source, target, mids, p):
    d, k = len(mids), len(p)
    size = d*k
    z = tuple((i + 1) % size for i in range(size))
    identity = tuple(range(size))
    s_blocks = block_rotation(source)
    t_blocks = block_rotation(target)
    assert interval(identity, z, s_blocks) and interval(identity, z, t_blocks)
    root_prefix = [None] * size
    registration = [None] * size
    block_name = [None] * size
    stages = [tuple(range(k))]
    for j in range(1, d+1):
        layer = j % d
        s, t, mid = source[j], target[j], mids[j-1]
        if layer:
            prefix = compose(t, inverse(mid))
        else:
            prefix = compose(inverse(mid), t)
        stages.extend((compose(inverse(s), mid), compose(inverse(s), t)))
        for i in range(k):
            root_prefix[d*i+layer] = d*prefix[i] + layer
            name = d*source[layer][i] + layer
            block_name[name] = i
            registration[name] = d*target[layer][p[i]] + layer
    root_prefix = tuple(root_prefix)
    h = compose(z, inverse(t_blocks))
    assert interval(identity, inverse(h), root_prefix)
    check_variation(stages)

    f = z + tuple(size+x for x in inverse(t_blocks))
    a = tuple(size+x for x in root_prefix) + identity
    c = compose(f, a)
    s = tuple(size+x for x in registration) + inverse(registration)
    b = compose(inverse(a), s)
    words = Counter()
    for block in cycles(b):
        if block[0] < size:
            letters = [block_name[x] for x in block]
        else:
            letters = [block_name[s[x]] for x in reversed(block)]
        words[canonical(letters)] += 1
    weights = [compose(row, p) for row in stages[1:]]
    assert words == Counter(canonical(block) for row in weights for block in cycles(row))
    small = positive_group(weights)
    native = native_positive(a, c, b)
    assert native.homology() == small.abelianisation()
    if small.countGenerators() == 0 or not small.abelianisation().isTrivial():
        assert native.isSphere() == (small.countGenerators() == 0)
    return native


def main():
    rng = Random(702682)
    universal = active = unary = 0
    for k in range(1, 7):
        identity = tuple(range(k))
        v = tuple((i-1) % k for i in range(k))
        named = list(permutations(identity))
        prefixes = [q for q in named if interval(identity, v, q)]
        for u_inv, v_inv, p in (product(prefixes, prefixes, named) if k <= 3 else
                               ((rng.choice(prefixes), rng.choice(prefixes), rng.choice(named))
                                for _ in range(18))):
            u, other = inverse(u_inv), inverse(v_inv)
            if len(cycles(u)) + len(cycles(other)) + len(cycles(compose(u_inv, other))) != k+2:
                continue
            result = check_table((identity, u_inv, v), (identity, identity, v),
                                 (identity, compose(v, other)), p)
            original = native_positive(u, other, p)
            # Under the common-prefix condition the displayed Euler equality
            # implies a connected old anchor.
            assert original.isSphere() == result.isSphere()
            assert original.homology() == result.homology()
            universal += 1
        for g, p in (product(prefixes, named) if k <= 4 else
                     ((rng.choice(prefixes), rng.choice(named)) for _ in range(30))):
            passed = positive_group((p, compose(inverse(g), p))).countGenerators() == 0
            assert passed == interval(identity, g, p)
            unary += 1
        for d in (2, 3, 4):
            for _ in range(10):
                def random_chain():
                    chain = [identity]
                    for _ in range(d-1):
                        chain.append(rng.choice([q for q in prefixes if interval(chain[-1], v, q)]))
                    return chain + [v]
                source, target = random_chain(), random_chain()
                mids = [rng.choice([q for q in prefixes if interval(a, b, q)])
                        for a, b in zip(target, target[1:])]
                check_table(source, target, mids, rng.choice(named))
                active += 1
    print(f"{universal} degree-two transfers, {active} active native packet tables, "
          f"{unary} one-slot forest tests.")


if __name__ == "__main__":
    main()
