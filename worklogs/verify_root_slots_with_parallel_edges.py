"""Check two typed child slots including a donor's attachment root and parallel edges."""

from collections import defaultdict
from itertools import combinations, pairwise, permutations, product
from random import Random

from verify_double_colour_black_splices import cross_polytope
from verify_edge_orbit_sphere_registration import triangulation
from verify_invariant_sphere_atom_relays import station_form
from verify_odd_return_sphere_doubles import rooted_pair
from verify_repeated_station_splices import components, neighbours, swap, union
from verify_zero_cost_odd_return_welds import cuts, sphere

PARTITIONS = tuple(combinations((0, 2, 3), 2))


def sep_data(pair, only_same=False):
    adj = neighbours(pair)
    result = {}
    for cc in components(adj, range(len(adj))):
        start = min(cc)
        signs = {start: 1}
        queue = [start]
        for i in queue:
            for j in adj[i]:
                if j not in signs:
                    signs[j] = -signs[i]
                    queue.append(j)
                assert signs[j] == -signs[i]
        for x, y in combinations(sorted(cc), 2):
            if only_same and signs[x] != signs[y]:
                continue
            pieces = components(adj, cc - {x, y})
            if len(pieces) == 1:
                continue
            assert len(pieces) == 2
            parts = []
            for i in (x, y):
                own = next(z for z in pieces if adj[i][1] in z)
                parts.append(tuple(d for d in (0, 2, 3) if adj[i][d] not in own))
            if signs[x] == signs[y]:
                assert parts[0] == parts[1]
            result[x, y] = parts
    return result


def allowed(pair, root=0):
    adj = neighbours(pair)[root]
    forbidden = {
        parts[(x, y).index(root)]
        for (x, y), parts in sep_data(pair).items()
        if root in (x, y)
    }
    return [
        s
        for s in PARTITIONS
        if s not in forbidden
        and len({adj[i] for i in s}) == 2
        and len({adj[i] for i in range(4) if i not in s}) == 2
    ]


def site_codes(available, parent):
    n = len(available)
    patterns = []
    for occupied in ((), (0,), (1,), (0, 1)):
        used = len(occupied)
        full_count = sum(len(a) == 3 for a in available[used:])
        if used <= n and (used == n or full_count):
            for bits in product((0, 1), repeat=max(0, full_count - 1)):
                patterns.append((occupied + tuple(range(2, 2 + n - used)), bits))
    choices = []
    for rank in range(n + 1) if parent is not None else (None,):
        for word in product(*available):
            full = word if rank is None else word[:rank] + (parent,) + word[rank:]
            if all(a != b for a, b in pairwise(full)):
                choices.append((rank, word))
    assert len(choices) >= len(patterns)
    return dict(zip(patterns, choices))


def check(tree, inputs, seed, native=False, payload=None):
    payload = {} if payload is None else payload
    rng = Random(seed)
    original = inputs[0]
    offsets = [0]
    for pair in inputs[1:]:
        offsets.append(len(original[0]))
        original = union(original, pair)
    events = list(range(1, len(inputs)))
    by_site = defaultdict(dict)
    for child, (p, site, slot) in enumerate(tree, 1):
        by_site[p, site][slot] = child
    labels = {}
    order = defaultdict(list)
    good = [allowed(p) for p in inputs]
    assert min(map(len, good)) >= 2
    for p in range(len(inputs)):
        for (piece, site), children in list(by_site.items()):
            if piece != p:
                continue
            own = labels[p] if (p > 0 and site == 0) else None
            slots = tuple(sorted(children))
            outgoing = [children[x] for x in slots]
            coding = site_codes([good[x] for x in outgoing], own)
            word_roots = sum(len(good[children[k]]) == 3 for k in slots if k >= 2)
            bits = payload.get((p, site), (0,) * max(0, word_roots - 1))
            rank, word = coding[slots, bits]
            labels.update(zip(outgoing, word))
            order[p, site] = outgoing[:]
            if rank is not None:
                order[p, site].insert(rank, p)
    for child in events:
        if all(child not in group for (p, _), group in order.items() if p == child):
            order[child, 0].append(child)
    pred = defaultdict(set)
    for group in order.values():
        for a, b in pairwise(group):
            pred[b].add(a)
    ready_done = set()
    pair = original
    positions = {c: (offsets[p] + i, offsets[c]) for c, (p, i, _) in enumerate(tree, 1)}
    while len(ready_done) < len(events):
        ready = [i for i in events if i not in ready_done and pred[i] <= ready_done]
        event = rng.choice(ready)
        x, y = positions[event]
        assert labels[event] in allowed(pair, y)
        pair = swap(pair, x, y, labels[event])
        ready_done.add(event)
        expected = {
            positions[i]
            for i in ready_done
            if all(
                next(j for j in reversed(group) if j in ready_done) == i
                for group in order.values()
                if i in group
            )
        }
        assert set(sep_data(pair, True)) == expected
    assert not cuts(pair)
    if native:
        terminal = ((1, 2, 0), (1, 2, 0))
        assert sphere(swap(union(terminal, pair), 0, 3, (0, 2)))
    key = rooted_pair(*pair, 0)
    removed = []
    key_to_id = {v: k for k, v in positions.items()}
    while exposed := sep_data(pair, True):
        hubs = rng.choice(sorted(exposed))
        parent_label = exposed[hubs][0]
        event = key_to_id[hubs]
        assert parent_label == labels[event]
        removed.append(event)
        pair = swap(pair, *hubs, parent_label)
    assert pair == original
    for group in order.values():
        assert [i for i in removed if i in group] == list(reversed(group))
    for (piece, site), children in by_site.items():
        own = piece if piece and site == 0 else None
        sequence = list(reversed([i for i in removed if i in order[piece, site]]))
        rank = sequence.index(own) if own is not None else None
        outgoing = [i for i in sequence if i != own]
        coding = site_codes(
            [good[x] for x in outgoing], labels[own] if own is not None else None
        )
        reverse = {v: k for k, v in coding.items()}
        decoded_slots, decoded_bits = reverse[rank, tuple(labels[i] for i in outgoing)]
        assert decoded_slots == tuple(sorted(children))
        assert decoded_bits == payload.get((piece, site), (0,) * len(decoded_bits))
    return key


def main():
    doubled = ((0, 1, 2, 3), (0, 1, 2, 3), (1, 0, 3, 2), (2, 3, 0, 1))
    with_opposite = (
        (1, 0, 2, 3, 4, 6, 5, 8, 7),
        (2, 3, 1, 0, 4, 8, 7, 6, 5),
        (5, 2, 1, 4, 3, 0, 6, 7, 8),
        (6, 4, 3, 2, 1, 7, 5, 0, 8),
    )
    assert triangulation(doubled).isSphere() and triangulation(with_opposite).isSphere()
    both = []
    for base in (doubled, with_opposite):
        group = []
        for p in permutations(range(4)):
            pair = station_form(tuple(base[i] for i in p))
            label = tuple(allowed(pair))
            if all(tuple(allowed(q)) != label for q in group):
                group.append(pair)
        assert len(group) == 3
        both.append(group)
    first, second = both
    assert (
        not sep_data(first[0]) and sep_data(second[0]) and not sep_data(second[0], True)
    )
    tree = [(0, 0, 0), (1, 0, 0), (1, 0, 1), (2, 0, 1), (3, 0, 0), (1, 1, 0), (1, 1, 1)]
    inputs = [
        first[0],
        second[1],
        first[2],
        first[1],
        first[0],
        second[0],
        first[2],
        first[1],
    ]
    for seed in (4, 19):
        check(tree, inputs, seed, True)
    full = station_form(cross_polytope())
    assert len(allowed(full)) == 3
    mixed = [(0, 1, 0), (0, 1, 2), (0, 1, 3), (1, 0, 1), (1, 0, 2), (1, 0, 3)]
    check(mixed, [first[0], first[1], full, full, second[1], full, full], 27, True)
    mixed_keys = {
        check(
            mixed,
            [first[0], first[1], full, full, second[1], full, full],
            27,
            payload={(0, 1): (a,), (1, 0): (b,)},
        )
        for a, b in product((0, 1), repeat=2)
    }
    assert len(mixed_keys) == 4
    for n in range(1, 7):
        for sets in product((PARTITIONS, PARTITIONS[:2], PARTITIONS[1:]), repeat=n):
            for incoming in (None, *PARTITIONS):
                site_codes(sets, incoming)
    small = 0
    for i in range(3):
        for j in range(3):
            pieces = [first[0], first[i], first[j]]
            outputs = {check([(0, 0, 0), (1, 0, slot)], pieces, 17) for slot in (0, 1)}
            assert len(outputs) == 2
            small += len(outputs)
    print(
        "root-slot comparisons",
        small,
        "nested opposite-shore/double-neighbour tests",
        2,
    )


if __name__ == "__main__":
    main()
