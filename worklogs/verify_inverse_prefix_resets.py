"""Checks for inverse-prefix-resets-in-paired-routing-layers.md."""

from collections import defaultdict
from itertools import pairwise, permutations, product


def mapping(words, rule):
    table = {x: rule(x) for x in words}
    assert set(table.values()) == set(words)
    return table


def inv(p):
    return {y: x for x, y in p.items()}


def compose(*steps):
    # In traversal order.
    result = steps[0]
    for p in steps[1:]:
        result = {x: p[y] for x, y in result.items()}
    return result


class Components:
    def __init__(self, words):
        self.parts = {x: frozenset([x]) for x in words}

    def join(self, x, y):
        if y in self.parts[x]:
            return False
        new = self.parts[x] | self.parts[y]
        for z in new:
            self.parts[z] = new
        return True


def process(words, bounds, h, base, oracle=None, stream=None, aligned=False):
    # A call without the oracle gets only the transmitted masks and answers.
    sending = oracle is not None
    records = [] if sending else iter(stream)
    size = bounds[-1]
    n = len(words)
    parts = Components(words)
    known = {}
    graph = defaultdict(list)
    charge = 0
    raw = 0
    active_counts = dict.fromkeys(words, 0)
    active_parts = 0
    masks = 0

    def spread(todo):
        while todo:
            key, val = todo.pop()
            if key in known:
                assert known[key] == val
                continue
            known[key] = val
            for other, shift in graph[key]:
                todo.append((other, (val + shift) % base))

    def reveal(x, block):
        spread([((x, i), b) for i, b in enumerate(block, start=lo)])

    for t in range(len(bounds) - 1, 0, -1):
        lo, hi = bounds[t - 1 : t + 1]
        beta = compose(h[t], inv(h[t - 1]))
        # Read alpha on old slots as coordinate relabellings.
        alpha = []
        for j in range(lo):
            alpha.append(
                next(
                    (i, a)
                    for i in range(lo)
                    for a in range(base)
                    if all((x[i] + a) % base == beta[x][j] for x in words)
                )
            )
        delta = {x[lo:]: y[lo:] for x, y in beta.items()}
        assert all(delta[x[lo:]] == y[lo:] for x, y in beta.items())
        back = inv(delta)

        def endpoint(x, lo=lo, hi=hi, beta=beta, delta=delta):
            block = tuple(known[x, i] for i in range(lo, hi))
            return beta[x][:lo] + delta[block + x[hi:]]

        old = parts.parts.copy()
        if sending:
            final, edges, omissions = oracle
            bad = omissions[t]
            planning = Components(words)
            planning.parts = old.copy()
            marked = {
                x for x in words if x not in bad and planning.join(x, edges[t][x])
            }
            payload = {x: final[x][lo:hi] for x in marked | bad}
            records.append((marked, bad, payload))
        else:
            marked, bad, payload = next(records)
        masks += len(bad)
        raw += len(marked)
        for x, block in payload.items():
            reveal(x, block)
        for x in marked:
            assert parts.join(x, endpoint(x))
        for x in words:
            if all((x, j) in known for j in range(lo, hi)):
                continue
            p, q = len(old[x]), len(parts.parts[x])
            small = q <= size
            if sending:
                item = (
                    sorted(parts.parts[x]).index(edges[t][x])
                    if small
                    else final[x][lo:hi]
                )
                records.append(item)
            else:
                item = next(records)
            if small:
                dest = sorted(parts.parts[x])[item]
                block = back[dest[lo:]][: hi - lo]
            else:
                raw += 1
                block = item
            before = len(known)
            reveal(x, block)
            assert len(known) - before >= p
            charge += p
        links = []
        for x in words:
            if x in bad:
                continue
            dest = endpoint(x)
            assert dest in parts.parts[x]
            if sending:
                assert edges[t][x] == dest
            if aligned:
                assert not bad
                assert len(old[x]) >= 2 ** active_counts[x]
                if dest[lo:hi] != x[lo:hi]:
                    active_counts[x] += 1
                    active_parts += int(x == min(old[x]))
            for j, (i, a) in enumerate(alpha):
                u, w = (x, i), (dest, j)
                graph[u].append((w, a))
                graph[w].append((u, -a))
                links.append((u, w, a))
        for u, w, a in links:
            if u in known:
                spread([(w, (known[u] + a) % base)])
            if w in known:
                spread([(u, (known[w] - a) % base)])

    assert len(known) == n * size
    assert charge <= n * size and raw <= 3 * n and active_parts <= 2 * n
    if sending:
        return records, masks
    assert next(records, None) is None
    return {x: tuple(known[x, i] for i in range(size)) for x in words}


def check(words, bounds, base, hmaps, u, v, aligned):
    length = len(bounds) - 1
    edges = {}
    omissions = {}
    errors = []
    for t in range(length + 1):
        predicted = compose(inv(hmaps[t]), inv(u[t]), hmaps[t])
        errors.append(sum(predicted[x] != v[t][x] for x in words))
        if t == 0:
            continue
        lo, hi = bounds[t - 1 : t + 1]
        for prefixes in (u, v):
            for x in words:
                old, new = prefixes[t - 1][x], prefixes[t][x]
                assert old[:lo] + old[hi:] == new[:lo] + new[hi:]
        edges[t] = compose(u[t], hmaps[t], inv(hmaps[t - 1]), inv(u[t - 1]))
        other = compose(hmaps[t], inv(v[t]), v[t - 1], inv(hmaps[t - 1]))
        omissions[t] = {x for x in words if edges[t][x] != other[x]}
        assert len(omissions[t]) <= errors[t] + errors[t - 1]
    assert bool(sum(errors)) == bool(sum(map(len, omissions.values())))
    code, masks = process(
        words, bounds, hmaps, base, oracle=(u[-1], edges, omissions), aligned=aligned
    )
    assert masks <= 2 * sum(errors)
    decoded = process(words, bounds, hmaps, base, stream=code, aligned=aligned)
    assert decoded == u[-1]
    return masks


def binary(mixed, defect):
    words = list(product(range(2), repeat=6))
    bounds = [0, 2, 3, 5, 6]
    identity = mapping(words, tuple)
    u = [identity]
    for lo, hi in pairwise(bounds):

        def step(x, lo=lo, hi=hi):
            return tuple(bit ^ int(lo <= j < hi) for j, bit in enumerate(x))

        u.append(compose(u[-1], mapping(words, step)))
    h = [identity] * len(bounds)
    if mixed:
        h[2] = mapping(words, lambda x: (x[1], x[0], *x[2:]))
        h[3] = mapping(words, lambda x: (x[2], 1 - x[0], x[1], *x[3:]))
    v = u.copy()
    if defect:
        for t in range(2, len(bounds)):
            v[t] = mapping(
                words,
                lambda x, t=t: tuple(
                    bit ^ int(j == 2 and x[0] == x[1] == x[3] == 0)
                    for j, bit in enumerate(u[t][x])
                ),
            )
    return check(words, bounds, 2, h, u, v, not mixed and not defect)


def reserve():
    words = list(permutations(range(6), 5))
    bounds = list(range(6))
    identity = mapping(words, tuple)
    h = []
    for t in bounds:

        def step(x, t=t):
            y = list(x)
            if t < 4:
                y[t], y[4] = y[4], y[t]
            return tuple(y)

        h.append(mapping(words, step))
    u = [identity] * len(bounds)
    return check(words, bounds, 6, h, u, u, True)


if __name__ == "__main__":
    assert binary(False, False) == 0
    assert binary(True, False) == 0
    assert binary(True, True) > 0
    assert reserve() == 0
    print(
        "Checked both reset identities, block decoding, exceptions and reserve swaps."
    )
