"""Build the path test from signed slots and check the full inverse."""

from collections import Counter
from itertools import product

from verify_extra_turn_pairs import four_poles
from verify_klein_original_letters import data, plane
from verify_modular_edge_phases import rank
from verify_residue_complements import cycles, inv, mul, prefix
from verify_reversing_the_poles import back, matching, rotation
from verify_three_active_roles import ids


def raw(w):
    return min(z[k:] + z[:k] for z in (w, back(w)) for k in range(len(z)))


def signed(lam, a, mu):
    poles = cycles(lam)
    assert mul(mu, lam, mu) == inv(lam)
    assert len(set(ids(lam, a))) == 1
    assert len(cycles(mul(lam, a))) == len(lam) // 6 + 2
    label = {}
    for c in poles:
        if c[0] not in label:
            name = len(label) // 6 + 1
            for i in c:
                label[i] = name
                label[mu[i]] = -name
    words = [r for r in cycles(mul(a, mu)) if min(r) < min(mu[i] for i in r)]
    return label, words, Counter(raw(tuple(label[i] for i in r)) for r in words)


def split(lam, a, mu, pivot, all_edges):
    piv = set(pivot)
    poles = ids(lam)
    tree = {}

    def root(x):
        while x in tree:
            x = tree[x]
        return x

    cuts = []
    for i in sorted(piv):
        if a[i] in piv:
            continue
        x, y = root(poles[i]), root(poles[a[i]])
        if x == y or all_edges:
            cuts.append(i)
        else:
            tree[x] = y
    l, t, b = map(list, (lam, a, mu))
    for i in cuts:
        j, n = t[i], len(l)
        l.extend(n + k for k in (1, 2, 0, 5, 3, 4))
        b.extend(n + k for k in (3, 4, 5, 0, 1, 2))
        t.extend([n + 3, i, j, n, n + 5, n + 4])
        t[i] = n + 1
        t[j] = n + 2
        piv.update([n, n + 3])
    return tuple(l), tuple(t), tuple(b), piv


def face_pairs(lam, a, mu, piv):
    # Tokens G before the indicated pivot's second outgoing dart.
    gap = {lam[lam[p]]: p for p in piv}
    fixed = {}
    lists = []
    for face in cycles(mul(lam, a)):
        marks = []
        for i in face:
            if i in gap:
                p = gap[i]
                marks.append(("G", p))
                fixed["G", p] = ("G", mu[p])
            if (i in piv) == (a[i] in piv):
                typ = "Z" if i in piv else "M"
                marks.append((typ, i))
                fixed[typ, i] = (typ, a[i])
        assert marks and all(
            (i[0] == "M") != (j[0] == "M")
            for i, j in zip(marks, marks[1:] + marks[:1], strict=True)
        )
        lists.append(marks)
    mate = {}

    def link(i, j):
        mate[i], mate[j] = j, i

    for r in lists:
        for i, j in zip(r[::2], r[1::2], strict=True):
            link(i, j)
    while True:
        lab = {}
        for i in mate:
            if i not in lab:
                todo = [i]
                lab[i] = i
                for j in todo:
                    for k in (mate[j], fixed[j]):
                        if k not in lab:
                            lab[k] = i
                            todo.append(k)
        if len(set(lab.values())) == 1:
            return mate
        i, j = next(
            (s, t)
            for r in lists
            for s, t in zip(r, r[1:] + r[:1], strict=True)
            if lab[s] != lab[t]
        )
        link(mate[i], mate[j])
        link(i, j)


def build(lam, a, mu, piv):
    # Each arrow has a unique name. A vertex lists in,out,in,out.
    pair = face_pairs(lam, a, mu, piv)
    rot = []
    y = {}

    def link(i, j):
        y[i], y[j] = j, i

    def m(token):
        tag, i = pair[token]
        assert tag == "M"
        return "port", i

    def old(i):
        return ("dart", i if i not in piv or a[i] in piv else a[i])

    for i in sorted(piv):
        rot.append(("T", i, (old(i), old(lam[i]), m(("G", i)), old(lam[lam[i]]))))
        link(old(i), m(("G", mu[i])))
    cuts = []
    for i, j in cycles(a):
        if i in piv and j in piv:
            rot.append(("Z", i, (m(("Z", i)), old(j), m(("Z", j)), old(i))))
            link(m(("Z", i)), m(("Z", j)))
        if i in piv or j in piv:
            continue
        cp, cq, q0, q1 = [(s, i) for s in ("cp", "cq", "q0", "q1")]
        rot.append(("P", i, (old(i), ("port", i), cp, ("port", j))))
        rot.append(("Q", i, (old(j), q0, cq, q1)))
        rot.append(("C", i, (q1, cq, q0, cp)))
        link(old(i), cq)
        link(cp, old(j))
        link(q0, q1)
        cuts.extend([old(i), cp])
    incoming = [t for _, _, r in rot for t in r[::2]]
    out = [t for _, _, r in rot for t in r[1::2]]
    assert len(set(incoming)) == len(incoming) and set(incoming) == set(out) == set(y)
    num = {a: i for i, a in enumerate(incoming)}
    sigma = tuple(num[k] for k in out)
    u = tuple(i ^ 1 for i in range(len(out)))
    assert len(set(ids(u, sigma))) == 1
    assert len(cycles(sigma)) + len(cycles(mul(u, sigma))) == len(rot) + 2
    return u, sigma, tuple(num[y[x]] for x in incoming), [num[i] for i in cuts], rot


def check_path(u, s, y, cut, rot, label, original, words):
    n = len(u)
    y = tuple(i if i in (cut, y[cut]) else k for i, k in enumerate(y))
    v = mul(s, y, inv(s))
    assert len(cycles(mul(v, u))) == 1 and prefix(y, mul(v, u))
    d = u + tuple(n + i for i in v) + tuple(2 * n + i for i in y)
    assert plane(d)
    # The path from one fixed end to the other, grouped into pairs.
    i = s[cut]
    path = []
    while True:
        path.append(i)
        if v[u[i]] == u[i]:
            break
        i = v[u[i]]
    m = len(path)
    assert 2 * m == n
    # Extract the binary spacer mask and the omitted pair with no roles given.
    is_gap = [y[i] == u[i] for i in path]
    assert is_gap[0] or is_gap[-1]
    assert is_gap == [rot[i // 2][0] in ("Z", "C") for i in path]
    labels = {}
    slots = []
    dropped = []
    start = 0
    while start < m:
        if is_gap[start]:
            start += 1
            continue
        end = start + 1
        while end < m and not is_gap[end]:
            end += 1
        assert (end - start) % 2 == 0
        for idx, jdx in [
            (start, end - 1),
            *((l, l + 1) for l in range(start + 1, end - 1, 2)),
        ]:
            l, r = path[idx], path[jdx]
            for a, b in ((l, r), (u[l], u[r])):
                if y[a] == a:
                    assert y[b] == b and idx != start
                    dropped.append((a, b))
                else:
                    assert y[a] == b
        first, last = path[start] // 2, path[end - 1] // 2
        labels[first] = label[rot[first][1]]
        labels[last] = -labels[first]
        slots.append((start, end - 1))
        start = end
    assert len(dropped) == 1
    arrows = []
    pred = inv(s)
    for i in path[:-1]:
        u1, v1 = pred[u[i]], pred[v[u[i]]]
        assert y[u1] == v1
        arrows.append(labels.get(u1 // 2))
    answer = []
    for i, j in slots:
        answer.append(
            (labels[path[j] // 2],) + tuple(x for x in arrows[i:j] if x is not None)
        )
    assert Counter(map(raw, answer)) == words
    # Native words are cyclically reduced, so the auxiliary pairs are visible.
    if not any(
        i == -j for r in original for i, j in zip(r, r[1:] + r[:1], strict=True)
    ):
        extra = {
            abs(i)
            for r in answer
            for i, j in zip(r, r[1:] + r[:1], strict=True)
            if i == -j
        }
        recovered = [
            raw(tuple(i for i in w if abs(i) not in extra))
            for w in answer
            if abs(w[0]) not in extra
        ]
        assert Counter(recovered) == original
    # P,Q are consecutive, and a spacer uses its two outputs to kill
    # that difference. All outside right sides therefore vanish.
    for i, j in slots:
        for k in range(i + 1, j, 2):
            l, r = path[k], path[k + 1]
            assert {rot[l // 2][0], rot[r // 2][0]} == {"P", "Q"}
            assert pred[u[l]] // 2 == pred[r] // 2
    active = {k for i, j in slots for k in range(i, j)}
    assert all(w is None or k in active for k, w in enumerate(arrows))
    old, extra = data(d, s)
    assert n - rank(old + extra) == len(answer) - rank(answer)


def copies(u, s, y, cut):
    # Test one simultaneous reversal of orders for each eligible pair,
    # as well as each individual reversal at a spacer.
    n = len(u)
    y = tuple(i if i in (cut, y[cut]) else j for i, j in enumerate(y))
    v = mul(s, y, inv(s))
    pred = inv(s)
    for x in range(0, n, 2):
        z = y[x] // 2 * 2
        if z < x or y[x] == x or y[x + 1] == x + 1:
            continue
        flips = {x, x + 1, z, z + 1}
        new = tuple(s[u[i]] if i in flips else s[i] for i in range(n))
        assert mul(new, y, inv(new)) == v
        assert all(i // 2 == j // 2 for i, j in zip(pred, inv(new), strict=True))
        # Check the face permutation on individual incoming/outgoing ends.
        # Head indexed by i, tail by n+i.
        cycle = [0] * (2 * n)
        for i in range(0, n, 2):
            rotation = (i, n + new[i], i + 1, n + new[i + 1])
            for a, b in zip(rotation, rotation[1:] + rotation[:1], strict=True):
                cycle[(a + n) % (2 * n)] = b
        assert len(cycles(cycle)) == len(cycles(new)) + len(cycles(mul(u, new)))


def test(lam, a, mu):
    label, words, original = signed(lam, a, mu)
    g = len(lam) // 6
    assert sum(original.values()) == g
    count = 0
    for piv in product(*words):
        if len({abs(label[i]) for i in piv}) != g:
            continue
        count += 1
        for all_edges in (False, True):
            l, t, b, marks = split(lam, a, mu, [*piv, *[mu[i] for i in piv]], all_edges)
            names, _, new = signed(l, t, b)
            u, s, r, cuts, rot = build(l, t, b, marks)
            singles = sum(i in marks for i in (t[j] for j in marks)) // 2
            assert len(rot) == 5 * len(l) // 6 + 4 * singles
            copies(u, s, r, cuts[0])
            for cut in cuts:
                check_path(u, s, r, cut, rot, names, original, new)
    assert count


if __name__ == "__main__":
    test(*four_poles(0, 1))
    for rows in [
        ((1, 2, -3),),
        ((1, 2, 4), (3, 5, -6)),
        ((1, 4, 7), (2, 5, 8), (3, -9, 6)),
        ((-1, 4, 7), (10, 8, 6), (2, 11, 9), (12, 3, 5)),
    ]:
        n = 3 * len(rows)
        test(
            rotation(n, True),
            matching(rows, n),
            tuple((j + n) % (2 * n) for j in range(2 * n)),
        )
    print(
        "Verified the rotations, path, nested pairs, signed inverse and binary ranks."
    )
