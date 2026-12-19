"""Check anonymous low bypasses, lifted core arcs and return order merges."""

from collections import Counter, defaultdict
from itertools import permutations
from random import Random

from verify_five_directed_returns import parts
from verify_four_block_full_return import chart, path
from verify_four_block_tree_paths import long_chain, sample
from verify_second_image_returns import folded
from verify_square_zero_tree_returns import decode, nested, reduce_linear
from verify_uniform_eight_cycle import cycles, inv, inverse, perm


def delta(u, v):
    return reduce_linear([*inverse(u), *v])


def arcs(words, rank):
    """Fold a trie with terminal vertices identified, then suppress chains."""
    start = ()
    edges = set()
    for w in words:
        at = start
        for k, letter in enumerate(w, 1):
            dest = w[:k] if k != len(w) else start
            edges.update(((at, letter, dest), (dest, -letter, at)))
            at = dest
    while True:
        steps = defaultdict(dict)
        for i, x, j in edges:
            old = steps[i].setdefault(x, j)
            if j != old:
                a, b = sorted((j, old))
                edges = {
                    (a if v == b else v, y, a if w == b else w) for v, y, w in edges
                }
                break
        else:
            break
    kept = [start] + [i for i in steps if i and len(steps[i]) != 2]
    assert len(edges) // 2 + 1 - len(steps) == rank or not edges
    seen = set()
    result = []
    for i in kept:
        for x in steps[i]:
            if (i, x) in seen:
                continue
            at, word = i, []
            while True:
                seen.add((at, x))
                at = steps[at][x]
                seen.add((at, -x))
                word.append(x)
                if at in kept:
                    break
                (x,) = set(steps[at]) - {-x}
            result.append((kept.index(i), tuple(word), kept.index(at)))
    assert len(seen) == len(edges) and len(result) <= max(0, 3 * rank - 1)
    return result


def bypass(step, turns, high):
    out = {}
    for i in high:
        j = step[i]
        while j not in high:
            j = step[turns[j]]
        out[i] = j
    assert set(out.values()) == set(high)
    return out


def compressed(P, Q, X, a, high, tau, lam):
    """Identify only high vertices. Work in anonymous contour order on the Q' side."""
    order = parts(path(Q, X))[0]
    anon = inv(order)
    qprime = path(order, P, Q, inv(P), anon)
    xx = path(order, X, anon)
    slots = path(inv(P), anon)
    one = perm(len(X), list(range(len(X))))
    assert chart(inv(qprime), one) and chart(inv(xx), one)
    aligned = {i: slots[i] for i in high}
    assert all(xx[j] in aligned.values() for j in aligned.values())
    anon_turn = {slots[i]: slots[lam[i]] for i in tau if i not in high}
    named_turn = {i: tau[i] for i in tau if i not in high}
    out = bypass(qprime, anon_turn, set(aligned.values()))
    back = {j: i for i, j in aligned.items()}
    q = {i: back[out[j]] for i, j in aligned.items()}
    x = bypass(X, named_turn, high)
    found = [{}, {}]
    while sum(map(len, found)) < 2 * len(high):
        before = sum(map(len, found))
        for sign, step in enumerate((q, x)):
            for i in high - found[sign].keys():
                j = step[i]
                while a[j] != a[i] and j in found[1 - sign]:
                    j = step[found[1 - sign][j]]
                if a[j] == a[i]:
                    found[sign][i] = j
        assert sum(map(len, found)) > before
    assert {**named_turn, **found[0]} == tau
    assert all(found[1][i] == lam[i] for i in high)
    return q, x


def merge(left, right, order, b):
    """Encoder knows the joint order. Decoder gets cyclic lists and run starts."""
    children = (left, right)
    which = {j: i for i, row in enumerate(children) for j in row}
    starts = [j for k, j in enumerate(order) if which[j] != which[order[k - 1]]]
    assert 2 <= len(starts) <= 2 * b
    out = []
    for j in starts:
        row = children[which[j]]
        out.append(j)
        while (j := row[(row.index(j) + 1) % len(row)]) not in starts:
            out.append(j)
    assert out == order[order.index(out[0]) :] + order[: order.index(out[0])]
    return out


def test(P, Q, X, stats, rng):
    n = len(X)
    V = {i: min(c) + 1 for c in parts(X) for i in c}
    a = [V[j] for j in inv(P)]
    s = path(Q, X)
    order = parts(s)[0]
    f = {V[0]: ()}
    states = set()
    odd = {}
    visits = Counter()
    for i in order:
        u = f[V[i]]
        w = reduce_linear((*u, -a[i]))
        odd[Q[i]] = w
        visits[u, w] += 1
        states.update([u, w])
        assert f.setdefault(V[s[i]], reduce_linear((*w, a[Q[i]]))) == reduce_linear(
            (*w, a[Q[i]])
        )
    assert len(order) == n and len(states) == len(visits) + 1
    words = [delta(f[a[i]], f[a[Q[i]]]) for i in order]
    initial, rank, accepts = folded(words)
    chains = arcs(words, rank)
    stats["positive rank" if rank else "zero rank"] += 1

    def first(step, label):
        out = {}
        for i in order:
            j = step[i]
            while label(i) != label(j):
                j = step[j]
            out[i] = j
        return out

    t = first(s, lambda i: f[V[i]])
    tau = {i: inv(X)[j] for i, j in t.items()}
    lam = {i: inv(Q)[j] for i, j in first(path(X, Q), odd.get).items()}
    assert all(a[tau[i]] == a[i] == a[lam[i]] for i in order)
    choices = [initial, set(a), initial | {i for i in set(a) if rng.randrange(2)}]
    for H in choices:
        high = {i for i in order if a[i] in H}
        q, x = compressed(P, Q, X, a, high, tau, lam)
        # Establish the true names of compressed states only for the encoder.
        names = {}
        local = defaultdict(list)
        unseen = set(high)
        while unseen:
            i = min(unseen)
            root = i
            pos = ()
            walk = []
            while i in unseen:
                unseen.remove(i)
                walk.append(i)
                assert names.setdefault(f[V[i]], (root, pos)) == (root, pos)
                local[root, pos].append(i)
                pos = reduce_linear((*pos, -a[i]))
                j = q[i]
                assert names.setdefault(odd[j], (root, pos)) == (root, pos)
                pos = reduce_linear((*pos, a[j]))
                i = x[j]
            assert i == root and not pos
            sub = [j for j in order if j in walk]
            assert walk == sub[sub.index(root) :] + sub[: sub.index(root)]
        assert len(set(names.values())) == len(names)
        visible = set(names.values())
        for v in states:
            names.setdefault(v, (-1, len(names)))

        lifts = []
        for p, word, r in chains:
            marked = next((k for k, l in enumerate(word) if abs(l) not in H), None)
            edges = []
            for u in states:
                v = reduce_linear((*u, *word))
                if v not in states:
                    continue
                if marked is None:
                    b = 0
                else:
                    l = reduce_linear((*u, *word[:marked]))
                    h = reduce_linear((*l, word[marked]))
                    b = visits[l, h] + visits[h, l]
                    assert b > 0
                edges.append((b, (names[u], p), (names[v], r)))
            assert edges
            if marked is None:
                _, ((bank, u), _), ((bank2, v), _) = edges[0]
                assert bank == bank2 and bank != -1
                read = delta(u, v)
                recovered = {
                    (0, ((j, w), p), ((j, reduce_linear((*w, *read))), r))
                    for j, w in visible
                    if (j, reduce_linear((*w, *read))) in visible
                }
                assert recovered == set(edges)
            else:
                assert sum(e[0] for e in edges) <= a.count(abs(word[marked]))
                stats["low lifts"] += len(edges)
                stats["repeated lifts"] += int(len(edges) > 1)
            lifts.extend(edges)

        # Join all high edges first. Then each low edge is a binary merge.
        components = {}
        for v, row in local.items():
            components[v, 0] = ({(v, 0)}, row)
        for b, u, v in sorted(lifts, key=lambda e: (bool(e[0]), e[1], e[2])):
            A, left = components.get(u, ({u}, []))
            B, right = components.get(v, ({v}, []))
            assert not A & B
            joint = [i for i in order if i in left or i in right]
            if b and left and right:
                stats["merges"] += 1
                result = merge(left, right, joint, b)
            elif b:
                result = left or right
            else:
                if joint:
                    bank = names[f[V[joint[0]]]][0]
                    walk = [bank]
                    while (j := x[q[walk[-1]]]) != bank:
                        walk.append(j)
                    result = [i for i in walk if i in left or i in right]
                    assert len(result) == len(joint)
                else:
                    result = []
            new = A | B, result
            for k in new[0]:
                components[k] = new
        starts = {}
        for i in high:
            j = t[i]
            while j not in high:
                j = t[j]
            starts[j] = t[i]
        ret = dict(t)
        for i in high:
            _, row = components[names[f[V[i]]], 0]
            ret[i] = starts[row[(row.index(i) + 1) % len(row)]]
        for i in order:
            j = s[i]
            while not accepts(delta(f[V[i]], f[V[j]])):
                j = s[j]
            assert ret[i] == j
        code = tuple(inv(X)[ret[i]] for i in range(n))
        assert decode(P, X, code, list(map(frozenset, parts(path(P, Q, inv(P)))))) == Q
        stats["records"] += 1


def main():
    rng = Random(71)
    stats = Counter()
    for n in range(1, 6):
        s = perm(n, list(range(n)))
        for x in permutations(range(n)):
            q = path(s, inv(x))
            if cycles(x) + cycles(q) != n + 1:
                continue
            for p in permutations(range(n)):
                if chart(p, x) and chart(path(p, inv(q), inv(p)), s):
                    test(p, q, x, stats, rng)
    for k in range(1, 11):
        test(*nested(k), stats, rng)
        for trial in range(50):
            x, q, p = sample(k, rng) if trial else long_chain(k)
            if chart(p, x):
                test(p, q, x, stats, rng)
    assert stats["low lifts"] and stats["merges"] and stats["repeated lifts"]
    print(dict(stats))


if __name__ == "__main__":
    main()
