"""Count all anonymous inversions and trace the native signed height roster."""
from collections import Counter
from functools import cache
from itertools import permutations
from math import factorial, prod

from verify_primitive_fills_of_the_full_height_root import exposed
from verify_private_triple_height_ribbon import build, native_words, triple_phases


@cache
def involutions(n):
    if n < 2:
        return 1
    return involutions(n - 1) + (n - 1) * involutions(n - 2)


def formula(left, right):
    lp, rp = Counter(left), Counter(right)
    counts = Counter((lp[v], rp[v]) for v in set(lp) | set(rp))
    if any(n != counts[b, a] for (a, b), n in counts.items()):
        return 0
    local = prod(factorial(a) ** n for (a, b), n in counts.items())
    exchanged = prod(factorial(n) for (a, b), n in counts.items() if a < b)
    self_dual = prod(involutions(n) for (a, b), n in counts.items() if a == b)
    return local * exchanged * self_dual


def admits_inversion(left, right, perm):
    inverse_class = {}
    for i, j in enumerate(perm):
        v, w = left[i], right[j]
        if inverse_class.setdefault(v, w) != w or inverse_class.setdefault(w, v) != v:
            return False
    return True


def partitions(n, prefix=(), classes=0):
    if len(prefix) == n:
        yield prefix
        return
    for v in range(classes + 1):
        yield from partitions(n, (*prefix, v), max(classes, v + 1))


def check_anonymous(k):
    orders = tuple(permutations(range(k)))
    total = good = 0
    for partition in partitions(2 * k):
        p, r = partition[:k], partition[k:]
        count = sum(admits_inversion(p, r, order) for order in orders)
        assert formula(p, r) == count
        total += 1
        good += count > 0
    return total, good


def check_native(k):
    n = 9 * k
    _, ref = triple_phases(tuple(range(k)))
    base_ports, base_moves = exposed(build(ref)[0])
    total = 0
    for order in permutations(range(k)):
        _, phases = triple_phases(order)
        ports, moves = exposed(build(phases)[0])
        paired = {0: 0}
        queue = [0]
        for i in queue:
            for old, new in zip(base_moves, moves):
                a, b = old[i], new[paired[i]]
                if a not in paired:
                    paired[a] = b
                    queue.append(a)
                assert paired[a] == b
        words, _, _ = native_words(order, phases)
        for i in range(n):
            port = 4 * i
            t = base_ports.index(port)
            assert ports[paired[t]] == port
            block, bank = divmod(i // 3, 3)
            expected = ((), (block + 1,), (-order.index(block) - 1,))[bank]
            assert words[port ^ 3] == expected
        total += 1
    return total


if __name__ == "__main__":
    for k in range(1, 5):
        print("roster size", k, "partitions and admissible records", check_anonymous(k))
    for k in (1, 3, 5):
        print("private indices", k, "native tables", check_native(k))
