"""Read arbitrary slot digits, grafts and burst checks directly from named meridians."""

from itertools import combinations, permutations
from math import comb, factorial
from random import Random

from verify_burst_marks_on_fixed_knot_banks import encode, recover, rows as merge_rows
from verify_fixed_knot_contact_inventory import sheet_involutions
from verify_positive_genus_hyperbolic_plat import check_monodromy, check_plat, orbits
from verify_symmetric_plat_sphere_covers import compose


SLOT_PAIRS = tuple(combinations(range(1, 9), 2))


def welded_action(digits, match, graft, markers):
    shores = [0, 1]
    edges = [(0, 0, 1, 0)]

    def child(parent, slot):
        node = len(shores)
        shores.append(1 - shores[parent])
        edges.append((parent, slot, node, 0))
        return node

    digits = iter(digits)
    banks = []
    for root in (0, 1):
        layer = [root]
        while len(layer) < len(match):
            layer = [child(node, slot) for node in layer for slot in SLOT_PAIRS[next(digits)]]
        banks.append(layer)
    assert next(digits, None) is None
    for i, target in enumerate(match):
        edges.append((banks[0][i], 8, banks[1][target], 8))

    def grow(node, tree):
        for slot, branch in tree:
            grow(child(node, slot), branch)

    if graft is not None:
        grow(child(banks[0][0], 1), graft)
    for index in markers:
        child(banks[0][index], 2)
    if len(markers) % 2:
        child(banks[0][0], 3)
    ranks = {}
    for shore in (0, 1):
        ids = [i for i, side in enumerate(shores) if side == shore]
        ranks.update({node: rank for rank, node in enumerate(ids)})
    contacts = []
    for u, a, v, b in edges:
        if shores[u]:
            u, a, v, b = v, b, u, a
        assert shores[u] == 0 and shores[v] == 1
        contacts.append((ranks[u], a, ranks[v], b))
    return sheet_involutions(shores.count(0), shores.count(1), contacts), len(shores)


def read_action(action, j):
    a, b, c = action
    rotation = compose(b, a)
    modules = [part for part in orbits((a, b)) if len(part) == 18]
    owner = {point: i for i, part in enumerate(modules) for point in part}
    tripod, = (x for x in range(len(a)) if x not in owner and all(row[x] != x for row in action))
    sink = b[c[b[tripod]]]
    seen = set()

    def exits(incoming):
        node = owner[incoming]
        assert node not in seen
        seen.add(node)
        point = incoming
        result = {}
        for slot in range(9):
            if c[point] in owner and owner[c[point]] != node and slot:
                result[slot] = (point, c[point])
            point = rotation[point]
        return result

    def branch(incoming):
        return tuple((s, branch(child)) for s, (_, child) in exits(incoming).items())

    digits, tips, cuts, markers = [], [], [], []
    graft = None
    parity_pad = False
    for bank, root in enumerate((c[sink], sink)):
        layer = [root]
        while len(layer) < j:
            following = []
            for node in layer:
                ports = exits(node)
                digits.append(SLOT_PAIRS.index(tuple(ports)))
                following.extend(outgoing for _, outgoing in ports.values())
            layer = following
        bank_tips = []
        for index, node in enumerate(layer):
            ports = exits(node)
            if bank == index == 0 and 1 in ports:
                graft = branch(ports.pop(1)[1])
            if bank == 0 and 2 in ports:
                assert branch(ports.pop(2)[1]) == ()
                markers.append(index)
            if bank == index == 0 and 3 in ports:
                assert branch(ports.pop(3)[1]) == ()
                parity_pad = True
            assert set(ports) <= {8}
            bank_tips.append((owner[node], owner[ports[8][1]] if ports else None))
            if ports and (bank + j.bit_length() - 1) % 2 == 0:
                cuts.append(ports[8])
        tips.append(bank_tips)
    assert len(seen) == len(modules)
    assert parity_pad == bool(len(markers) % 2)
    target_indices = {module: i for i, (module, _) in enumerate(tips[1])}
    match = tuple(target_indices[destination] for _, destination in tips[0]) if cuts else None
    return tuple(digits), graft, tuple(markers), match, cuts


def rename(action, rng):
    names = list(range(len(action[0])))
    rng.shuffle(names)
    renamed = []
    for row in action:
        new = [0] * len(names)
        for old, destination in enumerate(row):
            new[names[old]] = names[destination]
        renamed.append(tuple(new))
    return tuple(renamed)


def unweld(action, cuts):
    a, b, c = map(list, action)
    for source_centre, sink_joint in cuts:
        fresh = len(c)
        assert c[source_centre] == sink_joint and c[sink_joint] == source_centre
        a.append(fresh)
        b.append(fresh)
        c.append(source_centre)
        c[source_centre] = fresh
        c[sink_joint] = sink_joint
    return tuple(map(tuple, (a, b, c)))


def check_cover(digits, match, graft, markers, rng):
    welded, modules = welded_action(digits, match, graft, markers)
    welded = rename(welded, rng)
    check_monodromy(welded, modules, len(match))
    check_plat(welded)
    decoded, shape, selected, former, cuts = read_action(welded, len(match))
    assert (decoded, shape, selected, former) == (digits, graft, markers, match)
    assert len(cuts) == len(match)
    repaired = rename(unweld(welded, cuts), rng)
    check_monodromy(repaired, modules, 0)
    check_plat(repaired)
    decoded, shape, selected, former, cuts = read_action(repaired, len(match))
    assert (decoded, shape, selected, former, cuts) == (digits, graft, markers, None, [])
    return decoded, selected


def unpack(number, moduli):
    digits = []
    for modulus in reversed(moduli):
        number, digit = divmod(number, modulus)
        digits.append(digit)
    assert number == 0
    return tuple(reversed(digits))


def pack(digits, moduli):
    number = 0
    for digit, modulus in zip(digits, moduli, strict=True):
        number = number * modulus + digit
    return number


def check_positional_colour(graft, rng):
    j, k = 4, 3
    inputs = list(permutations(range(j)))
    Random(0).shuffle(inputs)
    colours = {}
    for p in inputs:
        forbidden = set()
        for start in range(j - k + 1):
            for order in permutations(p[start:start + k]):
                other = p[:start] + order + p[start + k:]
                if other in colours:
                    forbidden.add(colours[other])
        colour = 0
        while colour in forbidden:
            colour += 1
        colours[p] = colour
    p = max(inputs, key=colours.__getitem__)
    position, z = divmod(colours[p], factorial(k))
    assert 0 < position < j - k + 1
    bases = [28] * (2 * j - 2)
    digits, markers = check_cover(unpack(z, bases), p, graft, (position,), rng)
    colour = markers[0] * factorial(k) + pack(digits, bases)
    for start in range(j - k + 1):
        view = list(p)
        view[start:start + k] = [None] * k
        decoded = [q for q in inputs if colours[q] == colour
                   and all(x is None or x == y for x, y in zip(view, q))]
        assert decoded == [p]


def main():
    if not __debug__:
        raise RuntimeError("Run without -O to enable the checks.")
    rng = Random(70013)
    graft = ((2, ((5, ()),)), (6, ()))
    for digit in range(28):
        markers = ((), (0,), (3,), (0, 2))[digit % 4]
        check_cover((digit,) * 6, (3, 1, 0, 2), graft if digit % 2 else None, markers, rng)
    j, k = 8, 5
    match = tuple(rng.sample(range(j), j))
    inscription = encode(match, k)
    moduli = [comb(width, width // 2) for width, _, periods in merge_rows(k)
              for _ in range(periods)]
    number = pack([x for row in inscription for x in row], moduli)
    bases = [28] * (2 * j - 2)
    recovered, _ = check_cover(unpack(number, bases), match, graft, (0,), rng)
    symbols = iter(unpack(pack(recovered, bases), moduli))
    sums = [[next(symbols) for _ in range(periods)] for _, _, periods in merge_rows(k)]
    for start in range(j - k + 1):
        damaged = list(match)
        damaged[start:start + k] = [None] * k
        assert recover(damaged, k, sums) == match
    check_positional_colour(graft, rng)
    print("60 independently renamed sheet actions passed, including positional colour recovery.")


if __name__ == "__main__":
    main()
