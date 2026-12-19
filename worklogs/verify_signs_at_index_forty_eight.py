"""Read the 48 fibre signs on literal flags and enumerate their 768-element image."""

from collections import deque
from itertools import combinations, permutations, product

from verify_six_index_forty_eight_words import flag_action
from verify_three_phase_full_contour import inverse
from verify_two_opposite_full_cycles import rows


def parity(values):
    return sum(a > b for a, b in combinations(values, 2)) % 2


def sheet_map(n, parts):
    perm = list(range(n))
    for part in parts:
        for i, j in zip(part, part[1:] + part[:1]):
            perm[i] = j
    return tuple(perm)


def sign_projection(perm, degree):
    blocks, signs = [], []
    for i in range(0, len(perm), degree):
        targets = perm[i : i + degree]
        names = {x // degree for x in targets}
        assert len(names) == 1
        blocks.append(names.pop())
        signs.append(parity([x % degree for x in targets]))
    return tuple(blocks), tuple(signs)


def enumerate_sign_action(gens):
    n = len(gens[0][0])
    identity = (tuple(range(n)), (0,) * n)
    reached = {identity}
    queue = deque(reached)
    while queue:
        p, bits = queue.popleft()
        for g, signs in gens:
            nxt = tuple(g[j] for j in p), tuple(x ^ signs[j] for x, j in zip(bits, p))
            if nxt not in reached:
                reached.add(nxt)
                queue.append(nxt)
    return reached


def read_loop(cs, order, bank, slots):
    n = len(cs[0]) // 2
    current = list(range(bank * n, (bank + 1) * n))
    white = parity(order)
    for slot in slots:
        perm = cs[order[slot]]
        if white:
            perm = inverse(perm)
        current = [perm[i] for i in current]
        white ^= 1
    assert {i // n for i in current} == {bank}
    return parity([i % n for i in current])


def check(n, k_order, u_parts):
    p = sheet_map(n, [tuple(range(n))])
    k = sheet_map(n, [k_order])
    u = sheet_map(n, u_parts)
    assert (parity(p), parity(k), parity(u)) == (1, 1, 0)
    cs = rows(p, k, u)
    generators = [sign_projection(g, n) for g in flag_action(cs)]
    coordinates = list(product(permutations(range(4)), range(2)))
    assert not any(generators[0][1] + generators[1][1])
    assert generators[2][1] == tuple(
        (1 ^ b, 0, 1, b ^ parity(lam))[lam[3]] for lam, b in coordinates
    )
    masks = set()
    for i, j in combinations(range(4), 2):
        mask = tuple(read_loop(cs, lam, b, [i, j, i, j]) for lam, b in coordinates)
        assert mask == tuple(
            int({lam[i], lam[j]} in ({0, 2}, {1, 3})) for lam, _ in coordinates
        )
        masks.add(mask)
    assert len(masks) == 3 and all(sum(bits) == 1 for bits in zip(*masks))
    assert all(read_loop(cs, lam, b, [0, 1, 2, 1, 3, 1]) for lam, b in coordinates)

    group = enumerate_sign_action(generators)
    coarse = {g for g, _ in group}
    kernel = {b for g, b in group if g == tuple(range(48))}
    mask_span = {
        tuple(sum(c * e for c, e in zip(coeffs, entry)) % 2 for entry in zip(*masks))
        for coeffs in product(range(2), repeat=3)
    }
    assert kernel == mask_span
    assert (len(coarse), len(kernel), len(group)) == (96, 8, 768)


if __name__ == "__main__":
    check(8, (0, 7, 2, 5, 1, 6, 4, 3), [(0, 2, 3), (1, 7, 4)])
    check(12, (3, 0, 9, 2, 11, 1, 7, 4, 6, 5, 10, 8), [(0, 1), (2, 3, 4, 5)])
    print(
        "Both literal flag actions give 96 block permutations, 8 sign masks and image order 768."
    )
