"""Check slot colours, quotient kernels, systematic supports and balanced lifts.

PYTHONPATH=/tmp/tetra-regina-runtime python3 -B worklogs/verify_flag_kernel_refinement.py
"""

from collections import Counter, defaultdict
from dataclasses import dataclass
from functools import reduce
from operator import xor

from verify_folded_flag_returns import (
    RNG,
    Forest,
    packet_tree,
    rank,
    raw,
    read_ends,
    regina,
    signatures,
    suppress,
)


def number(values):
    ids = {}
    return tuple(ids.setdefault(v, len(ids)) for v in values)


def groups(values):
    out = defaultdict(list)
    for i, v in enumerate(values):
        out[v].append(i)
    return out


def cycles(perm):
    seen = set()
    count = 0
    for s in perm:
        if s not in seen:
            count += 1
            while s not in seen:
                seen.add(s)
                s = perm[s]
    return count


@dataclass
class Record:
    # Slot 3*v+j belongs to site v, at position j. No tau or true p labels.
    sign: list
    edge: tuple
    J: tuple
    mark: list

    def columns(self):
        return [
            reduce(xor, (1 << e for e in self.edge[i : i + 3]))
            for i in range(0, len(self.edge), 3)
        ]


def make_record(P, J, tau, names):
    """Choose frames, then mark the oriented alternating circuits."""
    slots, sides, seen = [], [], set()
    for s in sorted(P):
        if s in seen:
            continue
        triple = [s, P[s], P[P[s]]]
        assert P[triple[2]] == s
        slots.extend(triple + [tau[t] for t in triple])
        sides.extend([1, -1])
        seen.update(slots[-6:])
    new = {s: i for i, s in enumerate(slots)}
    assert len(new) == len(slots) == len(P)
    for i, s in enumerate(slots):
        assert new[P[s]] == i // 3 * 3 + (i % 3 + sides[i // 3]) % 3
    # Relabel sites to avoid exposing any preferred pairing.
    order = list(range(len(sides)))
    RNG.shuffle(order)
    slots = [slots[3 * v + j] for v in order for j in range(3)]
    sides = [sides[v] for v in order]
    new = {s: i for i, s in enumerate(slots)}
    fixed = tuple(new[J[s]] for s in slots)
    match = tuple(new[tau[s]] for s in slots)
    label = [-1] * len(slots)
    mark = [None] * len(slots)
    p = 0
    for s in range(len(slots)):
        if label[s] >= 0:
            continue
        x, circuit = s, []
        while label[x] < 0:
            y = match[x]
            assert label[y] == -1 and y != x
            label[x] = label[y] = p
            circuit.append((x, y))
            x = fixed[y]
        assert x == s
        for i, (x, y) in enumerate(circuit):
            mark[x] = mark[y] = (len(circuit), i, sides[x // 3])
        p += 1
    rec = Record(sides, number(names[s] for s in slots), fixed, mark)
    assert p == len(sides) // 2
    return rec, match, label


def flags(s):
    z, a, b, c = s
    tree = packet_tree(s)
    _, names = read_ends(s, tree)
    J = suppress(z, b, tree)
    # The smaller member of a 0-pair is on the first shore in raw().
    P = {x: a[z[x]] for x in J}
    tau = {x: min(c[x], z[c[x]]) for x in J}
    return make_record(P, J, tau, names)


def cyclic(a):
    """Two signed sites with three positions, lifted by a cyclic group."""
    P, J, tau, names = {}, {}, {}, {}
    for t in range(a):
        for j in range(3):
            x, y = (1, j, t), (-1, j, (t + 1) % a)
            P[x] = (1, (j + 1) % 3, t)
            P[y] = (-1, (j - 1) % 3, y[2])
            tau[x], tau[y] = y, x
        for j, (u, v) in enumerate(
            (
                ((-1, 0, t), (-1, 1, (t + 1) % a)),
                ((1, 1, t), (1, 2, t)),
                ((-1, 2, t), (1, 0, (t - 2) % a)),
            )
        ):
            J[u], J[v] = v, u
            names[u] = names[v] = j, t
    # For this test the circuit origins and positive sides must be coherent.
    slots = [(sign, j, t) for sign in (1, -1) for t in range(a) for j in range(3)]
    idx = {x: i for i, x in enumerate(slots)}
    rec = Record(
        [1] * a + [-1] * a,
        number(names[s] for s in slots),
        tuple(idx[J[s]] for s in slots),
        [(3, j, -1 if j == 1 else 1) for _, j, _ in slots],
    )
    labels = [(t - (sign == -1) - (j > 0)) % a for sign, j, t in slots]
    return rec, tuple(idx[tau[s]] for s in slots), labels


def linear(columns, generators, prime):
    """Signature columns of a basis for the preimage of span(generators)."""
    basis, null = {}, []
    for position, col in enumerate(generators + columns):
        vector = list(col)
        u = [int(i + len(generators) == position) for i in range(len(columns))]
        for j in range(len(vector)):
            if not vector[j]:
                continue
            if j not in basis:
                a = pow(vector[j], -1, prime)
                basis[j] = ([a * x % prime for x in vector], [a * x % prime for x in u])
                break
            row, record = basis[j]
            a = vector[j]
            vector = [(x - a * y) % prime for x, y in zip(vector, row, strict=True)]
            u = [(x - a * y) % prime for x, y in zip(u, record, strict=True)]
        else:
            if any(u):
                null.append(u)
        if position + 1 == len(generators):
            dim = len(basis)
    return [
        tuple(z[i] for z in null) for i in range(len(columns))
    ], dim if generators else 0


def column(rec, slots, prime):
    vec = [0] * (max(rec.edge) + 1)
    for s in slots:
        vec[rec.edge[s]] += rec.mark[s][2] * rec.sign[s // 3]
    return tuple(x % prime for x in vec)


def refine(rec, prime=2):
    """Use only the visible record, even for signed refinement."""
    edge_groups = groups(rec.edge)
    p = number(rec.mark[edge_groups[e][0]][0] for e in range(len(edge_groups)))
    q = number(tuple(rec.mark[j : j + 3]) for j in range(0, len(rec.edge), 3))
    W = [column(rec, range(3 * v, 3 * v + 3), prime) for v in range(len(q))]
    Z = set()
    last = None
    while True:
        sig, dim = linear(W, list(Z), prime)
        state = q, p, dim
        if state == last:
            return q, p, Z
        last = state
        q = number(
            (q[v], sig[v], tuple(p[e] for e in rec.edge[3 * v : 3 * v + 3]))
            for v in range(len(q))
        )
        uf = Forest(range(len(p)))
        for members in groups(q).values():
            for j in range(3):
                slots = [3 * v + j for v in members]
                Z.add(column(rec, slots, prime))
                for s in slots:
                    uf.join(rec.edge[s], rec.edge[slots[0]])
        for z in list(Z):
            for d in set(p):
                Z.add(tuple(x if p[e] == d else 0 for e, x in enumerate(z)))
        p = number((d, uf.root(e)) for e, d in enumerate(p))


def systematic(rec, q, tau, labels):
    """Generate each systematic support and recompute its return rank."""
    W = rec.columns()
    classes = groups(q)
    cols = {c: reduce(xor, (W[v] for v in vs)) for c, vs in classes.items()}
    delta = rank(cols.values())
    assert delta == len(classes) - (len(W) - rank(W))
    assert (
        sum(bool(x) for x in cols.values()) <= 2 * max(m[0] for m in rec.mark) * delta
    )
    basis = {}
    tested = 0
    for c in sorted(classes, key=lambda c: len(classes[c])):
        x, support = cols[c], {c}
        while x:
            j = x.bit_length() - 1
            if j not in basis:
                basis[j] = x, support
                break
            z, extra = basis[j]
            x ^= z
            support ^= extra
        if x:
            continue
        tested += 1
        fixed, pending = {}, {}
        for t in support:
            for v in classes[t]:
                for s in range(3 * v, 3 * v + 3):
                    e = rec.edge[s]
                    if e in pending:
                        r = pending.pop(e)
                        fixed[s], fixed[r] = r, s
                    else:
                        pending[e] = s
        assert not pending
        slots = [3 * v + j for v in classes[c] for j in range(3)]
        uf = Forest(slots)
        for s in slots:
            r = fixed[s]
            while q[r // 3] != c:
                r = fixed[tau[r]]
            assert s != r and labels[r] == labels[s]
            uf.join(s, r)
            uf.join(s, tau[s])
        seen = {}
        for s in slots:
            assert seen.setdefault(uf.root(s), labels[s]) == labels[s]
        rows = [
            reduce(xor, (1 << uf.root(3 * v + j) for j in range(3)))
            for v in classes[c]
            if rec.sign[v] == 1
        ]
        assert rank(rows) == len(rows) == len(classes[c]) // 2
    assert len(basis) == delta
    return tested


def balanced(rec, tau, q, p, a):
    """Recover the three coarse maps and multiply the actual fibre transports."""
    fibre = groups([(c, rec.sign[v]) for v, c in enumerate(q)])
    assert all(len(vs) == a for vs in fibre.values())
    lifts = {
        (c, d, j): [3 * v + j for v in vs]
        for (c, d), vs in fibre.items()
        for j in range(3)
    }
    base = {s: key for key, vs in lifts.items() for s in vs}
    A, fixed, rot, X, Y = {}, {}, {}, {}, {}
    for key, slots in lifts.items():
        c, d, j = key
        rot[key] = c, d, (j + d) % 3
        (fixed[key],) = {base[rec.J[s]] for s in slots}
        assert key != fixed[key]
        for s in slots:
            assert base[tau[s]] == (c, -d, j)
        if d == 1:
            step = tuple(lifts[c, -1, j].index(tau[s]) for s in slots)
            assert A.setdefault(c, step) == step
        s = slots[0]
        _, i, eps = rec.mark[s]
        port = p[rec.edge[s]], i
        table = X if eps == d else Y
        assert port not in table
        table[port] = key
    assert cycles({key: rot[t] for key, t in fixed.items()}) == len(set(q)) + 2
    for D in set(p):
        length = sum(d == D for d, i in X)
        perm = list(range(a))
        for i in range(length):
            c, eps, _ = X[D, i]
            arc = A[c]
            if eps == -1:
                arc = [arc.index(t) for t in range(a)]
            before = Y[D, i]
            after = X[D, (i + 1) % length]
            assert fixed[before] == after
            J_i = [lifts[after].index(rec.J[s]) for s in lifts[before]]
            perm = [J_i[arc[t]] for t in perm]
        assert perm == list(range(a))


def validate(rec, tau, labels, q, p, Z, prime=2):
    J = rec.J
    assert all(
        J[J[s]] == s != J[s] and rec.edge[s] == rec.edge[J[s]] for s in range(len(J))
    )
    P = {s: 3 * (s // 3) + (s % 3 + rec.sign[s // 3]) % 3 for s in range(len(J))}
    assert cycles({s: P[t] for s, t in enumerate(J)}) == len(q) // 2 + 2
    uf = Forest(P)
    pi = {}
    for s, t in enumerate(tau):
        uf.join(s, P[s])
        uf.join(s, J[s])
        assert rec.sign[s // 3] == -rec.sign[t // 3] and q[s // 3] == q[t // 3]
        assert s % 3 == t % 3 and rec.mark[s] == rec.mark[t]
        assert tau[P[t]] == P[P[s]]
        assert labels[s] == labels[t] == labels[J[s]]
        assert pi.setdefault(rec.edge[s], labels[s]) == labels[s]
        k, i, eps = rec.mark[s]
        if rec.sign[s // 3] == eps:
            assert rec.mark[J[t]][:2] == (k, (i + 1) % k)
    assert uf.count == 1
    D = {}
    for e, x in pi.items():
        assert D.setdefault(x, p[e]) == p[e]
    assert len(D) == len(q) // 2
    for vec in Z:
        assert all(
            sum(x for e, x in enumerate(vec) if pi[e] == h) % prime == 0 for h in D
        )

    def projected(site, ids):
        vals = [0] * (max(ids) + 1)
        for s in range(3 * site, 3 * site + 3):
            vals[ids[s]] += rec.mark[s][2]
        return tuple(x % prime for x in vals)

    M = [projected(v, labels) for v in range(len(q)) if rec.sign[v] == 1]
    assert not any(linear(M, [], prime)[0])
    m = Counter(D.values())
    a = Counter(q[v] for v in range(len(q)) if rec.sign[v] == 1)
    coarse = [p[e] for e in rec.edge]
    M0, arrivals = [], Counter()
    for c, vs in groups(q).items():
        v = vs[0]
        M0.append(projected(v, coarse))
        ports = tuple((coarse[s], rec.mark[s]) for s in range(3 * v, 3 * v + 3))
        for u in vs:
            assert ports == tuple(
                (coarse[s], rec.mark[s]) for s in range(3 * u, 3 * u + 3)
            )
        for d, (_, i, _) in ports:
            arrivals[d, i] += a[c]
    assert all(n == m[d] for (d, i), n in arrivals.items())
    transpose = list(zip(*M0, strict=True))
    assert not any(linear(transpose, [], prime)[0])
    if len(a) == len(m):
        assert sorted(a.values()) == sorted(m.values())
        if len(set(a.values())) == 1:
            balanced(rec, tau, q, p, max(a.values()))


if __name__ == "__main__":
    stats = Counter()
    for example in (
        regina.Example3.threeSphere(),
        regina.Example3.bingsHouse(),
        regina.Example3.poincare(),
        regina.Example3.lens(11, 4),
        regina.Triangulation3.fromIsoSig("hLLMMkbdedffggabafhjmg"),
    ):
        s = raw(example)
        for _ in range(5):
            rec, tau, labels = flags(s)
            q0 = number(signatures(rec.columns()))
            assert all(q0[i // 3] == q0[t // 3] for i, t in enumerate(tau))
            stats["original supports"] += systematic(rec, q0, tau, labels)
            q, p, Z = refine(rec)
            validate(rec, tau, labels, q, p, Z)
            stats["refined supports"] += systematic(rec, q, tau, labels)
            stats["flag trees"] += 1
    for a in (2, 3, 5):
        rec, tau, labels = cyclic(a)
        old = number(signatures(rec.columns()))
        assert len(set(old)) == 1
        validate(rec, tau, labels, old, (0,) * (3 * a), set())
        for prime in sorted({2, a}):
            q, p, Z = refine(rec, prime)
            validate(rec, tau, labels, q, p, Z, prime)
            assert len(set(q)) == (a if prime == a else 1)
        stats["cyclic lifts"] += 1
    print(dict(stats))
