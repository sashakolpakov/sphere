"""Replay the heavy-path extension in v4_sync.md. Run alongside verify_v4_sync.py."""

from collections import Counter
from random import Random

from verify_v4_mergers import chain
from verify_v4_paths import inv, mul
from verify_v4_sync import apply, distance, marker, orient, packet, plan, step, track


def union(state, other):
    p, h = (mul(x, y) for x, y in zip(state[:2], other[:2]))
    return p, h, mul(inv(p), h)


def words(slots, order):
    return [[i for i in order if x in slots[i]] for x in range(len(slots) + 1)]


class Advance(Exception):
    """A strict improvement of the witness potential."""


class Encoder:
    def __init__(self, slots, rng, stats):
        self.rng, self.stats = rng, stats
        self.n = n = len(slots) + 1
        self.eye = (tuple(range(n)),) * 3
        self.slots = slots
        self.plans = plan(slots, rng)
        self.excess = sum(len(a) - len(f) for a, _, f in self.plans) - n + 2
        assert self.excess >= 0

    def arrange(self, order):
        last, weights, self.light, self.heavy, self.sites = {}, {}, {}, {}, {}
        self.post, self.block, self.cross = {}, {}, {}
        state = self.eye
        potential = 0
        for i in order:
            s = self.slots[i]
            old, _, forest = self.plans[i]
            assert all(distance(state, s, *e) is not None for e in forest)
            kids = sorted({last[s[a]] for a in old}, key=weights.get, reverse=True)
            self.heavy[i] = kids[0] if kids else None
            self.light[i] = kids[1:]
            weights[i] = (1 << self.n) + (1 << i) + sum(weights[k] for k in kids)
            potential += sum(weights[k] for k in kids[1:])
            path = tuple(j for j in old if last[s[j]] == self.heavy[i])
            self.cross[i] = (path, [e for e in forest if e[0] in path])
            assert all(last[s[a]] == last[s[b]] for a, b in forest)
            self.sites[i] = set(s).union(*(self.sites[k] for k in kids))
            self.block[i] = [v for k in kids[1:] for v in self.post[k]] + [i]
            self.post[i] = (self.post[kids[0]] if kids else []) + self.block[i]
            last.update((x, i) for x in self.sites[i])
            state = apply(state, s)
        self.weights = weights
        self.root = order[-1]
        self.order = self.post[self.root]
        assert words(self.slots, self.order) == words(self.slots, range(self.n - 1))
        return potential

    def retry(self, e, f):
        old = self.order
        block = self.block[f]
        middle = old[old.index(e) : old.index(block[0])]
        assert middle
        a = {x for k in block for x in self.slots[k]}
        b = {x for k in middle for x in self.slots[k]}
        assert a.isdisjoint(b)
        j = old.index(e)
        new = old[:j] + block + middle + old[old.index(f) + 1 :]
        assert words(self.slots, new) == words(self.slots, old)
        raise Advance(new)

    def encode(self):
        order, potential = list(range(self.n - 1)), -1
        while True:
            increased = self.arrange(order)
            assert increased > potential
            potential = increased
            try:
                self.charge = 0
                tape, allocated, result, final = self.path(self.root)
                break
            except Advance as exc:
                order = exc.args[0]
                self.stats["improvements"] += 1
        assert final == self.eye
        assert words(self.slots, self.order) == words(self.slots, result)
        assert self.charge <= 2 * self.excess
        numbers = {x: i for i, x in enumerate(allocated)}
        return tape, [tuple(numbers[x] for x in self.slots[k]) for k in result]

    def path(self, root):
        path, v = [], root
        while v is not None:
            path.append(v)
            v = self.heavy[v]
        path.reverse()
        earlier, req = {}, {}
        for v in path:
            use = set(self.slots[v]).union(*(self.sites[u] for u in self.light[v]))
            req[v] = {earlier[x] for x in use if x in earlier}
            earlier.update((x, v) for x in use)
        waiting, done, stack = {}, set(), []
        tape, allocated, result = [], [], []
        state = self.eye
        while len(done) < len(path):
            if stack:
                choices = [v for v in waiting if waiting[v][0] == stack[-1]]
                if not choices:
                    tape.append(None)
                    stack.pop()
                    continue
                e = self.rng.choice(choices)
                _, pointer, _ = waiting.pop(e)
            else:
                assert not done
                e, pointer = path[0], None
            path_pos, _ = self.cross[e]
            old, _, forest = self.plans[e]
            s = self.slots[e]
            assert {j for j in range(4) if s[j] in allocated} == set(path_pos)
            tapes, sites = [], []
            for l in self.light[e]:
                t, a, w, end = self.path(l)
                assert not set(a).intersection(allocated)
                sites.append(a)
                tapes.append(t)
                allocated.extend(a)
                result.extend(w)
                state = union(state, end)
            first = pointer[0] if pointer else None
            starts, tree = orient(old, forest, first)
            addresses, children_used = [], set()
            for r in starts:
                if r == first:
                    continue
                c = next((j for j, a in enumerate(sites) if s[r] in a), None)
                if c is None or c in children_used:
                    self.charge += 1
                    addresses.append((r, None, allocated.index(s[r])))
                else:
                    children_used.add(c)
                    addresses.append((r, c, sites[c].index(s[r])))
            assert len(children_used) == len(sites)
            tree = [(i, j, distance(state, s, i, j)) for i, j in tree]
            assert all(u is not None for _, _, u in tree)
            tape.append((tapes, pointer, addresses, tree))
            allocated.extend(x for x in s if x not in allocated)
            result.append(e)
            done.add(e)
            stack.append(e)
            pre = state
            state = apply(state, s)
            for f in path:
                if f in done or not req[f] <= done:
                    continue
                p, ff = self.cross[f]
                y = self.slots[f]
                if any(distance(state, y, *a) is None for a in ff):
                    assert f not in waiting
                    continue
                if f in waiting:
                    _, code, edge = waiting[f]
                    if edge is None or abs(code[-1]) <= abs(distance(state, y, *edge)):
                        continue
                    self.stats["replaced"] += 1
                elif set(s).intersection(y[j] for j in p):
                    j = next(j for j in p if y[j] in s)
                    waiting[f] = e, (j, 0, s.index(y[j]), 0), None
                    continue
                elif any(distance(pre, y, *a) is None for a in ff):
                    edge = next(a for a in ff if distance(pre, y, *a) is None)
                    self.stats["arc"] += 1
                else:
                    c, j = next(
                        (c, j) for c, a in enumerate(sites) for j in p if y[j] in a
                    )
                    if len(p) - len(ff) > 1:
                        self.charge += 1
                        self.stats["excess"] += 1
                    else:
                        assert all(y[q] in sites[c] for q in p)
                        h = self.weights[self.heavy[e]]
                        l = self.weights[self.light[e][c]]
                        m = max((self.weights[x] for x in self.light[f]), default=0)
                        assert h > l
                        if m < h:
                            self.retry(e, f)
                        self.stats["paid"] += 1
                    waiting[f] = e, (j, None, c, sites[c].index(y[j])), None
                    continue
                t, j, a, u = marker(state, s, y, *edge)
                waiting[f] = e, (j, a, t, u), edge
        return tape, allocated, result, state


def decode(n, tape, start=0):
    state = (tuple(range(n)),) * 3
    result, stack = [], []
    end = start
    for record in tape:
        if record is None:
            stack.pop()
            continue
        tapes, pointer, addresses, tree = record
        names, starts = {}, []
        for t in tapes:
            starts.append(end)
            end, w, g = decode(n, t, end)
            result.extend(w)
            state = union(state, g)
        if pointer is not None:
            j, a, t, u = pointer
            s, old_starts, post = stack[-1]
            names[j] = old_starts[t] + u if a is None else step(post[a], s[t], u)
        for j, c, u in addresses:
            names[j] = (start if c is None else starts[c]) + u
        for i, j, u in tree:
            names[j] = step(state[track(i, j)], names[i], u)
        for j in range(4):
            if j not in names:
                names[j] = end
                end += 1
        s = tuple(names[i] for i in range(4))
        result.append(s)
        state = apply(state, s)
        stack.append((s, starts, state))
    return end, result, state


def test():
    stats = Counter()
    rng = Random(193)
    for length in (1, 2, 4, 7):
        for _ in range(40):
            r = chain(length, rng)
            i = rng.randrange(len(r))
            slots = list(map(packet, r[i:] + r[:i]))
            for _ in range(3):
                e = Encoder(slots, rng, stats)
                tape, expected = e.encode()
                n, out, state = decode(e.n, tape)
                assert n == e.n and out == expected and state == e.eye
                stats["cases"] += 1
    print("Heavy paths, witness improvements and replay", dict(stats))


if __name__ == "__main__":
    test()
