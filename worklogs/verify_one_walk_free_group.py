"""Test free walk identities, cyclic shortening and the doublet forest."""

from itertools import chain, pairwise
from random import Random

from verify_two_block_free_identity import inserted, inverse
from verify_two_block_orders import connect, reduce


def mul(*words):
    return reduce(chain.from_iterable(words))


def check(visits, x, a):
    n = len(a)
    assert x[0] == []
    p = {v: i for i, v in enumerate(visits)}
    b = [mul(inverse(u), v) for u, v in pairwise(x)]
    assert len(b) == 2 * n - 1
    c = {i: mul(x[p[i]], w, inverse(x[p[i]])) for i, w in a.items()}
    d = {i: mul(x[p[-i]], inverse(x[p[i]])) for i in a}
    source = mul(*(c[k] for k in visits if k > 0))
    target = mul(*(mul(d[-k], c[-k], inverse(d[-k])) for k in visits if k < 0))
    assert source == target

    # Build the boundary in the two lists. Each slot is tagged by
    # (active, visit/step index, position, signed letter, copy).
    def side(first):
        out = []
        for h, k in enumerate(visits):
            if (k > 0) == first:
                out.extend((True, h, j, t, first) for j, t in enumerate(a[abs(k)]))
            if h < len(b):
                out.extend((False, h, j, t, first) for j, t in enumerate(b[h]))
        assert reduce([u[3] for u in out]) == mul(source, x[-1])
        return out

    row = side(True)[::-1] + side(False)

    def sign(t):
        return -t[3] if t[4] else t[3]

    stack = []
    match = {}
    for t in row:
        if stack and sign(t) == -sign(stack[-1]):
            connect(match, t, stack.pop())
        else:
            stack.append(t)
    assert not stack

    remaining = {}
    for t in row:
        use, h, j, val, first = t
        if use and len(a[abs(visits[h])]) <= 2:
            remaining.setdefault(h, []).append(t)
    active = {u for part in remaining.values() for u in part}
    links = {}
    for t in active:
        u = match[t]
        while u not in active:
            use, h, j, val, first = u
            k = p[-visits[h]] if use else h
            u = match[use, k, j, val, not first]
        assert sign(t) == -sign(u)
        links[t] = u

    # Traverse paths first, then cycles. The two occurrences of a
    # short word must be properly nested in one traversal.
    todo = set(remaining)
    for i in sorted(remaining, key=lambda h: (len(remaining[h]), h)):
        if i not in todo:
            continue
        h = i
        outgoing = remaining[i][0]
        stack = []
        while h in todo:
            todo.remove(h)
            if stack and stack[-1] == -visits[h]:
                stack.pop()
            else:
                stack.append(visits[h])
            incoming = links[outgoing]
            h = incoming[1]
            if len(remaining[h]) == 1:
                assert h in todo
                todo.remove(h)
                assert stack.pop() == -visits[h]
                break
            u, v = remaining[h]
            outgoing = v if u == incoming else u
        assert not stack
    assert not todo
    return sum(map(len, a.values())) + sum(map(len, b))


def main():
    rng = Random(9520815)
    for n in range(1, 11):
        for trial in range(20):
            pi = rng.sample(range(1, n + 1), n)
            words = inserted(pi, rng.choices([1, -1], k=n))
            # Nielsen substitutions vary the active lengths.
            basis = {i: [i] for i in pi}
            for _ in range(trial % n):
                i, j = rng.sample(pi, 2)
                basis[i] = mul(basis[i], basis[j])
            a = {
                i: mul(*(basis[t] if t > 0 else inverse(basis[-t]) for t in w))
                for i, w in words.items()
            }
            positions = sorted(rng.sample(range(2 * n), n))
            s, t = iter(pi), iter(range(1, n + 1))
            visits = [next(s) if h in positions else -next(t) for h in range(2 * n)]
            x = [[] if k > 0 else basis[-k] for k in visits]
            x = [mul(inverse(x[0]), w) for w in x]
            price = check(visits, x, a)

            # Force short and long conjugating tails on arbitrary pairs.
            for i in pi:
                u = [rng.choice(pi)] * (trial % 4)
                a[i] = mul(u, a[i], inverse(u))
                for h in (visits.index(i), visits.index(-i)):
                    x[h] = mul(x[h], inverse(u))
            x = [mul(inverse(x[0]), w) for w in x]
            before = check(visits, x, a)
            assert before <= price + 6 * n * (trial % 4)

            for i in pi:
                while a[i][0] == -a[i][-1]:
                    z, *left = a[i]
                    a[i] = left[:-1]
                    for h in (visits.index(i), visits.index(-i)):
                        x[h] = mul(x[h], [z])
            x = [mul(inverse(x[0]), w) for w in x]
            assert check(visits, x, a) <= 2 * before
    print("Interleaved products, cyclic reduction, and all short pair paths verified.")


if __name__ == "__main__":
    main()
