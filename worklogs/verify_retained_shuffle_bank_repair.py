"""Verify the retained shuffle genus, cuts, and the mixed-bank rank obstruction."""

from itertools import permutations, product
from random import Random

from verify_wheel_registration_counts import compose, cycles, inverse, rank


def orbit_blocks(rows):
    todo = set(range(len(rows[0])))
    parts = []
    while todo:
        block, stack = set(), [min(todo)]
        while stack:
            i = stack.pop()
            if i in todo:
                todo.remove(i)
                block.add(i)
                stack.extend(p[i] for p in rows)
        parts.append(block)
    return parts


def relative(rows):
    u, v, w = rows
    a, c = compose(v, inverse(u)), compose(w, inverse(u))
    parts = orbit_blocks([a, c])
    genus = (2 * len(parts) + len(u) - len(cycles(a)) - len(cycles(c))
             - len(cycles(compose(v, inverse(w))))) // 2
    return parts, genus


def selector(order, chunk_of, depth):
    k = len(order)
    pi = {i: order[(j + 1) % k] for j, i in enumerate(order)}
    off = {pi[i] for i in order
           if (chunk_of[i] - chunk_of[pi[i]] + (i == order[-1])) % depth}
    extra = {i: 2 * k + j for j, i in enumerate(sorted(off))}
    m = 2 * k + len(off)
    u, v, w = [list(range(m)) for _ in range(3)]
    for i in range(k):
        target = extra.get(pi[i], k + pi[i])
        u[i], u[target] = target, i
        v[i], v[k+i] = k+i, (i+1) % k
        w[i] = (i+1) % k
        if i in off:
            w[k+i], w[extra[i]] = extra[i], k+i
    assert relative((u, v, w))[1] == len(off)
    assert len(cycles(compose(w, inverse(u)))) == 1
    if len(off) < k:
        return 0
    moved = tuple(u[(i+1) % k] for i in range(k)) + tuple(u[k:])
    parts, genus = relative((moved, v, w))
    assert genus == len(parts)
    cut = list(range(m))
    missing = []
    for part in parts:
        i = min(set(range(k)) & part)
        other = extra[pi[i]]
        cut[i], cut[other] = other, i
        missing.append((i, other))
    final = compose(cut, moved)
    new_parts, genus = relative((final, v, w))
    assert new_parts == parts and genus == 0
    for i, other in missing:
        assert final[other] == other and final[(i-1) % k] == i
    return 1


def bank_table(x, y, z):
    k = len(x)
    m = k * 3
    u, v, w = [list(range(m)) for _ in range(3)]
    for i in range(k):
        e = 2*k + (i+1) % k
        if i:
            u[i], u[e] = e, i
        v[i], v[k+i] = k+i, i
        w[k+i], w[2*k+i] = 2*k+i, k+i
    q = tuple(x) + tuple(k+i for i in y) + tuple(2*k+i for i in z)
    words = [sum(1 << i for i in block) for row in (u, v, w) for block in cycles(compose(row, q))]
    return m - rank(words)


def main():
    rng = Random(1715)
    cut_checks = 0
    for k in range(3, 13):
        for depth in range(2, k + 1):
            numerical = [0, *reversed(range(1, k))]
            chunks = [numerical[i*k//depth:(i+1)*k//depth] for i in range(depth)]
            chunk_of = {j: i for i, chunk in enumerate(chunks) for j in chunk}
            for _ in range(16):
                pending = [chunk.copy() for chunk in chunks]
                order = [pending[0].pop(0)]
                while len(order) < k:
                    chunk = rng.choice([part for part in pending if part])
                    order.append(chunk.pop(0))
                cut_checks += selector(order, chunk_of, depth)
    count = 0
    for k in range(1, 7):
        rows = list(permutations(range(k)))
        identity = rows[0]
        triples = product(rows, repeat=3) if k <= 3 else (
            tuple(rng.choice(rows) for _ in range(3)) for _ in range(100))
        for x, y, z in triples:
            assert (bank_table(x, y, z) == 0) == (x == y == z == identity)
            count += 1
    assert cut_checks > 0
    print(f'Checked planar cuts on {cut_checks} all-shift selectors and {count} bank-rank tests.')


if __name__ == '__main__':
    main()
