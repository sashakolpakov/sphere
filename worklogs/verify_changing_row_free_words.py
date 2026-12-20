"""Check dynamic interval products by physically performing all insertions."""

from itertools import chain, permutations, product
from random import Random

from verify_two_block_free_identity import inverse
from verify_two_block_orders import reduce


def join(*words):
    return reduce(chain.from_iterable(words))


def check(h, word, rng, use_changes):
    k = len(word)
    q = k + h
    t = dict(enumerate(word, 1))
    sites = range(1, h + 1)
    indices = range(1, k + 1)
    rho = sorted(indices, key=lambda i: (t[i], i))
    # Number pairs by opening position. Record the prescribed processing order.
    processing = []
    for s in sites:
        processing.append(s)
        processing.extend(i + h for i in rho if t[i] == s)
    right = list(reversed(sites)) + [h + i for i in reversed(rho)]
    end = {j: a for a, j in enumerate(right, q + 1)}
    raw = {}
    for i in indices:
        s = sum(processing.index(j) < processing.index(i + h) for j in sites)
        assert s == t[i] and all(j < i + h < end[j] < end[i + h] for j in sites)

    # An arbitrary sequence of elementary basis changes.
    basis = {i: [i] for i in range(1, q + 1)}
    for _ in range(q):
        a, b = rng.sample(range(1, q + 1), 2)
        basis[a] = join(inverse(basis[b]), basis[a])
    mu = {s: basis[s] for s in sites}
    extra = {s: ([] if s == 1 else [q + s - 1]) for s in sites}
    c = {i: [q + h + i - 1] for i in indices}
    row = mu.copy()
    prefixes = {q: [2 * q]}
    powers = {}
    change = {}
    cost = sum(map(len, mu.values()))
    previous = None
    for i, s in t.items():
        left = join(*(row[j] for j in range(1, s)))
        prefixes[h + i - 1] = join(left, c[i])
        if previous is not None:
            a, b = sorted((t[i - 1], s))
            block = join(*(row[j] for j in range(a, b)))
            cost += len(block)
            assert join(inverse(previous), left) == (block if a == t[i - 1] else inverse(block))
        previous = left
        new = join(basis[i + h], row[s]) if use_changes else basis[i + h]
        change[i] = join(new, inverse(row[s]))
        cost += len(change[i])
        powers[h + i] = join(inverse(c[i]), inverse(change[i]), c[i])
        row[s] = new
    y = {s: join(inverse(mu[s]), row[s]) for s in sites}
    for s in sites:
        prefixes[s - 1] = join(*(mu[r] for r in range(1, s)), extra[s])
        prefixes[end[s]] = join(*(row[r] for r in range(1, s)), mu[s], extra[s])
        powers[s] = join(inverse(extra[s]), inverse(mu[s]), extra[s])
    for i, s in t.items():
        prefixes[end[h + i]] = join(
            *(y[r] for r in range(1, s)), inverse(mu[s]), change[i], c[i]
        )

    for i in range(1, 2 * q + 1):
        raw[i] = join(inverse(prefixes[i - 1]), prefixes[i])
    assert sum(map(len, raw.values())) + sum(map(len, powers.values())) <= 40 * cost

    # Execute all powers from the raw letters alone. Negative positions are
    # markers for insertions and never count as original endpoints.
    factors = list(raw.items())
    for position in processing:
        slots = {j: a for a, (j, _) in enumerate(factors) if j > 0}
        l, r = slots[position], slots[end[position]]
        current = join(*(w for _, w in factors[l : r + 1]))
        assert current == inverse(powers[position])
        factors.insert(r + 1, (-end[position], current))
        factors.insert(l, (-position, inverse(current)))
    assert join(*(w for _, w in factors)) == prefixes[2 * q]


def main():
    rng = Random(65142)
    for h, word in [(1, [1] * 8), (6, [4]), (7, [2, 7, 2, 3, 7, 7, 3, 2, 4])]:
        check(h, word, rng, False)
        check(h, word, rng, True)
    for word in permutations(range(1, 6)):
        check(5, word, rng, False)
    for word in product(range(1, 4), repeat=4):
        check(3, word, rng, True)
    print("Changing row, gap orders, powers and word recovery passed.")


if __name__ == "__main__":
    main()
