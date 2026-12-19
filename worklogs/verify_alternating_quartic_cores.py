"""Signed six-word dictionary and alternating quartic modular cores."""

from itertools import permutations
from random import Random

from verify_modular_core import SUPPORT, WORDS, compare, core, expand, restricted, table
from verify_nine_k33_returns import cyclic_word
from verify_two_block_five_returns import relations
from verify_uniform_eight_cycle import inv, mul, perm, transitive

RED = (4, 4, SUPPORT[4] & SUPPORT[3])
BLUE = (4, 4, SUPPORT[4] & SUPPORT[8])
SIX = ((1,), (2,), (3,), (1, -2), (1, -3), (2, -3))


def cycles(p):
    seen = set()
    for i in range(len(p)):
        if i in seen:
            continue
        row = []
        while i not in seen:
            seen.add(i)
            row.append(i)
            i = p[i]
        yield row


def test_words(rho, tau, sigma):
    n = len(rho)
    # Old positive arrows in the formal free basis, projected through the
    # three cycle hubs. All tau-spokes have been contracted.
    table = (inv(rho), tau, mul(tau, sigma))

    def old_arrow(x):
        j, i = divmod(abs(x) - 1, n)
        word = ([i + 1, -rho_inv[i] - 1], [], [n + i + 1, -n - sigma[i] - 1])[j]
        return word if x > 0 else [-a for a in reversed(word)]

    rho_inv = inv(rho)
    first_returns = relations(table, SIX)
    raw = [cyclic_word([a for x in w for a in old_arrow(x)]) for w in first_returns]

    # Mark every vertex as a cycle vertex of colour 4. We store the reverse
    # of the desired circuit order, since BC12 has coefficient -4.
    vertices = []
    for row in cycles(tau):
        vertices.append([a for i in row for a in (i + 1, n + i + 1)])
    vertices += [[-i - 1 for i in row] for row in cycles(rho)]
    vertices += [[-n - i - 1 for i in row] for row in cycles(sigma)]
    order = {-i: row[::-1] for i, row in enumerate(vertices, 1)}
    labels = {e: RED if e <= n else BLUE for e in range(1, 2 * n + 1)}
    expected = []
    masks = set()
    for r in WORDS:
        mask = r in RED[2], r in BLUE[2]
        words = restricted(order, labels, r)
        if not any(mask):
            assert not words
        elif mask not in masks:
            masks.add(mask)
            expected.extend(words)
        else:
            prior = next(s for s in WORDS if (s in RED[2], s in BLUE[2]) == mask)
            assert words == restricted(order, labels, prior)
    assert len(masks) == 3 and sorted(filter(bool, raw)) == sorted(expected)
    return order, labels


def quartic(paths, rho, tau, sigma):
    n = len(rho)
    assert all(all(len(c) == 2 for c in cycles(p)) for p in (rho, tau, sigma))
    assert transitive(rho, tau, sigma)
    old_order, old_labels = test_words(rho, tau, sigma)
    # Keep the smaller name at each suppressed pole as the positive edge.
    edge, proj, labels = {}, {}, {}
    for p, k, colour in [(rho, 1, RED), (sigma, n + 1, BLUE)]:
        for i, j in cycles(p):
            a = len(labels) + 1
            edge[k + i], edge[k + j] = a, -a
            proj[k + i], proj[k + j] = a, 0
            labels[a] = colour
    order = {v: [edge[e] for e in row] for v, row in old_order.items() if row[0] > 0}
    assert len(order) == n // 2 and len(labels) == n
    for r in WORDS:
        before = restricted(old_order, old_labels, r)
        contracted = [
            cyclic_word(
                [proj[abs(e)] * (1 if e > 0 else -1) for e in w if proj[abs(e)]]
            )
            for w in before
        ]
        assert sorted(filter(bool, contracted)) == restricted(order, labels, r)

    # Recover the three involutions from colours and turns only. The original
    # names are used here solely to compare the result under one relabelling.
    red_to_blue, tau_back = {}, {}
    for row in order.values():
        red = [x for x in row if labels[abs(x)] == RED]
        a, b = red
        tau_back[a], tau_back[b] = b, a
        for x in red:
            y = row[row.index(x) - 1]
            assert labels[abs(y)] == BLUE
            red_to_blue[x] = y
    for i in range(n):
        x = edge[i + 1]
        assert -x == edge[rho[i] + 1]
        assert tau_back[x] == edge[tau[i] + 1]
        assert -red_to_blue[x] == red_to_blue[edge[sigma[i] + 1]]

    moves, projection = expand(paths, order, labels)
    assert len(moves[0]) == 2 * n and transitive(*moves)
    rank, _, _, _ = core(moves)
    assert rank == n // 2 + 1
    compare(moves, order, labels, projection)


def doubled_flags():
    # Two tetrahedra with each face glued by identical vertex names.
    flags = list(permutations(range(4)))

    def swap(x, j):
        return x[:j] + (x[j + 1], x[j]) + x[j + 2 :]

    def D(i, a):
        side, k = divmod(a, 24)
        if i == 3:
            return (1 - side) * 24 + k
        return 24 * side + flags.index(swap(flags[k], i))

    black = [
        24 * (sum(x > y for k, x in enumerate(f) for y in f[k + 1 :]) % 2) + i
        for i, f in enumerate(flags)
    ]

    def pair(i, j):
        return tuple(black.index(D(i, D(j, a))) for a in black)

    rho, tau, sigma = pair(2, 0), pair(0, 3), pair(3, 1)
    assert (inv(rho), tau, mul(tau, sigma)) == tuple(pair(0, j) for j in (2, 3, 1))
    return rho, tau, sigma


if __name__ == "__main__":
    paths = table()
    assert RED[2] == {"AC23", "BC12", "BC23"}
    assert BLUE[2] == {"BC12", "BD02", "BD03", "BD12"}
    assert paths[RED] == (4, 3, 4) and paths[BLUE] == (4, 8, 4)
    rng = Random(61451)
    for n in range(1, 19):
        for _ in range(6):
            test_words(*(tuple(rng.sample(range(n), n)) for _ in range(3)))
    for m in range(1, 18):
        rho = perm(2 * m, *((2 * i, 2 * i + 1) for i in range(m)))
        tau = perm(2 * m, *((2 * i + 1, (2 * i + 2) % (2 * m)) for i in range(m)))
        names = rng.sample(range(2 * m), 2 * m)
        sigma = perm(2 * m, *zip(names[::2], names[1::2]))
        quartic(paths, rho, tau, sigma)
    quartic(paths, *doubled_flags())
    print(
        "Six first-return families, both suppressions, inverse naming and rank 6N+1 verified"
    )
