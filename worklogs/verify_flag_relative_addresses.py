"""Check relative-address replay on packet records in the flag mother.

PYTHONPATH=/tmp/tetra-regina-runtime python3 -B worklogs/verify_flag_relative_addresses.py
"""

from collections import Counter, defaultdict
from itertools import groupby
from random import Random

from verify_cross_label_components import Forest
from verify_visible_component_pins import flag_matchings, inverse, regina

RNG = Random(486751)
STATS = Counter()


def orbits(*generators):
    remaining = set(range(len(generators[0])))
    while remaining:
        todo = [remaining.pop()]
        for i in todo:
            for p in generators:
                if p[i] in remaining:
                    remaining.remove(p[i])
                    todo.append(p[i])
        yield tuple(todo)


def raw(tri):
    n = 12 * tri.size()
    matchings = (tuple(range(n)), *flag_matchings(tri))
    s = tuple(tuple(n + y for y in p) + tuple(inverse(p)) for p in matchings)
    z, a, b, c = s
    for i, gi in enumerate(s):
        assert all(gi[x] != x == gi[gi[x]] for x in range(2 * n))
        for gj in s[i + 2 :]:
            assert all(gi[gj[x]] == gj[gi[x]] for x in range(2 * n))
    assert len(list(orbits(a, b, c))) == 1
    assert [len(list(orbits(*p))) for p in ((a, b), (a, c), (b, c))] == [
        4 * tri.size(),
        6 * tri.size(),
        2 * tri.size() + 2,
    ]
    assert all(len(p) == 24 for p in orbits(z, a, b))
    return s


def packet_tree(s):
    z, a, b, c = s
    packet = {x: i for i, p in enumerate(orbits(z, a, b)) for x in p}
    uf = Forest(set(packet.values()))
    faces = list(orbits(z, a, c))
    RNG.shuffle(faces)
    tree = {}
    for face in faces:
        x = face[0]
        if uf.join(packet[x], packet[c[x]]):
            tree.update((y, c[y]) for y in face)
    assert uf.count == 1
    return tree


def reference(s, tree):
    """Independent closure by the actual oriented-end and paired-face orbits."""
    z, a, b, c = s
    uf = Forest(range(len(z)))
    for p in (a, b):
        for x, y in enumerate(p):
            uf.join(x, y)
    for x, y in tree.items():
        uf.join(x, y)
    assert uf.count == len(z) // 24 + 3
    ends = list(orbits(b, c))
    faces = list(orbits(z, a, c))
    while True:
        before = uf.count
        for face in faces:
            if any(uf.root(x) == uf.root(c[x]) for x in face):
                for x in face:
                    uf.join(x, c[x])
        for end in ends:
            groups = defaultdict(list)
            for x in end:
                groups[uf.root(x)].append(z[x])
            for group in groups.values():
                for y in group[1:]:
                    uf.join(group[0], y)
        if before == uf.count:
            return uf


def differences(s, addr):
    """Only numbers go to the receiver. The target names stay with the checker."""
    _, a, b, c = s
    m = max(map(len, orbits(b, c)))
    words = {(1,): a}
    for first in (2, 3):
        walk = tuple(range(len(a)))
        word = ()
        for j in range(m):
            i = first if j % 2 == 0 else 5 - first
            word += (i,)
            walk = tuple(s[i][x] for x in walk)
            words[word] = walk
    delta = {
        w: tuple(addr[y] - addr[x] for x, y in enumerate(p)) for w, p in words.items()
    }
    for w, row in delta.items():
        for x, d in enumerate(row):
            at = x
            total = 0
            for i in w:
                total += delta[i,][at]
                at = s[i][at]
            assert total == d
    return delta, words


class Relative:
    def __init__(self, n):
        self.root = list(range(n))
        self.val = [0] * n
        self.by_value = {i: {0: i} for i in range(n)}

    def query(self, x, difference):
        return self.by_value[self.root[x]].get(self.val[x] + difference)

    def link(self, x, y, difference):
        u, v = self.root[x], self.root[y]
        if u == v:
            assert self.query(x, difference) == y
            return False
        shift = self.val[x] + difference - self.val[y]
        for offset, t in self.by_value.pop(v).items():
            assert offset + shift not in self.by_value[u]
            self.root[t] = u
            self.val[t] = offset + shift
            self.by_value[u][offset + shift] = t
        return True


def replay(z, a, b, tree, delta):
    """Use just the known packet-side arrows and the differences."""
    state = Relative(len(z))
    for i, p in ((1, a), (2, b)):
        for x, y in enumerate(p):
            state.link(x, y, delta[i,][x])
    for x, y in tree.items():
        state.link(x, y, delta[3,][x])
    events = [(x, w) for w in delta if w[0] != 1 for x in range(len(z))]
    rng = RNG
    while events:
        rng.shuffle(events)
        wait = []
        before = len(state.by_value)
        for x, w in events:
            y = state.query(x, delta[w][x])
            if y is None:
                wait.append((x, w))
                continue
            if w == (3,):
                known = {x: y}
                todo = [x]
                for h in todo:
                    j = known[h]
                    if state.link(h, j, delta[w][h]):
                        STATS["face joins"] += 1
                    for p in (z, a):
                        if p[h] not in known:
                            known[p[h]] = p[j]
                            todo.append(p[h])
                assert len(known) == 6
            if state.link(z[x], z[y], delta[w][z[x]]):
                STATS["directed joins"] += 1
                STATS["long joins"] += len(w) > 1
        if before == len(state.by_value):
            break
        events = wait
        STATS["strict scans"] += 1
    return state


def finish(state, delta, origins):
    addr = [origins[r] + d for r, d in zip(state.root, state.val)]
    inv = {a: i for i, a in enumerate(addr)}
    assert len(inv) == len(addr)
    return tuple(inv[a + d] for a, d in zip(addr, delta[3,]))


def check(tri):
    s = raw(tri)
    n = len(s[0])
    for _ in range(4):
        # Arbitrary injective addresses suffice for decoding correctness.
        # The separator lemma is needed only for the asymptotic bit count.
        addr = RNG.sample(range(1, n + 1), n)
        tree = packet_tree(s)
        uf = reference(s, tree)
        delta, words = differences(s, addr)
        state = replay(*s[:3], tree, delta)
        assert len(state.by_value) == uf.count
        for _, block in groupby(sorted(range(n), key=uf.root), key=uf.root):
            assert len({state.root[x] for x in block}) == 1
        for w, p in words.items():
            for x, y in enumerate(p):
                expected = y if uf.root(x) == uf.root(y) else None
                assert state.query(x, delta[w][x]) == expected
                STATS["waiting lookups" if expected is None else "hits"] += 1
        origins = {r: addr[r] for r in state.by_value}
        assert finish(state, delta, origins) == s[3]
        STATS["several roots" if uf.count > 1 else "one root"] += 1


if __name__ == "__main__":
    for example in (
        regina.Example3.threeSphere(),
        regina.Example3.bingsHouse(),
        regina.Example3.poincare(),
        regina.Example3.lens(11, 4),
        regina.Triangulation3.fromIsoSig("hLLMMkbdedffggabafhjmg"),
    ):
        check(example)
    print(dict(STATS))
    assert all(
        STATS[name]
        for name in ("face joins", "long joins", "one root", "several roots")
    )
