"""Verify paired returns and projected rank tests for involutive cube shuffles.

Run python3 -B worklogs/verify_paired_cube_returns.py.
"""

from collections import Counter
from random import Random

from verify_twelve_slot_action import packets
from verify_two_block_five_returns import nullity, relations
from verify_uniform_eight_cycle import inv, mul, perm, transitive


def components(vertices, edges):
    adj = {i: [] for i in vertices}
    for a, b in edges:
        adj[a].append(b)
        adj[b].append(a)
    seen = {}
    bipartite = 0
    count = 0
    for v in adj:
        if v in seen:
            continue
        count += 1
        sides_ok = True
        todo = [v]
        seen[v] = 0
        for i in todo:
            for j in adj[i]:
                if j not in seen:
                    todo.append(j)
                    seen[j] = 1 - seen[i]
                elif seen[i] == seen[j]:
                    sides_ok = False
        bipartite += sides_ok
    return count, bipartite


def auxiliary(r, sigma, label):
    """Read each path from a missing colour. Remaining components are cycles."""
    n = len(r)
    blue = mul(inv(r), sigma, r)
    moves = [sigma, blue]
    slots = [tuple(range(n)), r]
    seen = set()
    paths = []
    cycles = []
    for first in range(2):
        for i in range(n):
            if i in seen or moves[first][i] != i:
                continue
            start = slots[first][i]
            w = []
            j, c = i, 1 - first
            while True:
                assert j not in seen
                seen.add(j)
                if moves[c][j] == j:
                    end = slots[c][j]
                    break
                w.append(label[slots[c][j]])
                j, c = moves[c][j], 1 - c
            paths.append((start, end, w))
    for i in range(n):
        if i in seen:
            continue
        j, c = i, 1
        w = []
        while j not in seen:
            seen.add(j)
            w.append(label[slots[c][j]])
            j, c = moves[c][j], 1 - c
        assert j == i and c == 1
        cycles.append(w)
    return paths, cycles


def reverse(w):
    return [(t, -x if t == 0 else x) for t, x in reversed(w)]


def canonical(w):
    return min(tuple(v[i:] + v[:i]) for v in (w, reverse(w)) for i in range(len(w)))


def projected_returns(rhat, u, sigma, label):
    """Keep signed moving edges and mark each fixed slot as its own symbol."""
    n = len(sigma)
    used = set()
    out = Counter()
    for i in range(2 * n):
        if i in used:
            continue
        j = i
        word = []
        while j not in used:
            used.add(j)
            site = rhat[j] % n
            word.append((1, site) if sigma[site] == site else (0, label[site]))
            j = u[rhat[j]]
        assert i == j
        out[canonical(word)] += 1
    return out


def elimination(words):
    basis = {}
    consistent = True
    for word in words:
        x = 0
        for i in word:
            x ^= 1 << (abs(i) - 1)
        total = sum(1 if i > 0 else -1 for i in word)
        assert total % 2 == 0
        rhs = (total // 2) % 2
        while x:
            key = x.bit_length()
            if key not in basis:
                basis[key] = x, rhs
                break
            vec, val = basis[key]
            x ^= vec
            rhs ^= val
        if x == 0 and rhs:
            consistent = False
    return len(basis), consistent


def check(sigma, stats):
    stats["inputs"] += 1
    n = len(sigma)
    k = n // 12
    assert sigma == inv(sigma)

    def double(r):
        return r + tuple(i + n for i in inv(r))

    u = tuple(i + n for i in sigma) + sigma
    fixed = {i for i in range(n) if sigma[i] == i}
    pairs = [(i, j) for i, j in enumerate(sigma) if i < j]
    label = {}
    for a, (i, j) in enumerate(pairs, 1):
        label[i], label[j] = a, -a

    h, bip = components(range(k), [(i // 12, j // 12) for i, j in pairs])
    e, f = packets(k)
    moves = double(e), double(f), u
    ok = h == 1 and (bool(fixed) or bip == 0)
    assert ok == transitive(*moves)
    words = []
    links = []
    bip_total = 0
    for r in (e, f):
        paths, cycles = auxiliary(r, sigma, label)
        expected = Counter()
        for s, t, w in paths:
            a = [(0, x) for x in w]
            expected[canonical([(1, s)] + a + [(1, t)] + reverse(a))] += 1
            links.append((s, t))
        assert len(paths) == len(fixed)
        for w in cycles:
            expected[canonical([(0, j) for j in w])] += 2
            words.append(w)
        assert projected_returns(double(r), u, sigma, label) == expected
        vertex = [min(i, r[i], r[r[i]]) for i in range(n)]
        bip_total += components(
            set(vertex), [(vertex[i], vertex[j]) for i, j in pairs]
        )[1]
    if not ok:
        return
    raw = relations(moves, [(1,), (2,), (1, 2), (3,), (1, 3), (2, 3)])
    full = nullity(moves, raw) == 0
    rank, lift = elimination(words)
    dim = len(pairs) - k + 1 - rank
    if fixed:
        small = bool(bip) and dim == 0 and components(fixed, links)[0] == 1
        kind = "fixed"
    else:
        small = dim == 1 and not lift
        if dim == 1 and lift:
            stats["parity lift rejects"] += 1
        if small:
            assert bip_total >= k
        kind = "free"
    stats[kind, "tested"] += 1
    stats[kind, "binary passes"] += full
    assert small == full


def main():
    stats = Counter()
    rng = Random(651)
    # Both have exactly one binary character downstairs. Only the
    # second survives the test upstairs.
    check(perm(12, (0, 1), (2, 4), (3, 9), (5, 10), (6, 8), (7, 11)), stats)
    assert stats["parity lift rejects"] == 1
    check(perm(12, (0, 4), (1, 6), (2, 8), (3, 10), (5, 11), (7, 9)), stats)
    assert stats["free", "binary passes"] == 1
    for k in (1, 2, 3, 5):
        n = 12 * k
        check(perm(n, *((12 * j, 12 * j + 13) for j in range(k - 1))), stats)
        for i in range(110):
            slots = rng.sample(range(n), n)
            m = n // 2 if i % 2 else rng.randrange(n // 2)
            check(perm(n, *zip(slots[:m], slots[m : 2 * m])), stats)
    print(dict(stats))


if __name__ == "__main__":
    main()
