"""Check the path insertion and the four-type signed presentation."""

from collections import defaultdict
from itertools import combinations
from random import Random


def cycles(p):
    unseen = set(p)
    out = []
    while unseen:
        i = min(unseen)
        seq = []
        while i in unseen:
            unseen.remove(i)
            seq.append(i)
            i = p[i]
        assert i == seq[0]
        out.append(seq)
    return out


def start(n):
    s = {0: 0}
    for j in range(n):
        a = 6 * j
        for x, y in [(1, 2), (3, 5), (4, -6)]:
            u = a + x
            v = a + y if y > 0 else -a + y
            s[u], s[v], s[-u], s[-v] = v, -u, -v, u
    return s


def path(s):
    m = len(s) // 2
    graph = defaultdict(list)
    for i in range(m):
        for a, b in [(i, -i - 1), (s[i], s[-i - 1])]:
            graph[a].append(b)
            graph[b].append(a)
    order = [m]
    seen = {m}
    while order[-1] != s[m]:
        nxt = [u for u in graph[order[-1]] if u not in seen]
        if not nxt:
            return []
        assert len(nxt) == 1
        order.append(nxt[0])
        seen.add(nxt[0])
    return order if len(seen) == len(s) else []


def check_commutator(s):
    d = len(s)
    assert all(s[s[i]] == -i for i in s)
    sigma = {i % d: j % d for i, j in s.items()}
    inv = {j: i for i, j in sigma.items()}
    comm = {i: (sigma[(inv[i] + 1) % d] - 1) % d for i in range(d)}
    assert (len(cycles(comm)) == 1) == bool(path(s))


def insert(s, i, j, bit):
    assert i < j

    def move(k):
        return (1 if k > 0 else -1) * (abs(k) + (abs(k) > i) + (abs(k) > j))

    u, v = i + 1, (j + 2) * bit
    t = {move(x): move(y) for x, y in s.items()}
    t[u], t[v], t[-u], t[-v] = v, -u, -v, u
    return t


def gaps(s):
    order = path(s)
    assert order
    color = {i: k % 2 for k, i in enumerate(order)}
    return [color[i] ^ color[s[i]] for i in range(len(s) // 2)]


def check_insertions(s):
    bits = gaps(s)
    count = 0
    for i, j in combinations(range(len(bits)), 2):
        if bits[i] == bits[j]:
            continue
        count += 1
        new = [insert(s, i, j, sign) for sign in (-1, 1)]
        for t in new:
            check_commutator(t)
        assert any(path(t) for t in new)
    return count


def build(n, random):
    s = start(n)
    for a in range(n // 4):
        bits = gaps(s)
        assert 2 * min(bits.count(0), bits.count(1)) >= n - 1 - 2 * a
        i, j = sorted(
            random.choice([i for i, b in enumerate(bits) if b == bit]) for bit in (0, 1)
        )
        for sign in (-1, 1):
            t = insert(s, i, j, sign)
            if path(t):
                s = t
                break
        else:
            raise AssertionError
    check_commutator(s)
    return s


def packet(s):
    d = len(s)
    m = 4 * d
    indices = range(2 * d)
    sigma = [s[i if 2 * i < d else i - d] % d for i in range(d)]

    def match(f):
        return {**{i: d + f[i] for i in range(d)}, **{d + f[i]: i for i in range(d)}}

    alpha, beta, pi = map(match, (range(d), [(i + 1) % d for i in range(d)], sigma))
    p, h, j = {}, {}, {}
    for i in indices:
        a, b = i, i + 2 * d
        p[a], p[b] = b, pi[i]
        h[a], h[b] = alpha[i], 2 * d + beta[i]
        j[a], j[b] = pi[i], b
    inv = {p[j[i]]: i for i in p}
    x = {i: inv[h[i]] for i in p}
    assert len(cycles(j)) == 3 * d
    assert len(cycles(x)) == d + 1
    assert len(cycles({i: j[x[i]] for i in p})) == 1
    t = {i: p[j[p[i]]] for i in p}
    assert all(len(c) % 2 == 0 for c in cycles(p) + cycles(h))

    # Reconstruct actual signed words and their occurrence types.
    # Prefix letters are 1-based, y letters start after all x letters.
    words = [[(i + 1, 2), (-m - i - 1, 2)] for i in p]
    words += [[(i + 1, 0) for i in c] for c in cycles(p)]
    words += [[(m + i + 1, 0) for i in c] for c in cycles(h)]
    words += [
        [a for i in c for a in ((i + 1, 1), (m + p[i] + 1, 1))] for c in cycles(t)
    ]
    assert sum(map(len, words)) == 6 * m and all(len(w) % 2 == 0 for w in words)
    check_turns(m, words)

    # Use the H and fixed T relations as inverse-letter identifications.
    graph = defaultdict(list)
    for c in cycles(h):
        i, j = c
        graph[i].append(j)
        graph[j].append(i)
    for c in cycles(t):
        if len(c) == 1:
            i = c[0]
            graph[i].append(p[i])
            graph[p[i]].append(i)
    assignments = {}
    rank = 0
    for i in p:
        if i in assignments:
            continue
        rank += 1
        assignments[i] = rank
        stack = [i]
        while stack:
            v = stack.pop()
            for w in graph[v]:
                if w not in assignments:
                    assignments[w] = -assignments[v]
                    stack.append(w)
                assert assignments[w] == -assignments[v]
    assert rank == (d + 1) // 2
    for word in words:
        reduced = []
        for letter, _ in word:
            value = assignments[(abs(letter) - 1) % m] * (1 if letter > 0 else -1)
            if reduced and reduced[-1] == -value:
                reduced.pop()
            else:
                reduced.append(value)
        assert not reduced


def check_turns(m, words):
    links = {}
    for word in words:
        for (u, a), (v, b) in zip(word, word[1:] + word[:1]):
            assert (-u, a) not in links and (v, b) not in links
            links[-u, a] = (v, b)
            links[v, b] = (-u, a)
    assert len(links) == 12 * m
    for step in (-1, 1):
        turn = {(u, a): (v, (b + step) % 3) for (u, a), (v, b) in links.items()}
        assert len(cycles(turn)) == 2 * m + 2
        reached = set()
        stack = [next(iter(turn))]
        while stack:
            slot = stack.pop()
            if slot in reached:
                continue
            reached.add(slot)
            stack.extend((turn[slot], links[slot]))
        assert reached == set(links)


def main():
    assert path(start(1)) == [6, 5, -6, 3, -4, -3, 2, 1, -2, 0, -1, -5, 4]
    random = Random(13)
    checks = 0
    for n in (1, 2, 3, 4, 6, 9, 12):
        s = build(n, random)
        checks += check_insertions(s)
        packet(s)
    print(f"{checks} opposite-bit gap pairs, 7 full plane and group checks passed")


if __name__ == "__main__":
    main()
