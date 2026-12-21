"""Verify ordinary generators on actual flag returns using free reduction.

PYTHONPATH=/tmp/tetra-regina-runtime python3 -B worklogs/verify_packet_square_obstruction.py
"""

from collections import Counter, defaultdict
from random import Random

from verify_vertex_order_and_link_splits import Action, regina


def inv(word):
    return tuple(-a for a in reversed(word))


def mul(*words):
    result = []
    for word in words:
        for x in word:
            if result and x == -result[-1]:
                result.pop()
            else:
                result.append(x)
    return tuple(result)


def path(adjacency, start, target):
    paths = {start: ()}
    todo = [start]
    for v in todo:
        if v == target:
            return paths[v]
        for w, step in adjacency[v]:
            if w not in paths:
                paths[w] = paths[v] + (step,)
                todo.append(w)
    return None


class Labels:
    def __init__(self, action, rng):
        self.a = action
        self.rng = rng
        self.xgraph = defaultdict(lambda: defaultdict(list))
        self.tgraph = defaultdict(lambda: defaultdict(list))
        self.known = set()
        self.p = {}
        self.s = {}
        self.z = {}
        self.h = {}
        self.arc = {}
        for g, (t, u) in action.incident.items():
            letter = g + 1
            self.arc[letter] = (t, u)
            self.arc[-letter] = (u, t)
        for e in sorted(action.edges):
            ring = defaultdict(list)
            for g, (t, u) in action.incident.items():
                if e in action.fedge[g]:
                    ring[t].append((u, g + 1))
                    ring[u].append((t, -g - 1))
            t = rng.choice(sorted(ring))
            pos = t
            word = ()
            while (e, pos) not in self.p:
                self.p[e, pos] = word
                assert len(ring[pos]) == 2
                pos, letter = next(
                    (v, k) for v, k in ring[pos] if not word or word[-1] != -k
                )
                word = word + (letter,)
            assert pos == t and len(word) == len(ring)
        self.root = rng.choice(sorted(action.edges))
        self.base = next(t for (e, t), w in self.p.items() if e == self.root and not w)
        self.s[self.root] = ()
        ready = set()
        while len(self.s) < len(action.edges):
            choices = []
            for i, (_, a, b) in action.angles.items():
                if (a in self.s) != (b in self.s):
                    choices.append(i)
            i = rng.choice(choices)
            _, a, b = action.angles[i]
            if b in self.s:
                a, b = b, a
            t = rng.choice(action.across[i])
            self.s[b] = mul(self.s[a], self.p[a, t], inv(self.p[b, t]))
            ready.add((i, t))
        self.h = {(e, t): mul(self.s[e], p) for (e, t), p in self.p.items()}
        for (e, t), w in self.h.items():
            self.walk(w, self.base, t)
        for g, (t, u) in action.incident.items():
            for e in action.fedge[g]:
                self.z[e, g] = mul(self.h[e, t], (g + 1,), inv(self.h[e, u]))
                if self.z[e, g]:
                    raw = mul(inv(self.s[e]), self.z[e, g], self.s[e])
                    assert {abs(k) - 1 for k in raw} == {
                        f for f in action.faces if e in action.fedge[f]
                    }
                    assert len(raw) == len({abs(k) for k in raw})
        assert Counter(e for (e, g), w in self.z.items() if w) == Counter(action.edges)
        for i, t in ready:
            assert not self.read(i, t)
            self.install(i)
        assert len(ready) == len(action.edges) - 1

    def walk(self, word, start, target):
        v = start
        for k in word:
            a, b = self.arc[k]
            assert a == v
            v = b
        assert v == target

    def u(self, e, f, t):
        return mul(self.h[e, t], inv(self.h[f, t]))

    def read(self, i, t):
        _, e, f = self.a.angles[i]
        return self.u(e, f, t)

    def install(self, i):
        x, e, f = self.a.angles[i]
        g = self.a.face_of[i]
        t, u = self.a.incident[g]
        assert self.read(i, t) == mul(self.z[e, g], self.read(i, u), inv(self.z[f, g]))
        self.known.add(i)
        angle = self.read(i, t)
        self.xgraph[x][e].append((f, angle))
        self.xgraph[x][f].append((e, inv(angle)))
        for packet in (t, u):
            value = self.read(i, packet)
            self.tgraph[packet][e].append((f, value))
            self.tgraph[packet][f].append((e, inv(value)))

    def route(self, stats, extra):
        left = set(self.a.angles) - self.known
        delta = 0
        local = Counter()
        for i in sorted(left):
            if delta >= extra:
                break
            x, e, f = self.a.angles[i]
            if path(self.xgraph[x], e, f) is None:
                self.install(i)
                delta += 1
                left.remove(i)
        while left:
            order = sorted(left)
            self.rng.shuffle(order)
            for i in order:
                x, e, f = self.a.angles[i]
                arc = path(self.xgraph[x], e, f)
                if arc is not None:
                    t = self.a.across[i][0]
                    diff = mul(*arc, inv(self.read(i, t)))
                    raw = mul(inv(self.s[e]), diff, self.s[e])
                    assert all(x in self.a.at[abs(k) - 1] for k in raw)
                    local[x] += 1
                    break
                for packet in self.a.across[i]:
                    arc = path(self.tgraph[packet], e, f)
                    if arc is not None:
                        assert mul(*arc) == self.read(i, packet)
                        stats["packet"] += 1
                        break
                else:
                    continue
                break
            else:
                i = order[0]
                delta += 1
            self.install(i)
            left.remove(i)
        for x, num in local.items():
            nx = sum(
                any(x == self.a.angles[i][0] for i in self.a.local[t])
                for t in self.a.packets
            )
            assert num <= nx - 1
        assert sum(local.values()) <= 4 * self.a.n - len(self.a.vertices)
        stats["vertex"] += sum(local.values())
        stats["paid"] += delta
        assert len(self.a.edges) + sum(local.values()) <= 5 * self.a.n
        # Compare the actual word in the readings with the packet gauge, face by face.
        first = {t: self.rng.choice(es) for t, es in self.a.local_edges.items()}
        first[self.base] = self.root
        assert not self.h[self.root, self.base]
        for g, (t, u) in self.a.incident.items():
            for e in self.a.fedge[g]:
                left = path(self.tgraph[t], first[t], e)
                right = path(self.tgraph[u], e, first[u])
                combined = mul(*left, self.z[e, g], *right)
                assert combined == mul(
                    self.h[first[t], t], (g + 1,), inv(self.h[first[u], u])
                )
                stats["crossings"] += 1


def reflection_check(t):
    def mult(a, b):
        x, u = a
        y, v = b
        return tuple((i + u * j) % 3 for i, j in zip(x, y, strict=True)), u * v

    zero = (0,) * t
    a = zero, -1
    for i in range(t):
        e = tuple(int(j == i) for j in range(t))
        b = e, -1
        assert mult(mult(a, b), a) == mult(mult(b, a), b)
        assert mult(b, a) == (e, 1)
        assert mult(b, b) == mult(a, a) == (zero, 1)


def main():
    stats = Counter()
    rng = Random(72265)
    coarse = regina.Example3.threeSphere()
    coarse.subdivide()
    for tri in (regina.Example3.sphere(), regina.Example3.simplicialSphere(), coarse):
        action = Action(tri)
        for extra in (0, 1, 2, action.n):
            Labels(action, rng).route(stats, extra)
    for t in (1, 3, 17):
        reflection_check(t)
    assert all(stats[k] for k in ("crossings", "packet", "vertex", "paid"))
    print(dict(stats))


if __name__ == "__main__":
    main()
