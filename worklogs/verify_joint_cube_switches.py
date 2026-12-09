"""Check the joint cube packing encoder, erasure law and physical edge readout."""

from collections import Counter, defaultdict
from itertools import product
from random import Random

from verify_binomial_cube_scaffold import check_collapse, scaffold_faces, square_corners, square_edges


def centres(k):
    mask = (1 << k) - 1
    return [v for v in range(1 << (2 * k))
            if (v & mask).bit_count() % 2 == 0 and (v >> k).bit_count() % 2 == 0]


def proposals(k, raw, shifts):
    proposed = {}
    for centre, permutation in raw.items():
        for i, target in enumerate(permutation):
            j = k + (target + shifts[centre]) % k
            corner = centre & ~(1 << i) & ~(1 << j)
            proposed[centre, i] = (corner, i, j)
    return proposed


def far_edges(centre, face):
    return tuple(edge for edge in square_edges(face)
                 if centre != edge[0] and centre != edge[0] ^ (1 << edge[1]))


def legal_layers(proposed):
    """König edge colouring by alternating two-colour paths."""
    ends = {slot: far_edges(slot[0], face) for slot, face in proposed.items()}
    loads = Counter(foot for pair in ends.values() for foot in pair)
    palette = set(range(max(loads.values())))
    incident = defaultdict(dict)
    layer = {}

    for slot, (left, right) in ends.items():
        free_left = palette - incident[left].keys()
        free_right = palette - incident[right].keys()
        shared = free_left & free_right
        if shared:
            colour = min(shared)
        else:
            a, b = min(free_left), min(free_right)
            node, step = left, b
            path = []
            while step in incident[node]:
                old = incident[node][step]
                path.append(old)
                x, y = ends[old]
                node = y if node == x else x
                step = a if step == b else b
            assert node != right
            for old in path:
                for foot in ends[old]:
                    del incident[foot][layer[old]]
            for old in path:
                layer[old] = a if layer[old] == b else b
                for foot in ends[old]:
                    incident[foot][layer[old]] = old
            colour = b
        layer[slot] = colour
        incident[left][colour] = incident[right][colour] = slot
    return layer, len(palette)


def check_round_trip(k, seed):
    rng = Random(seed)
    addresses = centres(k)
    raw = {v: tuple(rng.sample(range(k), k)) for v in addresses}
    shifts = {v: rng.randrange(k) for v in addresses}
    proposed = proposals(k, raw, shifts)
    layer, used_layers = legal_layers(proposed)
    # For these finite ranks the elementary common load bound is k.
    header = (1 << k.bit_length()) - 1
    assert used_layers <= header
    packing = set()
    for slot, (corner, i, j) in proposed.items():
        packing.add((corner | (layer[slot] << (2 * k)), i, j))
    for v, shift in shifts.items():
        for bit in range((k - 1).bit_length()):
            if shift & (1 << bit):
                j = k + bit
                corner = v & ~(1 << bit) & ~(1 << j)
                packing.add((corner | (header << (2 * k)), bit, j))

    changed = {}
    for face in packing:
        _, i, j = face
        for edge in square_edges(face):
            assert edge not in changed
            changed[edge] = i if edge[1] == j else j
    recovered = set()
    for (vertex, axis), colour in changed.items():
        i, j = sorted((axis, colour))
        recovered.add((vertex & ~(1 << i) & ~(1 << j), i, j))
    assert recovered == packing
    found_shifts = dict.fromkeys(addresses, 0)
    data = {}
    address_mask = (1 << (2 * k)) - 1
    for corner, i, j in recovered:
        copy = corner >> (2 * k)
        base_face = (corner & address_mask, i, j)
        v, = [v for v in square_corners(base_face) if v in raw]
        if copy == header:
            assert j == k + i
            found_shifts[v] |= 1 << i
        else:
            assert (v, i) not in data
            data[v, i] = j - k
    assert found_shifts == shifts
    assert {v: tuple((data[v, i] - found_shifts[v]) % k for i in range(k))
            for v in addresses} == raw
    return len(proposed), used_layers


def exhaustive_erasure_test():
    k = 2
    addresses = centres(k)
    for choices in product(range(k), repeat=len(addresses)):
        raw = {v: (entry, 1 - entry) for v, entry in zip(addresses, choices)}
        kept = Counter()
        for offsets in product(range(k), repeat=len(addresses)):
            proposed = proposals(k, raw, dict(zip(addresses, offsets)))
            occupied = Counter(edge for face in proposed.values() for edge in square_edges(face))
            for slot, face in proposed.items():
                if all(occupied[edge] == 1 for edge in square_edges(face)):
                    kept[slot] += 1
        assert len(kept) == len(addresses) * k and set(kept.values()) == {4}


def check_handle_incidence(k):
    rank = 2 * k
    order = 1 << rank
    records = []
    gray_cells = []
    gray_path = [v ^ (v >> 1) for v in range(order)]
    for a, b in zip(gray_path, gray_path[1:]):
        axis = (a ^ b).bit_length() - 1
        gray_cells.append([("spoke", a), ("spoke", b), ("old", min(a, b), axis)])
    rng = Random(7 + k)
    for v in centres(k):
        for i, target in enumerate(rng.sample(range(k), k)):
            j = k + target
            records.append([("old", v & ~(1 << i), i), ("spoke", v), ("spoke", v),
                            ("old", v & ~(1 << j), j), ("private", v, i)])
    incidence = Counter(edge for cell in records + gray_cells for edge in cell)
    for cell in records:
        assert incidence[cell[-1]] == 1
        assert cell[1] == cell[2] and cell[0] != cell[3]
        incidence.subtract(cell)
    for v, cell in zip(gray_path, gray_cells):
        assert incidence["spoke", v] == 1
        incidence.subtract(cell)
    assert not any(incidence.values())
    # One spoke to the extra vertex now extends the residual cube tree.
    old_edges = {(v, i) for v in range(order) for i in range(rank) if not v & (1 << i)}
    faces = scaffold_faces(rank)
    incident = defaultdict(set)
    for face in faces:
        for edge in square_edges(face):
            incident[edge].add(face)
    check_collapse(order, old_edges, faces, incident)


if __name__ == "__main__":
    exhaustive_erasure_test()
    print("All 16 two-direction row tuples have retention 4/16 at every raw entry.")
    for block in range(2, 7):
        check_handle_incidence(block)
        total, layers = check_round_trip(block, 104 + block)
        print(f"k={block}: recovered all {total} entries, {layers} data slices and one header.")
