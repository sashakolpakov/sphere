"""Decode marked unary/binary residual rows from r and s without f."""

from itertools import permutations, product

from verify_adaptive_cycle_certificates import compose
from verify_batched_rotation_faces import UnionFind
from verify_clock_cycle_substitution import cycles, inverse


def based_order(rotation, anchor):
    sites = []
    site = rotation[anchor]
    while site != anchor:
        sites.append(site)
        site = rotation[site]
    return sites


def rotation(blocks):
    p = [0] * sum(map(len, blocks))
    for block in blocks:
        for i, site in enumerate(block):
            p[site] = block[(i + 1) % len(block)]
    return p


def planar(r, s):
    components = UnionFind(len(r))
    for i in range(len(r)):
        components.join(i, r[i])
        components.join(i, s[i])
    count = len({components.root(i) for i in range(len(r))})
    faces = len(cycles(compose(inverse(r), s)))
    return len(cycles(r)) + len(cycles(s)) + faces == len(r) + 2 * count


def fixture(g, rows):
    """Tuples are marked consecutive tokens; 0 is the X-singleton."""
    names = list(range(2 * g + 1))
    f_cycles = [list(range(len(names)))]
    anchors = []
    for word in [[0]] + [[2 * i + 1, 2 * i + 2] for i in range(g)]:
        sites = list(range(len(names), len(names) + len(word)))
        anchors.extend(sites)
        f_cycles.append(sites)
        names.extend(word)
    skip_in, skip_out = set(), set()
    lengths = {}
    expected_chains = {}
    for tokens in rows:
        word = [x for token in tokens for x in token]
        sites = list(range(len(names), len(names) + len(word)))
        residual = [i for i, token in enumerate(tokens) if len(token) == 1 and token != (0,)]
        assert len(residual) in (1, 2)
        pos = 0
        terminal_sites = []
        for i, token in enumerate(tokens):
            if len(token) == 2:
                a, b = token
                assert a != b and a > 0 and (a - 1) // 2 == (b - 1) // 2
            if i in residual:
                start = sites[pos]
                lengths[start] = len(residual)
                terminal_sites.append((start, sites[pos - 1]))
            else:
                skip_in.add(sites[pos - 1])
                skip_out.add(sites[pos + len(token) - 1])
            pos += len(token)
        for a, (start, _) in enumerate(terminal_sites):
            expected_chains[start] = terminal_sites[(a + 1) % len(terminal_sites)][1]
        f_cycles.append(sites)
        names.extend(word)
    return (names, rotation(f_cycles), anchors, skip_in, skip_out, lengths, expected_chains)


def decode(r, s, anchors, skip_in, skip_out, lengths, seeds=()):
    """Use numeric edge IDs only; the anchor of a pole serves as its ID."""
    rev_s = inverse(s)
    black, white = {}, {}
    bypass, starts, ends = {}, {}, {}
    for e in anchors:
        b_order = [e] + based_order(r, e)
        w_order = [e] + based_order(s, e)
        for i in b_order:
            black[i] = e
        for i in w_order:
            white[i] = e
        # s is the reverse of the actual white planar rotation.
        out = [i for i in b_order if i in skip_out]
        incoming = [i for i in w_order if i in skip_in]
        assert len(out) == len(incoming)
        bypass.update(zip(incoming, out))
        starts[e] = b_order
        ends[e] = [e] + based_order(rev_s, e)
    chains = {}
    for start in lengths:
        current = start
        while current in bypass:
            current = bypass[current]
        chains[start] = current

    # A pole match gives its X-mate by swapping the black and white anchors.
    pairings = {}
    offset = {}

    def pair(b, w):
        for black_anchor, white_anchor in [(b, w), (w, b)]:
            if black_anchor in pairings:
                assert pairings[black_anchor] == white_anchor
            pairings[black_anchor] = white_anchor
            outgoing = starts[black_anchor]
            clockwise_white = [white_anchor] + list(reversed(ends[white_anchor][1:]))
            assert len(outgoing) == len(clockwise_white)
            offset.update(zip(clockwise_white, outgoing))

    for b, w in seeds:
        pair(b, w)
    for start, end in chains.items():
        if lengths[start] == 1:
            pair(black[start], white[end])
    while True:
        old = len(pairings)
        for start, end in chains.items():
            if lengths[start] == 2 and end in offset:
                partner_start = offset[end]
                assert lengths[partner_start] == 2
                pair(black[start], white[chains[partner_start]])
        if len(pairings) == old:
            break
    return chains, offset


def check(g, rows, cyclic_seed=None):
    names, f, anchors, skip_in, skip_out, lengths, expected = fixture(g, rows)
    # The input contains one singleton X-edge for the central variable.
    seeds = [(anchors[0], anchors[0])]
    if cyclic_seed is not None:
        black_anchor = next(e for e in anchors if names[e] == cyclic_seed)
        white_anchor = next(e for e in anchors if names[f[e]] == cyclic_seed)
        seeds.append((black_anchor, white_anchor))
    blocks = [[i for i, v in enumerate(names) if v == x] for x in range(2 * g + 1)]
    choices = [
        [(b[0], *tail) for tail in permutations(b[1:])]
        for b in blocks
    ]
    legal = distinct = 0
    for orders in product(*choices):
        r = rotation(orders)
        s = compose(inverse(f), compose(r, f))
        if not planar(r, s):
            continue
        chains, recovered = decode(r, s, anchors, skip_in, skip_out, lengths, seeds)
        assert chains == expected
        assert [recovered[i] for i in range(len(f))] == f
        legal += 1
        distinct += orders != tuple(tuple(b) for b in blocks)
    assert legal > 0
    return legal, distinct


if __name__ == "__main__":
    # Repeated reference, two orientations, and adjacent tokens across a cyclic seam.
    cases = [
        (1, [[(1,)]], None),
        (1, [[(0,), (1,)]], None),
        (1, [[(2, 1), (1, 2), (1,)]], None),
        (1, [[(1, 2), (1, 2), (1, 2), (1,)]], None),
        (1, [[(0,), (0,), (0,), (1,)]], None),
        (2, [[(3, 4), (1,)], [(0,), (3,)]], None),
        (2, [[(1,)], [(1,), (3,)]], None),
        (2, [[(1,), (3,)], [(1,), (4,)]], 1),
    ]
    totals = [check(*case) for case in cases]
    print("Planar rotations by case:", [n for n, _ in totals])
    print("Verified rotations:", sum(n for n, _ in totals))
    print("Different from the listed chronological order:", sum(n for _, n in totals))
