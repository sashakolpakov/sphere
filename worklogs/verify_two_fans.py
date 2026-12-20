"""Check the two-fan construction directly on ordered occurrences."""

from collections import Counter
from random import Random

from verify_primitive_dihedral_walk import cyclic_order


def cycles(p):
    unseen = set(p)
    while unseen:
        start = i = min(unseen)
        c = []
        while i in unseen:
            c.append(i)
            unseen.remove(i)
            i = p[i]
        assert i == start
        yield c


def inverse(p):
    return {j: i for i, j in p.items()}


def compose(*maps):
    p = maps[-1]
    for q in maps[-2::-1]:
        p = {i: q[j] for i, j in p.items()}
    return p


def successor(order):
    return dict(zip(order, order[1:] + order[:1], strict=True))


def count(p):
    return len(list(cycles(p)))


def rank(words):
    leading = {}
    for word in words:
        row = 0
        for letter in word:
            row ^= 1 << abs(letter)
        while row:
            i = row.bit_length()
            if i not in leading:
                leading[i] = row
                break
            row ^= leading[i]
    return len(leading)


def rotations(pi, tau, slots, words):
    # Each occurrence is identified by its two slots, at the two ends
    # of the same letter. Its traversal direction is specified by its start.
    turns = {}
    for word in words:
        for (_, end), (start, _) in zip(word, word[1:] + word[:1], strict=True):
            assert end not in turns and start not in turns
            turns[end], turns[start] = start, end

    rotation = {}
    for i in tau:
        incoming = [(i, -1, j) for j in reversed(range(slots[tau[i]]))]
        outgoing = [(i, 1, j) for j in range(slots[i])]
        rotation.update(successor([(i, 0, 0), *outgoing, (i, 0, 1), *incoming]))
    assert turns.keys() == rotation.keys()
    for x, y in rotation.items():
        u, s, j = x
        v, t, k = y
        assert rotation[tau[v], -t, k] == (tau[u], -s, j)
    assert len(tau) - len(turns) // 2 + count(compose(rotation, turns)) == 2
    # Primary edges alone are the prescribed connected local cycle.
    for i in range(2 * len(pi)):
        assert turns[i, 0, 1] == ((i + 1) % (2 * len(pi)), 0, 0)


def check_lift(m, words):
    assert cyclic_order(set(range(1, m + 1)), words[:]) == 2
    rels = [(1,)]
    for word in words:
        for start in [0, 1]:
            sheet = start
            lifted = []
            for x in word:
                tail = sheet if x > 0 else 1 - sheet
                lifted.append(x + tail * m if x > 0 else x - tail * m)
                sheet = 1 - sheet
            assert sheet == start
            rels.append(tuple(lifted))
    assert cyclic_order(set(range(1, 2 * m + 1)), rels) == 1


def check_uniform(h, leaves, tau, projected, passes):
    first = [h] + leaves
    second = sorted((tau[x] for x in first), key=lambda x: (x - tau[h]) % len(tau))
    fwd = dict(zip(first, second, strict=True))
    lam = {h: h, **projected}
    partial = {i: inverse(fwd)[i] for i in set(first) & set(second)}
    paired = {i: tau[i] if tau[i] in fwd else i for i in first}
    f = compose(lam, paired)
    if not passes:
        return
    # Reconstruct the omitted arrows without using the unknown pairing.
    for start in set(first) - set(partial.values()):
        i = start
        while i in partial:
            i = partial[i]
        partial[i] = start
    assert partial == f
    assert compose(f, paired) == lam
    assert compose(fwd, lam) == {i: tau[i] for i in first}
    for orbit in cycles(f):
        assert sum(paired[i] == i for i in orbit) <= 1
        stack = []
        for i in orbit:
            if paired[i] == i:
                continue
            if stack and stack[-1] == paired[i]:
                stack.pop()
            else:
                stack.append(i)
        assert not stack


def check_exchange(h, tau, weights, leaves, other, passes):
    one = [(i, j) for i in leaves for j in range(weights[i])]
    two = [(i, j) for i in other for j in range(weights[i])]
    loc = inverse(dict(enumerate(two)))
    lam = {i: loc[x] for i, x in enumerate(one)}
    size = len(lam)
    ends = {i: x for i, (x, j) in enumerate(one) if j == weights[x] - 1}
    beta = {}
    for cycle in cycles(lam):
        marked = [ends[i] for i in cycle if i in ends]
        if marked:
            beta.update(successor(marked))
    kappa = compose(inverse(successor(other)), successor(leaves))
    shift = successor(list(range(size)))
    ext = {i: inverse(ends)[kappa[ends[i]]] if i in ends else i for i in lam}
    assert compose(inverse(shift), lam, shift) == compose(lam, ext)
    assert count(beta) == count(compose(beta, kappa))
    if passes:
        assert count(beta) >= len(tau) // 2 - 1
        if len(leaves) == len(tau) // 2 - 1:
            assert len({(lam[i] - i) % size for i in lam}) == 1
    if len(leaves) == len(tau) - 1:
        assert count(kappa) <= 3
        if passes:
            unknown = set(leaves)
            components = 0
            while unknown:
                todo = [min(unknown)]
                components += 1
                while todo:
                    i = todo.pop()
                    if i in unknown:
                        unknown.remove(i)
                        todo.extend([beta[i], kappa[i]])
            defect = len(leaves) + 2 * components - 2 * count(beta) - count(kappa)
            assert defect in (0, 2, 4)
    if len(set(weights.values())) == 1:
        projected = dict(zip(other, leaves, strict=True))
        # A source block goes to its position in the other list.
        check_uniform(h, leaves, tau, projected, passes)
    return [[one[t][0] for t in c] for c in cycles(lam)]


def check(pi, h, weights, lift=False):
    m = len(pi)
    tau = {}
    labels = {}
    for i, j in enumerate(pi):
        a, b = 2 * i, 2 * j + 1
        tau[a], tau[b] = b, a
        labels[a], labels[b] = i + 1, -i - 1
    order = list(cycles({i: (pi[pi[i]] + 1) % m for i in range(m)}))
    assert len(order) == 1
    assert h not in weights and min(weights.values()) > 0
    size = sum(weights.values())
    slots = {i: weights.get(i, 0) for i in tau}
    slots[h] = size
    leaves = sorted(weights, key=lambda i: (i - h) % (2 * m))
    other = sorted(weights, key=lambda i: (tau[i] - tau[h]) % (2 * m))
    tokens = []
    for i in order[0]:
        for j, k in ((i, 0), (pi[i], 1)):
            tokens.append(((2 * j, 0, k), (tau[2 * j], 0, k)))
    walks = [tokens]
    plus = [(i, s) for i in leaves for s in range(weights[i])]
    minus = [(tau[i], s) for i in other for s in range(weights[i])]
    leaf_at = {size - 1 - j: v for j, v in enumerate(plus)}
    hub_at = {v: size - 1 - j for j, v in enumerate(minus)}
    unused = set(plus)
    while unused:
        start = (i, s) = min(unused)
        word = []
        while (i, s) in unused:
            unused.remove((i, s))
            u = tau[i]
            r = hub_at[u, s]
            word.extend([((i, 1, s), (u, -1, s)), ((tau[h], -1, r), (h, 1, r))])
            i, s = leaf_at[r]
        assert (i, s) == start
        walks.append(word)
    rotations(pi, tau, slots, walks)
    words = [tuple(labels[entry[0]] for entry, _ in word) for word in walks]
    passes = rank(words) == m - 1
    visits = check_exchange(h, tau, weights, leaves, other, passes)

    def canonical(word):
        return min(word[t:] + word[:t] for t in range(len(word)))

    expected = Counter(
        canonical(tuple(x for i in c for x in (labels[i], -labels[h]))) for c in visits
    )
    assert expected == Counter(canonical(w) for w in words[1:])
    if lift:
        check_lift(m, words)


if __name__ == "__main__":
    check(tuple(range(5)), 0, {2: 2, 4: 1, 7: 3, 9: 2}, lift=True)
    check(tuple(range(5)), 0, {2: 1, 4: 1, 7: 1, 9: 1}, lift=True)
    check(tuple(range(5)), 0, {i: 1 for i in range(1, 10)})
    check((1, 2, 3, 4, 0), 2, {i: i + 1 for i in range(10) if i != 2})
    check((1, 0, 3, 2, 4), 0, {i: 1 for i in range(1, 10)})
    rng = Random(14671)
    for m in (5, 8, 11, 16):
        pi = list(range(m))
        rng.shuffle(pi)
        # An involution ensures the single primary word condition.
        involution = list(range(m))
        for i, j in zip(pi[::2], pi[1::2]):
            involution[i], involution[j] = j, i
        for h in (0, 1, 2 * m - 1):
            for mode in ("uniform", "weighted"):
                weights = {
                    i: (2 if mode == "uniform" else rng.randint(1, 4))
                    for i in range(2 * m)
                    if i != h
                }
                check(involution, h, weights)
                check(involution, h, {i: w for i, w in weights.items() if i % 5})
    print("Verified the two fans, the C2 lift and the slot return identities.")
