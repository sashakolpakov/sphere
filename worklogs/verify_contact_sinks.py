"""Reconstruct the cross-component arrows of a paired-letter action."""

from collections import Counter
from itertools import permutations
from random import Random

from verify_gap_assembly import restrict
from verify_registration_blocks import rank
from verify_two_hub_rotations import cyc, inv, mul, orbs


def projected(p, subset):
    ans = {}
    for i in subset:
        j = p[i]
        while j not in subset:
            j = p[j]
        ans[i] = j
    return ans


def data(U):
    m = len(U) // 2
    A = restrict(U, range(m))
    B = restrict(U, range(m, 2 * m))
    words = {}
    V = inv(U)
    for i in range(m):
        j = V[i]
        w = []
        while j >= m:
            w.append(j - m)
            j = V[j]
        words[i] = list(reversed(w))
    return (
        words,
        dict(enumerate(mul(A, B, inv(A)))),
        dict(enumerate(A)),
        dict(enumerate(B)),
    )


def strong(U):
    m = len(U) // 2
    block = {i: j for j, w in enumerate(orbs(U)) for i in w}
    reach = {v: {v} for v in block.values()}
    for i in range(m):
        reach[block[i]].add(block[i + m])
    for j, far in reach.items():
        for targets in reach.values():
            if j in targets:
                targets.update(far)
    internal = {i for i in range(m) if block[i] in reach[block[i + m]]}
    edges = {}
    for i in range(m):
        root = min(j for j in reach[block[i]] if block[i] in reach[j])
        edges.setdefault(root, set()).add(i)
    return internal, list(edges.values())


def sinks(K, H, w, words):
    graph = {}

    def link(i, j):
        graph.setdefault(i, set()).add(j)
        graph.setdefault(j, set()).add(i)

    for i, j in projected(w, H).items():
        link(i, j)
    for j, seq in words.items():
        for i in seq:
            if i in K:
                link(i, j)
    seen = set()
    ans = []
    for i in sorted(graph):
        if i in seen:
            continue
        seen.add(i)
        todo = [i]
        for j in todo:
            for l in graph[j] - seen:
                seen.add(l)
                todo.append(l)
        if set(todo) <= K & H:
            ans.append(set(todo))
    return ans


def check(U, stats):
    m = len(U) // 2
    if any(min(w) >= m or max(w) < m for w in orbs(U)):
        return
    rows = [
        (1 << i) ^ (1 << U[i]) ^ ((1 << (i - m)) if i >= m else 0) for i in range(2 * m)
    ]
    if rank(rows) != 2 * m:
        return
    words, w, A, _ = data(U)
    K, blocks = strong(U)
    H = {A[i] for i in K}
    stats["actions"] += 1
    stats["crossings"] += m - len(K)

    def read(words, w, K, H, N):
        if not N:
            return {}
        nodes = sorted(N)
        active = nodes + [i + m for i in nodes]
        act = restrict(U, active)
        actual, omega, al, _ = data(act)
        assert words == {nodes[i]: [nodes[j] for j in seq] for i, seq in actual.items()}
        assert w == {nodes[i]: nodes[j] for i, j in omega.items()}
        assert H == {nodes[al[i]] for i, x in enumerate(nodes) if x in K}
        choices = sinks(K, H, w, words)
        truth = [s & N for s in blocks if s & N and s & N <= K]
        assert choices and sorted(map(sorted, choices)) == sorted(map(sorted, truth))
        S = choices[0]
        stats["sinks"] += 1
        # The one disclosed internal action, aligned to these fixed data.
        internal = sorted(S)
        small = restrict(U, internal + [i + m for i in internal])
        st, sw, sa, _ = data(small)
        wh = projected(w, H)
        assert all(wh[internal[i]] == internal[j] for i, j in sw.items())
        assert all(
            [x for x in words[internal[i]] if x in K] == [internal[j] for j in seq]
            for i, seq in st.items()
        )
        a = {internal[i]: internal[j] for i, j in sa.items()}
        temp = {}
        for start in sorted(S):
            if start in temp:
                continue
            t = start
            seq = []
            while t not in temp:
                temp[t] = True
                seq.extend(words[t])
                t = a[t]
            assert set(seq) & S
            j = next(k for k, i in enumerate(seq) if i in S)
            seq = seq[j:] + seq[:j]
            for i, j in zip(seq, seq[1:] + seq[:1]):
                val = w[a[i]]
                assert a.setdefault(j, val) == val
        P = set(a) - S
        N = N - S - P
        d = {}
        new = {}
        for i in set(words) - set(a.values()):
            j = i
            seq = []
            while j in P:
                seq.extend(words[j])
                j = a[j]
                stats["bypasses"] += 1
            d[i] = j
            new[j] = seq + words[j]
        assert set(d.values()) == N
        nw = {d[i]: d[w[i]] for i in d}
        nh = {d[i] for i in H & set(d)}
        e = {j: i for i, j in d.items()}
        remainder = read(new, nw, K & N, nh, N)
        a.update({i: e[j] for i, j in remainder.items()})
        return a

    assert read(words, w, K, H, set(words)) == A


def main():
    stats = Counter()
    for m in range(1, 5):
        for U in permutations(range(2 * m)):
            check(U, stats)
    rng = Random(2340)
    for _ in range(600):
        t = rng.randrange(2, 10)
        lengths = [rng.randrange(1, 4) for _ in range(t)]
        h = sum(lengths)
        m = h + rng.randrange(1, 4 * h)
        groups = []
        k = 0
        for count in lengths:
            groups.append(
                [i for i in range(k, k + count)] + [m + i for i in range(k, k + count)]
            )
            k += count
        for i in range(h, m):
            l, r = sorted(rng.sample(range(t), 2))
            groups[l].append(i)
            groups[r].append(m + i)
        for seq in groups:
            rng.shuffle(seq)
        check(cyc(2 * m, *groups), stats)
    assert stats["crossings"] == stats["bypasses"]
    print(stats)


if __name__ == "__main__":
    main()
