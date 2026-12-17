"""Check the nested private-height returns and the paired state words."""

from collections import Counter
from itertools import permutations
from random import Random

from cut_registered_corner_ribbon import cut_normal_ribbon
from verify_private_triple_height_ribbon import (
    build, cycles, entries, inverse, right_word, skip_zero,
)


def phases(sigma, short_partners):
    k = len(sigma)
    packets = k // 2
    assert k % 4 == 0
    blocks = [
        name
        for i in range(k)
        for name in (("A", i), ("Q", i ^ 1), ("R", sigma.index(i)))
    ]
    n = 3 * len(blocks) + 1
    guard = n - 1
    number = {b: i for i, b in enumerate(blocks)}
    successor = {"A": "Q", "Q": "R", "R": "A"}
    transport = []
    local = []
    for site in range(guard):
        block, phase = divmod(site, 3)
        role, i = blocks[block]
        dest = successor[role]
        shift = (dest == "R") - (role == "R")
        transport.append(3 * number[dest, i] + (phase + shift - 1) % 3)
        local.append(3 * block + (phase + 1) % 3)
    local = tuple([*local, guard])
    transport = tuple([*transport, guard])
    full = tuple((i + 1) % n for i in range(n))
    square = right_word(transport, full)
    root = list(range(n))
    short = {}
    other = {}
    for cycle in cycles(square):
        if len(cycle) % 2:
            shift = (len(cycle) + 1) // 2
            for s, i in enumerate(cycle):
                root[i] = cycle[(s + shift) % len(cycle)]
            continue
        assert len(cycle) == 4
        for i in cycle:
            role, j = blocks[i // 3]
            if role == "Q" and j % 2 == 0 and i % 3 == 0:
                target = short
                break
            if role == "A" and i % 3 == 0:
                target = other
                break
        else:
            raise AssertionError("Unknown four-cycle")
        place = cycle.index(i)
        target[j // 2] = cycle[place:] + cycle[:place]
    assert set(short) == set(other) == set(range(packets))
    families = ((short, short_partners, 1),
                (other, tuple(range(packets // 2, packets)), 0))
    for collection, mates, offset in families:
        for a, b in enumerate(mates):
            left, right = collection[a], collection[b]
            interleaved = [i for s in range(4)
                           for i in (left[s], right[(s + offset) % 4])]
            for s, i in enumerate(interleaved):
                root[i] = interleaved[(s + 1) % 8]
    assert right_word(root, root) == square
    assert Counter(map(len, cycles(square))) == {3: k, 4: k, 2*k+1: 1}
    phi = {"K": local, "D": tuple(root), "B": tuple(range(n)),
           "A": right_word(root, inverse(transport), inverse(local))}
    return blocks, phi, short


def check_native(sigma, short_partners, faces=False):
    k = len(sigma)
    blocks, phi, short = phases(sigma, short_partners)
    n = len(phi["D"])
    move = right_word(inverse(phi["A"]), phi["D"])
    cap_sites = []
    for orbit in cycles(move):
        if len(orbit) == 1:
            cap_sites.append(orbit)
            continue
        first = next(i for i in orbit if blocks[i // 3][0] == "A")
        start = orbit.index(first)
        orbit = orbit[start:] + orbit[:start]
        visits = [j for j, i in enumerate(orbit) if i % 3 == 2]
        if not visits:
            cap_sites.append(orbit)
        elif len(visits) == 2:
            assert visits == [0, 1]
            cap_sites.append([first])
    assert Counter(map(len, cap_sites)) == {1: k + 1, 3: k}

    def height(i):
        role, raw_index = blocks[i // 3]
        return {"A": (), "Q": (raw_index+1,), "R": (-raw_index-1,)}[role]

    def inverse_word(word):
        return tuple(-t for t in reversed(word))

    def reduce_word(*pieces):
        out = []
        for piece in pieces:
            for t in piece:
                if out and out[-1] == -t:
                    out.pop()
                else:
                    out.append(t)
        return tuple(out)

    for a, b in enumerate(short_partners):
        left, right = short[a], short[b]
        y = (k + a + 1,)
        la = [(2*a+1,), (), (2*a+2,), ()]
        lb = [(2*b+1,), (), (2*b+2,), ()]
        states = {}
        for s in range(4):
            states[left[s]] = reduce_word(inverse_word(la[s]), y, lb[s])
            states[right[s]] = reduce_word(inverse_word(lb[s]),
                                           inverse_word(y), la[(s-1) % 4])
        for i, state in states.items():
            dest = phi["D"][i]
            assert inverse_word(state) == reduce_word(height(dest), states[dest])
    if faces:
        c, _ = build(phi)
        table = entries()
        half = 60 * n
        keep = [table[d // (4*n), d % 4][0] not in (None, 3, 7)
                for d in range(half)]
        succ = skip_zero(c, keep)
        darts = sorted(succ)
        index = {v: j for j, v in enumerate(darts)}
        rotation = tuple(index[succ[v]] for v in darts)
        partner = tuple(index[(v+half) % (2*half)] for v in darts)
        unphase = inverse(phi["A"])
        curves = [tuple(index[half + 4*(2*n+unphase[v]) + 1] for v in o)
                  for o in cap_sites]
        signs = tuple(1 if i < j else -1 for i, j in enumerate(partner))
        cut_normal_ribbon(rotation, partner, signs, curves)


if __name__ == "__main__":
    for sigma in permutations(range(4)):
        check_native(sigma, (1,), faces=True)
    rng = Random(174)
    for k in (8, 12, 16):
        for _ in range(4):
            sigma = tuple(rng.sample(range(k), k))
            mates = tuple(rng.sample(range(k//4, k//2), k//4))
            check_native(sigma, mates, faces=True)
    print("Checked 36 native charts, all private caps and the paired state rows.")
