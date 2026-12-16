"""Check the prescribed base and the expanded firing/erasure permutations."""

from itertools import combinations, permutations

from verify_adaptive_cycle_certificates import (
    check_trivial_presentation, compose, diamond, join_prefix, length, swap,
)
from verify_batched_rotation_faces import UnionFind
from verify_clock_cycle_substitution import cycles, inverse, transitive


def base_arms(circle, midpoint):
    m = len(circle)
    identity = list(range(m))
    displacement = compose(inverse(circle), midpoint)
    suffix = join_prefix(circle, displacement, identity)[::-1]
    left = [identity]
    right = [identity]
    while left[-1] != suffix[0]:
        start = left[-1]
        t, u, alpha = diamond(compose(circle, start), compose(inverse(start), suffix[0]))
        end = compose(start, alpha)
        left.extend([compose(start, t), end])
        right.extend([compose(start, u), end])
    left.extend(suffix[1:])
    right.extend(suffix[1:])
    left = [compose(circle, v) for v in left]
    right = [compose(circle, v) for v in right]
    components = UnionFind(m)
    for i, j in enumerate(displacement):
        components.join(i, j)
    pre = left[::-1]
    for i, j in enumerate(circle):
        if components.join(i, j):
            pre.extend([compose(circle, swap(m, i, j)), circle])
    return pre, right


def from_cycles(words, size):
    table = [-1] * size
    for word in words:
        for i, j in zip(word, word[1:] + word[:1]):
            assert table[i] == -1
            table[i] = j
    assert sorted(table) == list(range(size))
    return table


def expand(table, blocks):
    return from_cycles(
        [[name for i in c for name in blocks[i]] for c in cycles(table)],
        sum(map(len, blocks)),
    )


def split_pairs(table, pairs, keep):
    """Split pairs off an expanded base bigon, keeping its last pair intact."""
    path = [table]
    for group in pairs:
        for a, b in group:
            current = path[-1]
            if current[b] == a:
                a, b = b, a
            assert current[a] == b
            predecessor = inverse(current)[a]
            assert predecessor != b
            path.append(compose(current, swap(len(current), predecessor, b)))
    assert {tuple(sorted(c)) for c in cycles(path[-1])} == keep
    return path


def check_planar(rows):
    cells = [i for layer in rows for c in layer for i in c]
    by_name = {}
    words = []
    offset = 0
    for layer in rows:
        for c in layer:
            if not c:
                continue
            words.append(list(range(offset, offset + len(c))))
            for i in range(offset, offset + len(c)):
                by_name.setdefault(cells[i], []).append(i)
            offset += len(c)
    r = from_cycles(by_name.values(), offset)
    f = from_cycles(words, offset)
    s = compose(inverse(f), compose(r, f))
    uf = UnionFind(offset)
    for perm in (r, s):
        for i, j in enumerate(perm):
            uf.join(i, j)
    comp = len({uf.root(i) for i in range(offset)})
    assert len(cycles(r)) + len(cycles(s)) + len(cycles(compose(inverse(r), s))) == offset + 2 * comp


def check_expansion(circle, midpoint, channels, firing_order):
    pre, post = base_arms(circle, midpoint)
    m = len(circle)
    old = [[i] for i in range(m)]
    new = [[i] for i in range(m)]
    all_pairs = {tuple(sorted(c)) for c in cycles(midpoint)}
    pre_splits = []
    post_splits = []
    fresh = {}
    index = m
    for x, target in channels:
        pair_list = []
        for _ in range(firing_order.count(x)):
            pair_list.append((index, index + 1))
            all_pairs.add((index, index + 1))
            index += 2
        fresh[x] = pair_list
        old[x] += [i for pair in pair_list for i in pair]
        source = x
        for a, b in pair_list:
            new[target] = [a, source] + new[target]
            source = b
        new[x] = [source]
        pre_splits.append(pair_list)
        post_splits.append(pair_list)
    expanded_pre = [expand(state, old) for state in pre]
    expanded_post = [expand(state, new) for state in post]
    unpack_pre = split_pairs(expanded_pre[0], pre_splits, all_pairs)
    unpack_post = split_pairs(expanded_post[-1], post_splits, all_pairs)
    assert unpack_pre[-1] == unpack_post[-1]
    refined = unpack_pre[-1]
    working = [block.copy() for block in old]
    gate_snapshots = [expanded_pre[-1]]
    gate_words = []
    for source in firing_order:
        target = dict(channels)[source]
        u, a = working[source][:2]
        full = gate_snapshots[-1]
        split = compose(full, swap(index, inverse(full)[u], a))
        assert split[u] == a and split[a] == u
        working[source] = working[source][2:]
        working[target] = [a, u] + working[target]
        joined = expand(circle, working)
        assert length(compose(inverse(split), joined)) == 1
        gate_snapshots.extend([split, joined])
        gate_words.append([[u, a]])
    assert working == new
    schedule = unpack_pre[::-1] + expanded_pre[1:] + gate_snapshots[1:] + expanded_post[1:] + unpack_post[1:]
    switches = [compose(inverse(a), b) for a, b in zip(schedule, schedule[1:])]
    assert schedule[0] == schedule[-1] and sum(map(length, switches)) == 2*(index - 1)
    assert all(length(s) <= 1 for s in switches) and transitive(switches)

    erased_pre = {i for group in fresh.values() for pair in group for i in pair}
    erased_post = {i for group in fresh.values() for pair in group[:-1] for i in pair}
    before = [cycles(p) for p in expanded_pre]
    after = [cycles(p) for p in expanded_post]
    words = [cycles(refined)] + before + gate_words + after
    check_planar(words)
    for targets, indices, mask in ((before, range(len(before) - 1), erased_pre),
                                    (after, range(1, len(after)), erased_post)):
        for h in indices:
            for row in targets[h]:
                row[:] = [i for i in row if i not in mask]
    check_planar(words)
    check_trivial_presentation(index, [c for layer in words for c in layer])


if __name__ == "__main__":
    bases = expansions = 0
    for m in (3, 4, 5):
        circle = list(range(1, m)) + [0]
        for x in permutations(range(m)):
            pre, post = base_arms(circle, list(x))
            path = pre + post[1:]
            switches = [compose(inverse(a), b) for a, b in zip(path, path[1:])]
            assert transitive(switches) and sum(map(length, switches)) == 2*(m-1)
            check_trivial_presentation(m, [c for state in path for c in cycles(state)])
            bases += 1
    circle = [1, 2, 3, 4, 0]
    for other in combinations(range(1, 5), 2):
        remaining = [i for i in range(1, 5) if i not in other]
        channels = [(0, remaining[0]), other]
        midpoint = list(range(5))
        for a, b in channels:
            midpoint[a], midpoint[b] = b, a
        s, t = (c[0] for c in channels)
        for order in set(permutations([s, s, s, t, t])):
            check_expansion(circle, midpoint, channels, order)
            expansions += 1
    print(f"Verified {bases} prescribed bases and {expansions} firing orders after native erasure.")
