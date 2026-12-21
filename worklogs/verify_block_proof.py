"""Replay occurrence blocks of triple cycles using only marks, open roots, and local seeds."""

from collections import defaultdict
from random import Random


def inverse(p):
    r = [0] * len(p)
    for i, j in enumerate(p):
        r[j] = i
    return r


def stars(names):
    out = defaultdict(list)
    for i, j in enumerate(names):
        out[j].append(i)
    return list(out.values())


def rank(rows):
    pivots = {}
    for row in rows:
        mask = 0
        for i in row:
            if i >= 0:
                mask ^= 1 << i
        while mask:
            b = mask.bit_length()
            if b not in pivots:
                pivots[b] = mask
                break
            mask ^= pivots[b]
    return len(pivots)


def simulate(sizes, rng):
    # Each row is matched at its first occurrence. Blocks are irreducible
    # on their diagonals and only use earlier dependencies otherwise.
    rows = []
    blocks = []
    for k in sizes:
        s = len(rows)
        earlier = rng.choice(range(-2, s))
        if k == 1:
            rows.append((s, s, s) if rng.randrange(3) == 0 else (s, earlier, -1))
        elif k == 3:
            rows.extend([(s, s + 1, earlier), (s + 1, s + 2, s), (s + 2, s + 1, -2)])
        elif k in (2, 8):
            # Even multiplicity present, with one diagonal term still odd.
            rows.append((s, s + 1, s + 1))
            rows.extend((s + i, s + (i + 1) % k, earlier) for i in range(1, k))
        else:
            assert k % 3
            rows.extend(tuple(s + (i + j) % k for j in range(3)) for i in range(k))
        blocks.extend([s] * k)
    m = len(rows)
    assert rank(rows) == m
    for _ in range(m // 3 + 1):
        rows.append(tuple(rng.randrange(-2, m) for _ in range(3)))
    n = 3 * len(rows)
    order = list(range(n))
    rng.shuffle(order)
    q = [None] * n
    names = [None] * n
    own = {}
    for j, r in enumerate(rows):
        indices = order[3 * j : 3 * j + 3]
        for x, y, z in zip(indices, indices[1:] + indices[:1], r, strict=True):
            names[x] = z
            q[x] = y
            if j < m:
                own[x] = blocks[j]
    assert inverse(q) == [q[q[i]] for i in range(n)]
    qi = inverse(q)
    left = stars(names)
    right = []
    for row in left:
        rng.shuffle(row)
        images = [qi[i] for i in row]
        k = rng.randrange(len(images))
        right.append(images[k:] + images[:k])
    rng.shuffle(left)
    rng.shuffle(right)
    L = {i: j for j, c in enumerate(left) for i in c}
    R = {i: j for j, c in enumerate(right) for i in c}
    match = {j: R[qi[c[0]]] for j, c in enumerate(left)}
    offset = {j: right[match[j]].index(qi[c[0]]) for j, c in enumerate(left)}
    local = set()
    witnesses = set()
    for i, b in own.items():
        for e, x in [(i, i), (n + i, q[i])]:
            if names[x] >= 0 and blocks[names[x]] == b:
                local.add(e)
        if L[q[i]] == L[qi[i]]:
            witnesses.add(i)
    opened = [j for j, c in enumerate(left) if names[c[0]] < 0]
    answer = {i for i in range(len(left)) if i not in opened}

    def replay(reverse, seeds=None):
        # Decoder has no access to Q except for the encoder-only seed stage
        # and assertions after each block.
        recorded = {}
        paired = set()
        fwd = {}
        back = {}
        edges = set(own)

        def install(x, y):
            if x in paired:
                return
            paired.add(x)
            r = right[y]
            t = offset[x]
            assert len(r) == len(left[x])
            for i, j in zip(left[x], r[t:] + r[:t], strict=True):
                fwd[i] = j
                back[j] = i

        for j in opened:
            install(j, match[j])
        while edges:
            graph = defaultdict(set)
            waiting = set()

            def join(e, h, graph=graph):
                graph[e].add(h)
                graph[h].add(e)

            for i in edges:
                join(i, i + n)
            for shore, d in [(left, 0), (right, n)]:
                for row in shore:
                    ports = [d + i for i in row if i in edges and d + i in local]
                    for e in ports:
                        join(e, ports[0])
            for i in edges:
                if i not in local:
                    if i in fwd:
                        join(i, n + fwd[i])
                    else:
                        waiting.add(i)
                if n + i not in local and i not in back:
                    waiting.add(n + i)
            candidates = []
            seen = set()
            for e in graph:
                if e in seen:
                    continue
                comp = {e}
                stack = [e]
                while stack:
                    for j in graph[stack.pop()] - comp:
                        comp.add(j)
                        stack.append(j)
                seen.update(comp)
                if not comp & waiting:
                    candidates.append({i for i in comp if i < n})
            part = sorted(candidates, key=min, reverse=reverse)[0]
            owner = own[min(part)]
            assert part == {i for i, b in own.items() if b == owner}
            U = {L[i] for i in part if i in local}
            V = sorted({R[i] for i in part if n + i in local})
            assert {match[x] for x in U} == set(V)
            if seeds is not None:
                for x in U & seeds.keys():
                    install(x, V[seeds[x]])
            while not U <= paired:
                before = len(paired)
                for i in part:
                    if i in fwd and i in back:
                        install(L[fwd[i]], R[back[i]])
                    if i in fwd and i in witnesses:
                        install(L[fwd[i]], R[i])
                if before != len(paired):
                    continue
                assert seeds is None
                if not U & paired:
                    x = min(U)
                else:
                    hit = next(
                        i
                        for i in part
                        if i in local and i in fwd and L[fwd[i]] not in paired
                    )
                    x = L[fwd[hit]]
                recorded[x] = V.index(match[x])
                install(x, match[x])
            t = sum(
                set(row) <= {j for j, b in enumerate(blocks) if b == owner}
                and len(set(row)) == 3
                for row in rows[:m]
            )
            assert len(U & recorded.keys()) <= min(t + 1, (len(U) + 1) // 2)
            assert all(fwd[i] == qi[i] for i in part)
            edges -= part
        assert (
            answer <= paired
            and set(fwd) == set(range(n))
            and all(fwd[i] == qi[i] for i in fwd)
        )
        return recorded

    for rev in (True, False):
        record = replay(rev)
        replay(not rev, record)


def main():
    rng = Random(49253)
    for _ in range(100):
        sizes = [1, 2, 3, 4, 5, 1, 1, 2, 7, 8]
        rng.shuffle(sizes)
        simulate(sizes, rng)
    print(
        "Verified 1000 blocks in 400 complete replays with independent component orders."
    )


if __name__ == "__main__":
    main()
