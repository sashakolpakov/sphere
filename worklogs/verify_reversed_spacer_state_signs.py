"""Check numerical root addresses and four-cycle state words against the native rows."""

from itertools import permutations, product
from random import Random

from verify_private_triple_height_ribbon import build, cycles, inverse, right_word
from verify_private_triple_two_arm_addresses import trace


def verify(order, offsets):
    m = len(order)
    sites = []
    for i in range(2 * m):
        sites.append(("G", i, 0))
        blocks = (("Q", i), ("A", i)) if i < m else (("R", i - m),)
        for block, j in blocks:
            sites.extend((block, j, phase) for phase in range(3))
    index = {site: i for i, site in enumerate(sites)}
    n = len(sites)
    clock = tuple((i + 1) % n for i in range(n))
    local, transport = [], []
    for block, i, f in sites:
        if block == "G":
            local.append(index["G", (i + 1) % (2 * m), 0])
            transport.append(index["G", (i + m) % (2 * m), 0])
        else:
            local.append(index[block, i, (f + 1) % 3])
            next_block = {"A": "Q", "Q": "R", "R": "A"}[block]
            transport.append(index[next_block, i, f])
    assert right_word(local, transport) == right_word(transport, local)
    square = right_word(transport, inverse(local), clock)
    root = list(range(n))
    header = 3 * m + 1
    height = [() if block == "A" else (header,) for block, _, _ in sites]
    state = {}

    def invert(word):
        return tuple(-x if abs(x) <= m else x for x in reversed(word))

    def reduce_word(*pieces):
        out = []
        for piece in pieces:
            for x in piece:
                if out and invert((x,))[0] == out[-1]:
                    out.pop()
                else:
                    out.append(x)
        return tuple(out)

    for orbit in cycles(square):
        if len(orbit) % 2 == 0:
            continue
        for j, u in enumerate(orbit):
            root[u] = orbit[(j + (len(orbit) + 1) // 2) % len(orbit)]
        u = next(j for j in orbit if sites[j][0] == "A")
        _, i, f = sites[u]
        state[u] = (m * f + i + 1, header) if f else (header + i + 1,)
        for _ in orbit:
            v = root[u]
            word = reduce_word(invert(height[v]), invert(state[u]))
            if v in state:
                assert state[v] == word
            state[v] = word
            u = v

    for i, j in enumerate(order):
        source = index["G", (i + 1) % (2 * m), 0]
        target = index["G", (m + j + 1) % (2 * m), 0]
        red, blue = index["R", i, 0], index["Q", j, 0]
        assert (square[source], square[red]) == (red, source)
        assert (square[target], square[blue]) == (blue, target)
        orbit = (source, blue, red, target) if offsets[i] else (source, target, red, blue)
        y = i + 1
        words = ((y,), (header, -y), (header, y, header), (-y, header))
        for a, b, word in zip(orbit, orbit[1:] + orbit[:1], words):
            root[a], state[a] = b, word
    assert right_word(root, root) == square
    assert sorted(map(len, cycles(root))) == [1] * m + [3] * (2 * m) + [4] * m
    phase = {"K": local, "D": root, "A": right_word(root, inverse(transport)),
             "B": tuple(range(n))}
    assert right_word(inverse(root), phase["A"], local) == right_word(inverse(transport), local)
    for u, v in enumerate(root):
        assert invert(state[u]) == reduce_word(height[v], state[v])

    rows = build(phase)[1]
    values = {}
    for u in range(n):
        z, h, next_h = state[u], height[u], height[phase["A"][u]]
        words = (h, z, reduce_word(next_h, invert(z)), (), next_h, z, reduce_word(h, z),
                 (), z, invert(z), next_h, invert(next_h), z, h)
        for edge, word in enumerate(words):
            values[edge * n + u] = word
            moving = [j for j, x in enumerate(word) if abs(x) <= m]
            if moving:
                assert len(moving) == 1
                assert all(x == header or j == moving[0] for j, x in enumerate(word))
    for row in rows:
        assert not reduce_word(*(values[x] if sign > 0 else invert(values[x]) for x, sign in row))


if __name__ == "__main__":
    trace()
    cases = 0
    for m in (1, 2, 3):
        for order in permutations(range(m)):
            for offsets in product((False, True), repeat=m):
                verify(order, offsets)
                cases += 1
    rng = Random(310517)
    for m in (4, 7, 11):
        verify(rng.sample(range(m), m), [rng.randrange(2) for _ in range(m)])
        cases += 1
    print(f"Checked {cases} reversed-spacer orders and offset vectors against their raw square rows.")
