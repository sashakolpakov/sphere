"""Compare lifted signed turns with based returns on a q-sheet free mother."""

from itertools import pairwise, permutations, product
from math import comb
from random import Random

from verify_all_commuting_registers import based, invariants
from verify_single_group_walks import single
from verify_uniform_eight_cycle import cycles, eliminate, inv, mul


def lift(words, order, changes, alpha):
    q = len(alpha[0])
    s = len(alpha)
    ident = tuple(range(q))
    delta = [changes.get(j, ident) for j in range(sum(map(len, words)))]
    assert sum(q - cycles(h) for h in delta) == q - 1
    extra = {e: s + k + 1 for k, e in enumerate(changes)}
    modified = [[g] for g in extra.values()]
    out = []
    source = {}
    turn_link = {}
    pos = 0
    tail = []
    for w in words:
        p = []
        for j, a in enumerate(w, pos):
            p.append(a)
            if j in extra:
                p.append(extra[j])
        modified.append(p)
        left = set(range(q))
        while left:
            i = min(left)
            row = []
            while i in left:
                left.remove(i)
                for j, a in enumerate(w, pos):
                    g = abs(a) - 1
                    if a < 0:
                        i = inv(alpha[g])[i]
                    x = g * q + i
                    row.append((x + 1) if a > 0 else -x - 1)
                    source[j, i] = len(tail)
                    tail.append((j, i))
                    if a > 0:
                        i = alpha[g][i]
                    i = delta[j][i]
            out.append(row)
        pos += len(w)
    lifted_order = [[source[j, i] for j in z] for z in order for i in range(q)]
    local = {j: k for z in lifted_order for k, j in enumerate(sorted(z))}
    t, p, h = single(out, [[local[j] for j in z] for z in lifted_order])
    # Recover alpha using only turns, rotations, the prescribed base, and one dart.
    # The 2m darts are the two ports of each letter occurrence.
    letters = [a for w in words for a in w]
    pos = 0
    for w in words:
        for j, a in enumerate(w, pos):
            next_j = pos + (j + 1 - pos) % len(w)
            for i in range(q):
                x = (j, int(a > 0), i)
                y = (next_j, int(letters[next_j] < 0), delta[j][i])
                turn_link[x] = y
                turn_link[y] = x
        pos += len(w)
    rotate = {}
    for z in order:
        for a, b in zip(z, z[1:] + z[:1], strict=True):
            for i in range(q):
                rotate[a, 0, i] = b, 0, i
                rotate[b, 1, i] = a, 1, i
    names = {(0, 0, 0): 2 * source[0, 0] + int(letters[0] < 0)}
    queue = list(names)
    for a in queue:
        for g, b in ((t, rotate[a]), (p, turn_link[a])):
            v = g[names[a]]
            if b not in names:
                names[b] = v
                queue.append(b)
            assert names[b] == v
    assert len(names) == 2 * len(tail)
    decoded = {v: k for k, v in names.items()}
    for j, a in enumerate(letters):
        for i in range(q):
            assert decoded[h[names[j, 0, i]]] == (j, 1, alpha[abs(a) - 1][i])
    perms = (*alpha, *changes.values())
    assert invariants(len(perms) * q, based(perms, modified)) == invariants(s * q, out)
    return out


def chain(q, s, alpha):
    d = tuple(range(1, q)) + (0,)
    words = [[1]] + [[-a, a + 1] for a in range(1, s)] + [[-s]]
    orders = [[2 * a, 2 * a + 1] for a in range(s)]
    changes = {0: d}
    parts = (
        [mul(alpha[0], d)]
        + [mul(b, inv(a)) for a, b in pairwise(alpha)]
        + [inv(alpha[-1])]
    )
    assert mul(*parts[::-1]) == d
    if sum(q - cycles(j) for j in parts) == q - 1:
        out = lift(words, orders, changes, alpha)
        assert invariants(s * q, out) == (0, [])
        eliminate(out, s * q)
        return 1
    return 0


def main():
    rng = Random(1285)
    for q, s in [(2, 5), (3, 3), (4, 2), (5, 1)]:
        count = sum(chain(q, s, p) for p in product(permutations(range(q)), repeat=s))
        assert q * count == comb((s + 1) * q, q - 1)
    for q in range(2, 8):
        for _ in range(4):
            p = tuple(rng.sample(range(q), q))
            a = tuple(range(1, q)) + (0,)
            lift([[1], [-1, 2], [-2]], [[0, 1], [2, 3]], {0: a}, (p, inv(p)))
            changes = {}
            for j in range(1, q):
                h = list(range(q))
                h[j - 1], h[j] = j, j - 1
                changes[j] = tuple(h)
            lift([[1]] * q, [list(range(q))], changes, (p,))
    print(
        "Checked named inverse, multiple changes, signed first returns, and chain factorizations."
    )


if __name__ == "__main__":
    main()
