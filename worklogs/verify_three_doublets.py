"""Verify the three-doublet lift of the six-copy model, using right actions."""

from collections import Counter, defaultdict, deque
from random import Random

from verify_one_extra_return import base, verify
from verify_positive_to_three import Components, first, labels, many, universal
from verify_residue_complements import cycles, from_cycles, inv


def transversal(t, q):
    # Alternating-path matching of T and Q cycles.
    qt = labels(q)
    tr = {r[0]: r for r in cycles(t)}
    w = {}
    x = {}
    for a in tr:
        todo = deque([a])
        pred = {a: None}
        while todo:
            i = todo.popleft()
            for j in tr[i]:
                if qt[j] not in w:
                    while True:
                        w[qt[j]] = i
                        x[i] = j
                        if pred[i] is None:
                            break
                        i, j = pred[i]
                    todo.clear()
                    break
                h = w[qt[j]]
                if h not in pred:
                    todo.append(h)
                    pred[h] = i, j
        assert len(x) == len(w)
    reps = set(x.values())
    assert len(reps) == len(tr) == len(cycles(q))
    assert all(len(reps.intersection(row)) == 1 for row in cycles(t) + cycles(q))
    return reps


def check(size, rng):
    p, t = universal(size)
    n = len(t)
    q = many((t, p, inv(t)))
    j, k, r, _ = base(p, t)
    reps = sorted(transversal(t, q))
    lt = labels(t)
    # Address, type and unknown correspondence to free positions.
    ty = {}
    dest = {}
    byrep = {}
    for i in reps:
        pair = t[t[i]] == i
        a = t[i] if pair else i
        byrep[i] = a
        ty[a] = 2 if pair else 3
        dest[a] = t[i]
    assert len(ty) == len(set(dest.values())) == 4 * size
    assert all(lt[a] == lt[d] for a, d in dest.items())
    start = next(i for i in ty if ty[i] == 2)
    # Choose a successful b to test the lift.
    todo = [i for i in ty if i != start]
    rng.shuffle(todo)
    order = [start, *todo]
    b = {dest[i]: h for i, h in zip(order, order[1:] + order[:1], strict=True)}
    assert set(b) == set(dest.values()) and set(b.values()) == set(ty)

    ins = {}

    def put(i, c):
        assert i not in ins
        ins[i] = c

    def A(i):
        return 2 * i

    def B(i):
        return 2 * i + 1

    for a, typ in sorted(ty.items()):
        if typ == 2:
            if a != start:
                for site in (0, 1, 2):
                    put(n * site + a, A(a))
            put(3 * n + a, B(a))
        else:
            for site in (2, 3, 4):
                put(n * site + a, A(a))
            put(5 * n + a, B(a))
    for i, a in sorted(b.items()):
        for site in (4, 5):
            put(n * site + i, B(a))
    assert set(Counter(ins.values()).values()) == {3}
    assert len(ins) == 3 * (8 * size - 1)

    # The new triple lists use only the marked port data above.
    nxt = list(range(len(j)))
    add = defaultdict(list)
    R = list(r)
    for i, c in sorted(ins.items()):
        add[c].append(i)
        nxt[i] = R[i] = len(R)
        R.append(r[i])
    R = tuple(R)
    J = from_cycles(list(cycles(j)) + [[nxt[i] for i in v] for v in add.values()])
    K = from_cycles([[nxt[i] for i in row] for row in cycles(k)] + list(add.values()))
    m = verify(J, K, R, False)
    assert m == 26 * size - 1 and Counter(map(len, cycles(R))) == {2: 3, 3: m - 2}
    assert first(R, len(j)) == r and J[: len(j)] == j
    assert all(K[nxt[i]] == nxt[k[i]] for i in range(len(k)))

    # Each circuit projects to its old word with exactly the specified letters inserted.
    lab = labels(J)
    assert lab[: len(j)] == labels(j)
    extra = {lab[nxt[v[0]]]: c for c, v in add.items()}
    assert len(extra) == len(add)
    for i in range(len(j)):
        if i in ins:
            assert extra[lab[R[i]]] == ins[i] and R[R[i]] == r[i]
        else:
            assert R[i] == r[i]

    def pair_terms(i):
        a = t[i]
        assert r[4 * n + i] == 2 * n + a and r[5 * n + i] == 3 * n + a
        assert lab[2 * n + a] == a and lab[3 * n + a] == p[a]
        return tuple(
            (ins.get(x * n + i), ins.get(y * n + a)) for x, y in ((4, 2), (5, 3))
        )

    joined = Components()
    for i in range(n):
        if i not in byrep:
            left, right = pair_terms(i)
            assert left == right and left.count(None) == 1
            joined.add(t[i], p[t[i]])
    assert all(joined(i) == joined(p[i]) for i in range(n))
    for i, a in byrep.items():
        left, right = pair_terms(i)
        parts = [None if a == start else A(a), B(a)]
        assert [v for v in (left + right) if v is not None] == [
            v for v in parts if v is not None
        ]
        assert left[ty[a] - 2] is None and right[ty[a] - 2] is None

    # Check the induction on each representative. Once its own letter is
    # killed the two opposite words eliminate every remaining insertion.
    killed = {start}
    ti = inv(t)
    for a in order:
        assert a in killed
        i = a if ty[a] == 3 else t[a]
        row = [i, t[i]] if ty[a] == 2 else [i, t[i], t[t[i]]]
        assert all(r[x] == t[x] and r[n + x] == n + ti[x] for x in row)
        assert all(
            ins.get(x) in (None, A(a)) and ins.get(n + x) in (None, A(a)) for x in row
        )
        assert [t[x] for x in [row[-1], *reversed(row[:-1])]] == [i, *reversed(row[1:])]
        for x in row:
            if x == dest[a]:
                continue
            assert all(v is None or v // 2 == a for term in pair_terms(x) for v in term)
        c = b[dest[a]]
        assert pair_terms(dest[a]) == ((B(c), None), (B(c), None))
        killed.add(c)
    assert killed == set(ty)
    print("three doublets", m, "triple letters", len(cycles(R)), "words")


if __name__ == "__main__":
    rng = Random(857)
    for d in (1, 2, 3, 4, 5, 17, 79, 233):
        check(d, rng)
