"""Run python3 -B worklogs/verify_mixed_radial_list_cuts.py."""

from collections import defaultdict
from itertools import pairwise
from random import Random

from verify_gap_tree_coset_intervals import build, random_tree
from verify_positive_three_letter_return import inv, mul, orbits


def reverse(word):
    return [-i for i in reversed(word)]


class Lists:
    def __init__(self, k):
        self.k = k
        self.rows = []  # Q = query strand, B = base or loose, D = definition
        self.orders = {}
        self.names = {}

    def word(self, ports):
        return [self.names[abs(i)] * (1 if i > 0 else -1) for i in ports]

    def define(self, pairs, backwards=False):
        """Contract one or several copies of the same pair of signed letters."""
        z = max(self.orders) + 1
        rhs = []
        first = max(self.names) + 1
        self.orders[z] = [first]
        self.names[first] = z
        for offset, (j, start) in enumerate(pairs, 1):
            role, w = self.rows[j]
            p = w[start:] + w[:start]
            if offset == 1:
                rhs = p[:2]
            else:
                assert self.word(rhs) == self.word(p[:2])
                for v in p[:2]:
                    self.orders[self.names.pop(abs(v))].remove(abs(v))
            self.names[first + offset] = z
            self.orders[z].append(first + offset)
            sign = -1 if backwards else 1
            self.rows[j] = (role, [sign * (first + offset)] + p[2:])
        if backwards:
            rhs = reverse(rhs)
            self.orders[z].reverse()
        self.rows.append(("D", [-first] + rhs))

    def repeated(self):
        candidates = defaultdict(list)
        for j, (role, w) in enumerate(self.rows):
            if role == "D" or len(w) < 2:
                continue
            for pos, (a, b) in enumerate(pairwise(w + w[:1])):
                x, y = self.word([a, b])
                if x != y and min(x, y) > 0:
                    candidates[x, y].append((j, pos, a, b))
        for (x, y), group in candidates.items():
            for j, pos, a, b in group:
                for i, start, c, d in group:
                    if i == j:
                        continue
                    if all(
                        order[(order.index(u) + 1) % len(order)] == v
                        for order, u, v in [
                            (self.orders[x], a, c),
                            (self.orders[y], b, d),
                        ]
                    ):
                        self.define([(j, pos), (i, start)])
                        return True
        return False


def radial(intervals):
    r, p, positions, _ = build(intervals)
    k = len(intervals)
    n = len(r)
    d, L = mul(r, p), mul(r, p, r, inv(p))
    rev = inv(d)
    row = {v: j for (j, t), v in positions.items()}
    z = Lists(k)
    # The right pole orders are reversed to use signed opposite rotations.
    for seq in orbits(r):
        j = row[seq[0]]
        a, b = (j, k + j) if j % 2 else (k + j, j)
        z.orders[a] = [4 * v + 4 for v in seq]
        z.orders[b] = [4 * v + 2 for v in reversed(seq)]
    for h, face in enumerate(orbits(inv(L))):
        if len(face) > 1:
            z.orders[2 * k + h + 1] = [
                u for v in face for u in (4 * v + 1, 4 * rev[v] + 3)
            ]
    for i in range(n):
        if L[i] == i:
            continue
        run = [i]
        while L[d[run[-1]]] == d[run[-1]]:
            run.append(d[run[-1]])
        left = [4 * v + (2 if j % 2 == 0 else 4) for j, v in enumerate(run)]
        right = [4 * v + (4 if j % 2 == 0 else 2) for j, v in enumerate(run)]
        f = (1 if len(run) % 2 else -1) * (4 * run[-1] + 3)
        z.rows.append(("B", [4 * i + 1] + left + [f] + reverse(right)))
    before, after, num = {}, {}, 4 * n
    for seq in orbits(p):
        w = []
        if len(seq) % 2:
            num += 1
            before[4 * seq[0] + 1] = num
            w.append(-num)
        for t, i in enumerate(seq):
            num += 1
            if (t + len(seq)) % 2:
                after[4 * i + 4] = num
            else:
                before[4 * i + 2] = num
            w.append(num)
        z.rows.append(("Q", w))
    for x, order in z.orders.items():
        z.orders[x] = [a for u in order for a in (before.get(u), u, after.get(u)) if a]
        for a in z.orders[x]:
            z.names[a] = x
    return z


def trim(z):
    """Construct the linear size split using full expansions as a test oracle."""
    k = z.k
    out = Lists(k)
    meaning = {x: [x] for x in z.orders}
    for role, w in z.rows:
        if role == "D":
            meaning[z.names[-w[0]]] = [
                v
                for i in z.word(w[1:])
                for v in (meaning[i] if i > 0 else reverse(meaning[-i]))
            ]

    def join(a, b):
        return (
            abs(a) <= 2 * k
            and abs(b) <= 2 * k
            and (abs(a) - 1) // k == (abs(b) - 1) // k
            and a * b > 0
            and b == a + 1
        )

    def split(x):
        w = meaning[x]
        if all(abs(i) <= 2 * k for i in w) and all(join(a, b) for a, b in pairwise(w)):
            return [x]
        return (
            ([x] if abs(w[0]) <= 2 * k else [])
            + [0]
            + ([x + shift] if abs(w[-1]) <= 2 * k else [])
        )

    shift = max(z.orders)
    size = max(z.names)
    for x, order in z.orders.items():
        for y in split(x):
            if y:
                out.orders[y] = [i + (size if x != y else 0) for i in order]
                for a in out.orders[y]:
                    out.names[a] = y

    def linear(w):
        path = []
        last = None
        for port, x in zip(w, z.word(w), strict=True):
            inside = meaning[abs(x)]
            if x < 0:
                inside = reverse(inside)
            if last is not None and not join(last, inside[0]):
                path.append(0)
            parts = [
                abs(port) + (size if q > shift else 0) if q else 0
                for q in split(abs(x))
            ]
            path.extend(parts if port > 0 else reverse(parts))
            last = inside[-1]
        return path

    def fragments(path):
        result = [[]]
        for a in path:
            if a:
                result[-1].append(a)
            else:
                result.append([])
        return result

    for role, w in z.rows:
        if role == "D":
            x = z.names[-w[0]]
            frags = fragments(linear(w[1:]))
            if frags[0]:
                out.rows.append(("D", [w[0]] + frags[0]))
            if len(frags) > 1 and frags[-1]:
                assert split(x)[-1] == x + shift
                out.rows.append(("D", [w[0] - size] + frags[-1]))
            out.rows.extend(("B", f) for f in frags[1:-1] if f)
        else:
            path = linear(w)
            expanded = [
                v
                for i in z.word(w)
                for v in (meaning[i] if i > 0 else reverse(meaning[-i]))
            ]
            if not join(expanded[-1], expanded[0]):
                path.append(0)
            cut = path.index(0)
            fs = [f for f in fragments(path[cut + 1 :] + path[:cut]) if f]
            if role == "Q":
                assert len(fs) == 1
            out.rows.extend((role, f) for f in fs)
    assert len(out.names) <= 2 * len(z.names)
    return out


def check_map(z, cut):
    rho, turn, legs = {}, {}, set()
    for order in z.orders.values():
        for a, b in zip(order, order[1:] + order[:1], strict=True):
            rho[a] = b
            rho[-b] = -a
    for role, word in z.rows:
        if cut and role != "D":
            legs.update((word[0], -word[-1]))
            pairs = pairwise(word)
        else:
            pairs = pairwise(word + word[:1])
        for a, b in pairs:
            turn[-a] = b
            turn[b] = -a
    assert set(rho) == set(turn) | legs
    assert len(rho) == 2 * sum(len(w) for _, w in z.rows)
    comp = {}
    count = 0
    for i in rho:
        if i not in comp:
            queue = [i]
            comp[i] = count
            for j in queue:
                for a in (rho[j], turn.get(j, j)):
                    if a not in comp:
                        comp[a] = count
                        queue.append(a)
            count += 1
    seen, faces = set(), 0
    for i in rho:
        if i not in seen:
            faces += 1
            while i not in seen:
                seen.add(i)
                i = rho[turn.get(i, i)]
    assert 2 * len(z.orders) - len(turn) // 2 + faces == 2 * count
    if not cut:
        return

    parent = list(range(count))

    def root(a):
        while a != parent[a]:
            a = parent[a]
        return a

    known = set()
    for x, order in z.orders.items():
        if x <= 2 * z.k:
            known.add(x)
            u, v = root(comp[order[0]]), root(comp[-order[0]])
            assert u != v
            parent[u] = v
    assert len(known) == 2 * z.k
    for order in z.orders.values():
        assert root(comp[order[0]]) == root(comp[-order[0]])
    # Check the deferred scan with only the old letter pairings supplied.
    pending = {-w[0] for role, w in z.rows if role == "D"}
    stops = {-i for i in pending}
    while pending:
        before = len(pending)
        for start in list(pending):
            a = turn[start]
            while a not in stops and z.names[abs(a)] in known:
                a = turn[-a]
            if a in stops:
                assert a == -start
                known.add(z.names[start])
                pending.remove(start)
        assert len(pending) < before
    assert known == set(z.orders)


def read(z, c, intervals):
    # Simulate the marked product visits in expanded occurrence order.
    owner = {}
    words = {}
    outputs = {z.names[-w[0]]: -w[0] for role, w in z.rows if role == "D"}
    for i, (role, w) in enumerate(z.rows):
        if role == "Q":
            words[i] = w
        for v in w:
            owner[abs(v)] = (i, v, role)

    def leaves(port):
        i, v, role = owner[port]
        if role == "Q":
            return [i]
        if role == "B":
            return []
        output = -z.rows[i][1][0]
        order = z.orders[z.names[output]]
        a = order.index(output)
        uses = order[a + 1 :] + order[:a]
        if v < 0:
            uses.reverse()
        return [t for u in uses for t in leaves(u)]

    def expand(w):
        result = []
        for v in w:
            name = z.names[abs(v)]
            if name <= 2 * z.k:
                result.append(name if v > 0 else -name)
            else:
                i = owner[outputs[name]][0]
                inside = expand(z.rows[i][1][1:])
                result.extend(inside if v > 0 else reverse(inside))
        return result

    rows = {}
    for i, w in words.items():
        values = expand(w)
        path = [(a - 1) % z.k + 1 for a in values]
        assert path == list(range(path[0], path[-1] + 1))
        a = c - path.index(c)
        rows[i] = (values[0] > z.k, (a, a + len(path) - 1))
    assert sorted(u for _, u in rows.values()) == sorted(intervals)
    seen = set()
    for name in (c, c + z.k):
        order = [t for port in z.orders[name] for t in leaves(port)]
        assert len(order) == len(set(order))
        seen.update(order)
        indices = [intervals.index(rows[i][1]) for i in order]
        if indices:
            a = indices.index(min(indices))
            indices = indices[a:] + indices[:a]
            assert indices == sorted(indices) or indices[1:] == sorted(
                indices[1:], reverse=True
            )
    assert seen == set(words)


def check(intervals, c, rng):
    z = radial(intervals)
    check_map(z, False)
    shared = sum(z.repeated() for _ in range(3))
    check_map(z, False)
    for j in range(len(z.rows)):
        if z.rows[j][0] == "D":
            continue
        # Start across the cyclic seam, then grow a mixed helper in either direction.
        for step in range(4):
            w = z.rows[j][1]
            if len(w) < 2:
                break
            start = len(w) - 1 if step == 0 or rng.randrange(2) else 0
            z.define([(j, start)], backwards=bool(rng.randrange(2)))
    check_map(z, False)
    short = trim(z)
    check_map(short, True)
    read(short, c, intervals)
    return shared


def main():
    rng = Random(99137)
    shared = 0
    for k in [6, 8, 12, 15, 21]:
        c = k // 2
        double = [(1, j) for j in range(c, k + 1)] + [(j, k) for j in range(2, c + 1)]
        for _ in range(3):
            rng.shuffle(double)
            shared += check(double, c, rng)
            shared += check(random_tree(k, c, rng), c, rng)
    assert shared
    print("Mixed radial cuts, forest pairing scans and chronology verified.")


if __name__ == "__main__":
    main()
