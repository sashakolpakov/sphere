"""Check the exact two-prefix matching count and recover inscriptions from sheet actions."""

from fractions import Fraction
from itertools import permutations
from math import comb, factorial, prod
from random import Random

from verify_fixed_knot_contact_inventory import sheet_involutions
from verify_positive_genus_hyperbolic_plat import check_monodromy, check_moving_tuple, orbits
from verify_symmetric_plat_sphere_covers import compose

if not __debug__:
    raise RuntimeError("Run without -O to enable the regression checks.")


def trie_action(flips, height):
    # Vertices use binary-heap indices. The flip is read at the input prefix.
    result = []
    for leaf in range(1 << height):
        node = 1
        target = 0
        for shift in reversed(range(height)):
            bit = (leaf >> shift) & 1
            target = 2 * target + (bit ^ flips[node - 1])
            node = 2 * node + bit
        result.append(target)
    return tuple(result)


def wire_order(order):
    height = len(order)
    return tuple(
        sum(((leaf >> (height - 1 - original)) & 1) << (height - 1 - new)
            for new, original in enumerate(order)) for leaf in range(1 << height)
    )


def check_double_cosets(height):
    leaves = 1 << height
    group = [trie_action(tuple((mask >> i) & 1 for i in range(leaves - 1)), height)
             for mask in range(1 << (leaves - 1))]
    previous = set()
    for order in permutations(range(height)):
        wire = wire_order(order)
        middles = [compose(wire, g) for g in group]
        actual = {compose(g, middle) for g in group for middle in middles}
        common = sum(1 << sum(i < letter for i in order[:place]) for place, letter in enumerate(order))
        assert len(actual) * (1 << common) == len(group) ** 2
        assert actual.isdisjoint(previous)
        previous.update(actual)
    factor = prod(sum(Fraction(1, 1 << (1 << i)) for i in range(k)) for k in range(1, height + 1))
    assert len(previous) == 2 ** (2 * (leaves - 1)) * factor
    return len(previous)


def module_rows(height, left, right, header, matching):
    leaves = 1 << height
    bank_size = 2 * leaves - 1
    modules = 2 * bank_size
    edges = [(0, 0, bank_size, 0)]
    for bank, bits in enumerate((left, right)):
        for node, bit in enumerate(bits, 1):
            base = bank * bank_size
            slots = 2 + 2 * bit + (header[node - 1] if bank == 0 else 0)
            edges.extend(((base + node - 1, 1, base + 2 * node - 1, 0),
                          (base + node - 1, slots, base + 2 * node, 0)))
    if matching is not None:
        for source, target in enumerate(matching, leaves - 1):
            edges.append((source, 8, bank_size + leaves - 1 + target, 8))

    def is_source(module):
        bank, offset = divmod(module, bank_size)
        return ((offset + 1).bit_length() - 1 + bank) % 2 == 0

    source_ids = [v for v in range(modules) if is_source(v)]
    sink_ids = [v for v in range(modules) if not is_source(v)]
    ranks = {v: rank for shore in (source_ids, sink_ids) for rank, v in enumerate(shore)}
    contacts = []
    for u, k, v, l in edges:
        assert is_source(u) != is_source(v)
        if is_source(v):
            u, k, v, l = v, l, u, k
        contacts.append((ranks[u], k, ranks[v], l))
    return sheet_involutions(len(source_ids), len(sink_ids), contacts)


def decode_rows(rows, height, with_matching):
    a, b, c = rows
    rotation = compose(b, a)
    blocks = [block for block in orbits((a, b)) if len(block) == 18]
    owner = {v: i for i, block in enumerate(blocks) for v in block}
    centre, = [v for v in range(len(a)) if v not in owner and all(row[v] != v for row in rows)]
    root_sink = b[c[b[centre]]]
    root_source = c[root_sink]
    inward = [root_source, root_sink]
    leaves = 1 << height
    bits = []
    headers = []
    ends = []
    seen = set()
    for bank in range(2):
        frontier = [inward[bank]]
        bank_bits, bank_header = [], []
        for depth in range(height + 1):
            children = []
            leaf_ends = []
            for incoming in frontier:
                node = owner[incoming]
                assert node not in seen
                seen.add(node)
                exits = {}
                v = incoming
                for slot in range(9):
                    if c[v] in owner and owner[c[v]] != node:
                        exits[slot] = c[v]
                    v = rotation[v]
                if depth == height:
                    assert set(exits) == ({0, 8} if with_matching else {0})
                    leaf_ends.append((node, owner[exits[8]] if with_matching else None))
                else:
                    long_slot, = set(exits) - {0, 1}
                    assert 2 <= long_slot <= 5
                    bit, extra = divmod(long_slot - 2, 2)
                    bank_bits.append(bit)
                    bank_header.append(extra)
                    children.extend((exits[1], exits[long_slot]))
            frontier = children
        ends.append(leaf_ends)
        assert len(bank_bits) == leaves - 1
        bits.append(tuple(bank_bits))
        headers.append(tuple(bank_header))
    assert len(seen) == len(blocks) and not any(headers[1])
    match = None
    if with_matching:
        index = {node: i for i, (node, _) in enumerate(ends[1])}
        match = tuple(index[node] for _, node in ends[0])
    return bits[0], bits[1], headers[0], match


def check_actions(height, rng, samples):
    leaves = 1 << height
    m = 4 * leaves - 2
    orders = list(permutations(range(height)))
    for _ in range(samples):
        left, right = [tuple(rng.randrange(2) for _ in range(leaves - 1)) for _ in range(2)]
        order_idx = rng.randrange(len(orders))
        header = tuple((order_idx >> i) & 1 for i in range(leaves - 1))
        match = compose(trie_action(right, height), compose(wire_order(orders[order_idx]), trie_action(left, height)))
        for edges in (match, None):
            rows = module_rows(height, left, right, header, edges)
            surplus = leaves if edges is not None else 0
            check_monodromy(rows, m, surplus)
            check_moving_tuple(rows, m + surplus)
            d = len(rows[0])
            relabel = list(range(d))
            rng.shuffle(relabel)
            renamed = []
            for row in rows:
                new = [0] * d
                for i, dest in enumerate(row):
                    new[relabel[i]] = relabel[dest]
                renamed.append(tuple(new))
            assert decode_rows(renamed, height, edges is not None) == (left, right, header, edges)


def check_catalogue(rng):
    assert 28**127 <= factorial(128)
    for _ in range(30):
        marks = [rng.randrange(28) for _ in range(127)]
        rank = 0
        for mark in marks:
            rank = rank * 28 + mark
        pool = list(range(128))
        digit_map = []
        remaining_rank = rank
        for step in reversed(range(128)):
            pos, remaining_rank = divmod(remaining_rank, factorial(step))
            digit_map.append(pool.pop(pos))
        pool = list(range(128))
        rebuilt = 0
        for step, symbol in zip(reversed(range(128)), digit_map, strict=True):
            rebuilt += factorial(step) * pool.index(symbol)
            pool.remove(symbol)
        assert rebuilt == rank
    for j in range(2, 201):
        scaffold = 4 * (1 << (j - 1).bit_length()) - 2
        assert scaffold < 8 * j
        t = j
        while comb(8*t, t-1) < t * factorial(j):
            t += 1
        # Insertion of the two fixed terminal trees maps these catalogue shapes
        # injectively into the rooted tree inventory, also before taking parity.
        m = scaffold + t
        assert comb(8*t, t-1) // t <= 2 * comb(8*m, m-2) // m


if __name__ == "__main__":
    counts = [check_double_cosets(height) for height in (1, 2, 3)]
    rng = Random(181057)
    check_catalogue(rng)
    for height, samples in ((1, 2), (2, 4), (3, 4), (4, 2)):
        check_actions(height, rng, samples)
    print(f"Exact permutation counts {counts}; 24 relabelled sheet actions passed before and after unwelding.")
