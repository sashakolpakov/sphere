"""Exact checks for balanced prefix flows on the adjacent-bit clock.

There are 2**(d+1) numbered wires.  At stage j, a wire with bits
(j,j+1)=(1,0) sends a prefix to the front of the wire with these bits
interchanged.  The script checks the stage-reversing colour inverse,
slab divergence fibres, stock estimates, and the run-count readout.

The final regression uses two tokens per colour and independent binary
circulations in three-stage blocks.  It recovers all bits from the plain
permutation after removing the permanent bottom anchors, and from a
rooted perfect matching with no colour names.  All square bits are
exhausted through depth six; depth seven tests 156 explicit coexistence
patterns, and depth ten tests four dense/empty patterns.  Only the small
depths are quotiented exhaustively by the dihedral action.

Nontrivial small fixtures use an explicitly larger starting stock and
independently chosen D: the asymptotic choice floor(d/(8*ceil(log2 d)))
is zero at small widths.  Large-parameter inequalities are checked
without constructing their exponentially many wires.  These are exact
combinatorial tests, not triangulation or sphere-recognition tests.

Run: python3 -B worklogs/verify_clock_flow_ribbon.py
Optional: --depth 3 --slab 3 --amplitude 1 --stock 12 --cap 100000
The optional exhaustive test refuses a population larger than --cap.
Standard library only; no files are written.
"""

from __future__ import annotations

import argparse
import json
from collections import Counter, defaultdict
from dataclasses import dataclass
from itertools import combinations, groupby, pairwise, product
from math import ceil, log, log2


def gate_list(depth):
    """Bits are read low to high: donor 10 has integer two-bit value 1."""
    return tuple(
        (j, x, x ^ (3 << j))
        for j in range(depth)
        for x in range(1 << (depth + 1))
        if (x >> j) & 3 == 1
    )


@dataclass(frozen=True)
class Clock:
    depth: int
    slab: int
    amplitude: int
    stock: int

    def __post_init__(self):
        assert self.depth >= 1 and self.slab >= 1
        assert self.amplitude >= 0 and self.stock > 0
        assert self.stock > (self.slab + 2) * self.amplitude

    @property
    def width(self):
        return 1 << (self.depth + 1)

    @property
    def gates(self):
        return gate_list(self.depth)


def divergences(clock, values):
    """Incoming minus outgoing values, independently at every slab/wire."""
    assert len(values) == len(clock.gates)
    rows = [[0] * clock.width for _ in range(ceil(clock.depth / clock.slab))]
    for value, (j, donor, receiver) in zip(values, clock.gates):
        rows[j // clock.slab][donor] -= value
        rows[j // clock.slab][receiver] += value
    return tuple(value for row in rows for value in row)


def direct_vertex_divergences(clock, values):
    """Separate per-vertex sum, without updating an edge-incidence array."""
    return tuple(
        sum(
            value * ((receiver == x) - (donor == x))
            for value, (j, donor, receiver) in zip(values, clock.gates)
            if j // clock.slab == slab
        )
        for slab in range(ceil(clock.depth / clock.slab))
        for x in range(clock.width)
    )


def cycle_rank(clock):
    """Nullity of the slab incidence matrices, using component counts."""
    answer = 0
    for slab in range(ceil(clock.depth / clock.slab)):
        parent = list(range(clock.width))

        def root(x, parent=parent):
            while parent[x] != x:
                parent[x] = parent[parent[x]]
                x = parent[x]
            return x

        edges = 0
        for j, donor, receiver in clock.gates:
            if j // clock.slab == slab:
                edges += 1
                parent[root(donor)] = root(receiver)
        components = len({root(x) for x in range(clock.width)})
        answer += edges - clock.width + components
    return answer


def check_clock(clock):
    gates = clock.gates
    assert len(gates) == clock.width * clock.depth // 4
    for x in range(clock.width):
        roles = [
            (receiver == x) - (donor == x)
            for _, donor, receiver in gates
            if x in (donor, receiver)
        ]
        assert all(a == -b for a, b in pairwise(roles))
        assert sum(roles) == ((x >> clock.depth) & 1) - (x & 1)


def run_count(stacks):
    return sum(sum(1 for _ in groupby(stack)) for stack in stacks)


def execute(clock, eta):
    """Execute flows and check literal stocks and untouched colour bits."""
    assert all(abs(x) <= clock.amplitude for x in eta)
    assert not any(divergences(clock, eta))
    stacks = [[x] * clock.stock for x in range(clock.width)]
    baseline = [clock.stock] * clock.width
    remainder = [0] * clock.width
    minimum = maximum = clock.stock
    bound = (clock.slab + 2) * clock.amplitude
    old_slab = 0
    for number, (e, (j, donor, receiver)) in enumerate(zip(eta, clock.gates), 1):
        slab = j // clock.slab
        if slab != old_slab:
            assert not any(remainder)
            old_slab = slab
        # Every previous stage changes only bits at most j.
        assert all(
            (colour >> (j + 1)) == (donor >> (j + 1)) for colour in stacks[donor]
        )
        assert all(
            (colour >> (j + 1)) == (receiver >> (j + 1)) for colour in stacks[receiver]
        )
        amount = 2 * clock.amplitude + e
        assert clock.amplitude <= amount <= 3 * clock.amplitude
        assert len(stacks[donor]) > amount
        packet = stacks[donor][:amount]
        del stacks[donor][:amount]
        stacks[receiver][:0] = packet
        baseline[donor] -= 2 * clock.amplitude
        baseline[receiver] += 2 * clock.amplitude
        remainder[donor] -= e
        remainder[receiver] += e
        for x in (donor, receiver):
            assert len(stacks[x]) == baseline[x] + remainder[x]
            assert abs(baseline[x] - clock.stock) <= 2 * clock.amplitude
            assert abs(remainder[x]) <= clock.slab * clock.amplitude
            assert abs(len(stacks[x]) - clock.stock) <= bound
            assert stacks[x][-1] == x, "the original bottom anchor moved"
            minimum = min(minimum, len(stacks[x]))
            maximum = max(maximum, len(stacks[x]))
        assert run_count(stacks) <= clock.width + number
    assert not any(remainder)
    sizes = tuple(
        clock.stock + 2 * clock.amplitude * (((x >> clock.depth) & 1) - (x & 1))
        for x in range(clock.width)
    )
    assert tuple(map(len, stacks)) == sizes
    assert Counter(colour for stack in stacks for colour in stack) == Counter(
        {x: clock.stock for x in range(clock.width)}
    )
    return tuple(map(tuple, stacks)), (minimum, maximum)


def recover(clock, terminal):
    """Read unknown amounts from colours; never consult the source flow."""
    return reverse_flow(clock.depth, clock.stock, terminal)


def reverse_flow(depth, stock, terminal):
    """The colour decoder needs no knowledge of the permitted flow family."""
    stacks = list(map(list, terminal))
    recovered = []
    for j, donor, receiver in reversed(gate_list(depth)):
        row = stacks[receiver]
        amount = 0
        while amount < len(row) and ((row[amount] >> (j + 1)) & 1) == 0:
            amount += 1
        assert amount < len(row)
        assert all(((x >> (j + 1)) & 1) == 1 for x in row[amount:])
        assert all(((x >> (j + 1)) & 1) == 0 for x in stacks[donor])
        packet = row[:amount]
        del row[:amount]
        stacks[donor][:0] = packet
        recovered.append(amount)
    assert stacks == [[x] * stock for x in range(1 << (depth + 1))]
    return tuple(reversed(recovered))


def restore_names_from_anchors(clock, word):
    """Rooted expanded word only: row ends recover ALL original colour names."""
    rows, cursor = [], 0
    for x in range(clock.width):
        size = clock.stock + 2 * clock.amplitude * (((x >> clock.depth) & 1) - (x & 1))
        rows.append(tuple(word[cursor : cursor + size]))
        cursor += size
    assert cursor == len(word) == clock.width * clock.stock
    anchors = [row[-1] for row in rows]
    assert len(set(anchors)) == clock.width
    names = {symbol: x for x, symbol in enumerate(anchors)}
    assert set(word) == set(names)
    return tuple(tuple(names[symbol] for symbol in row) for row in rows)


def anonymous_necklace(word):
    """Forget colour names, all positive run lengths, root and orientation."""
    word = tuple(x for x, _ in groupby(word))
    if len(word) > 1 and word[0] == word[-1]:
        word = word[:-1]

    def rename(row):
        names = {}
        return tuple(names.setdefault(x, len(names)) for x in row)

    return min(
        rename(row[i:] + row[:i]) for row in (word, word[::-1]) for i in range(len(row))
    )


def verify_readout(clock, terminal):
    flat = tuple(x for row in terminal for x in row)
    runs = [(x, sum(1 for _ in group)) for x, group in groupby(flat)]
    assert len(runs) <= clock.width + len(clock.gates)
    names = []
    for colour, _ in runs:
        if colour not in names:
            names.append(colour)
    assert len(names) == clock.width
    encoded = tuple((names.index(x), length) for x, length in runs)
    assert tuple(names[x] for x, length in encoded for _ in range(length)) == flat
    # The fixed size vector recovers row boundaries from the expanded word.
    cursor, rows = 0, []
    for x in range(clock.width):
        size = clock.stock + 2 * clock.amplitude * (((x >> clock.depth) & 1) - (x & 1))
        rows.append(flat[cursor : cursor + size])
        cursor += size
    assert tuple(rows) == terminal and cursor == len(flat)
    # A known root and positive run lengths suffice; no arbitrary alphabet
    # permutation must be guessed.  The affine renaming is deliberately
    # unrelated to either stage bits or first-occurrence naming.
    renamed_flat = tuple((5 * x + 7) % clock.width for x in flat)
    assert restore_names_from_anchors(clock, renamed_flat) == terminal
    coarse = tuple(x for x, _ in runs)
    canonical = anonymous_necklace(coarse)
    renamed = tuple(clock.width - 1 - x for x in coarse)
    assert anonymous_necklace(renamed[1:] + renamed[:1]) == canonical
    assert anonymous_necklace(coarse[::-1]) == canonical
    return canonical


def exhaustive_fibre(clock, cap):
    """Enumerate all z, then execute EVERY member of one largest fibre."""
    check_clock(clock)
    population = (clock.amplitude + 1) ** len(clock.gates)
    if population > cap:
        raise ValueError(f"population {population} exceeds --cap {cap}")
    fibres = defaultdict(list)
    for values in product(range(clock.amplitude + 1), repeat=len(clock.gates)):
        signature = divergences(clock, values)
        assert signature == direct_vertex_divergences(clock, values)
        fibres[signature].append(values)
    largest = max(fibres.values(), key=len)
    assert len(largest) * len(fibres) >= population
    assert len(fibres) <= (2 * clock.slab * clock.amplitude + 1) ** (
        clock.width * ceil(clock.depth / clock.slab)
    )
    if cycle_rank(clock) == 0:
        assert len(largest) == 1
    reference = largest[0]
    outputs, necklaces = set(), set()
    for values in largest:
        eta = tuple(a - b for a, b in zip(values, reference))
        terminal, _ = execute(clock, eta)
        assert recover(clock, terminal) == tuple(2 * clock.amplitude + x for x in eta)
        outputs.add(terminal)
        necklaces.add(verify_readout(clock, terminal))
    assert len(outputs) == len(largest)
    return {
        "depth": clock.depth,
        "slab": clock.slab,
        "D": clock.amplitude,
        "stock": clock.stock,
        "assignments": population,
        "fibres": len(fibres),
        "largest_fibre": len(largest),
        "slab_cycle_rank": cycle_rank(clock),
        "largest_fibre_anonymous_outputs": len(necklaces),
    }


def square_family():
    """All 3**4 signed flows on four disjoint stage-0/stage-2 squares."""
    clock = Clock(5, 3, 2, 24)
    check_clock(clock)
    index = {(j, a, b): i for i, (j, a, b) in enumerate(clock.gates)}
    cycles = []
    for high in range(4):
        a = (high << 4) | 0b0101
        b, c = a ^ 0b0011, a ^ 0b1100
        d = a ^ 0b1111
        cycles.append(
            {
                index[(0, a, b)]: 1,
                index[(2, b, d)]: 1,
                index[(0, c, d)]: -1,
                index[(2, a, c)]: -1,
            }
        )
    assert len(set().union(*(set(c) for c in cycles))) == 16
    outputs, necklaces = set(), set()
    minimum = clock.stock
    maximum = clock.stock
    for choices in product((-1, 0, 1), repeat=len(cycles)):
        eta = [0] * len(clock.gates)
        for coefficient, cycle in zip(choices, cycles):
            for edge, sign in cycle.items():
                eta[edge] = coefficient * sign
        assert not any(divergences(clock, eta))
        # Literal cube representatives z=1+eta and z0=1 lie in [0,D].
        assert all(0 <= 1 + x <= clock.amplitude for x in eta)
        terminal, extremes = execute(clock, eta)
        assert recover(clock, terminal) == tuple(4 + x for x in eta)
        outputs.add(terminal)
        necklaces.add(verify_readout(clock, terminal))
        minimum = min(minimum, extremes[0])
        maximum = max(maximum, extremes[1])
    assert len(outputs) == 81
    return {
        "sources": len(outputs),
        "anonymous_outputs": len(necklaces),
        "minimum_stock": minimum,
        "maximum_stock": maximum,
    }


def fixed_stock_anchors():
    """All sixteen binary square flows with the actual b=64,D=1,m=69."""
    clock = Clock(5, 64, 1, 69)
    check_clock(clock)
    index = {gate: i for i, gate in enumerate(clock.gates)}
    cycles = []
    for high in range(4):
        a = (high << 4) | 0b0101
        b, c, d = a ^ 3, a ^ 12, a ^ 15
        cycles.append(
            {
                index[(0, a, b)]: 1,
                index[(2, b, d)]: 1,
                index[(0, c, d)]: -1,
                index[(2, a, c)]: -1,
            }
        )
    reference = [0] * len(clock.gates)
    for cycle in cycles:
        for edge, sign in cycle.items():
            reference[edge] = int(sign < 0)
    signature = divergences(clock, reference)
    outputs, necklaces = set(), set()
    for choices in product((0, 1), repeat=4):
        eta = [0] * len(clock.gates)
        for coefficient, cycle in zip(choices, cycles):
            for edge, sign in cycle.items():
                eta[edge] = coefficient * sign
        source = tuple(a + b for a, b in zip(reference, eta))
        assert set(source) <= {0, 1}
        assert divergences(clock, source) == signature
        terminal, extremes = execute(clock, eta)
        assert extremes[0] >= 3
        assert recover(clock, terminal) == tuple(2 + x for x in eta)
        flat = tuple(x for row in terminal for x in row)
        assert restore_names_from_anchors(clock, flat) == terminal
        outputs.add(terminal)
        necklace = verify_readout(clock, terminal)
        assert max(Counter(necklace).values()) <= 69
        necklaces.add(necklace)
    assert len(outputs) == 16
    return {
        "sources": len(outputs),
        "anonymous_outputs": len(necklaces),
        "stock_per_colour": 69,
        "slab_width": 64,
        "D": 1,
    }


def two_token_squares(depth):
    """Independent squares in stage blocks 1..3,4..6,..., always x_0=0."""
    width = 1 << (depth + 1)
    index = {gate: i for i, gate in enumerate(gate_list(depth))}
    cycles = []
    for j in range(1, depth - 2, 3):
        vertices = set()
        for a in range(width):
            if a & 1 or (a >> j) & 15 != 5:
                continue
            b, c, d = a ^ (3 << j), a ^ (12 << j), a ^ (15 << j)
            assert vertices.isdisjoint((a, b, c, d))
            vertices.update((a, b, c, d))
            cycles.append(
                {
                    index[(j, a, b)]: 1,
                    index[(j + 2, b, d)]: 1,
                    index[(j, c, d)]: -1,
                    index[(j + 2, a, c)]: -1,
                }
            )
        assert len(vertices) == width // 8
    assert len(cycles) == width * ((depth - 1) // 3) // 32
    assert sum(map(len, cycles)) == len(set().union(set(), *cycles))
    return cycles


def two_token_execute(depth, choices):
    """Two tokens, unit baseline, arbitrary simultaneous square bits."""
    width = 1 << (depth + 1)
    gates = gate_list(depth)
    cycles = two_token_squares(depth)
    assert len(choices) == len(cycles) and set(choices) <= {0, 1}
    eta = [0] * len(gates)
    for bit, cycle in zip(choices, cycles):
        for edge, sign in cycle.items():
            eta[edge] = bit * sign
    stacks = [[x, x] for x in range(width)]
    baseline, remainder = [2] * width, [0] * width
    minimum = maximum = 2
    for stage, grouped in groupby(enumerate(gates), key=lambda item: item[1][0]):
        for index, (j, donor, receiver) in grouped:
            assert j == stage
            amount = 1 + eta[index]
            assert 0 <= amount <= 2
            assert len(stacks[donor]) > amount
            assert all(
                (colour >> (j + 1)) == (donor >> (j + 1)) for colour in stacks[donor]
            )
            assert all(
                (colour >> (j + 1)) == (receiver >> (j + 1))
                for colour in stacks[receiver]
            )
            packet = stacks[donor][:amount]
            del stacks[donor][:amount]
            stacks[receiver][:0] = packet
            baseline[donor] -= 1
            baseline[receiver] += 1
            remainder[donor] -= eta[index]
            remainder[receiver] += eta[index]
            for x in (donor, receiver):
                assert len(stacks[x]) == baseline[x] + remainder[x]
                assert stacks[x][-1] == x
                assert abs(remainder[x]) <= 1
                if x & 1:
                    assert remainder[x] == 0 and baseline[x] >= 1
                else:
                    assert baseline[x] >= 2
                minimum = min(minimum, len(stacks[x]))
                maximum = max(maximum, len(stacks[x]))
        assert baseline == [
            2 + ((x >> (stage + 1)) & 1) - (x & 1) for x in range(width)
        ]
        if stage % 3 == 0:
            assert not any(remainder), "a completed three-stage block did not reset"
    assert not any(remainder)
    assert tuple(map(len, stacks)) == tuple(
        2 + ((x >> depth) & 1) - (x & 1) for x in range(width)
    )
    permutation = tuple(colour for stack in stacks for colour in stack[:-1])
    assert sorted(permutation) == list(range(width))
    assert reverse_flow(depth, 2, stacks) == tuple(1 + x for x in eta)
    return permutation, (minimum, maximum)


def reinsert_two_token_anchors(depth, permutation):
    """Plain numbered permutation -> all terminal rows, including empty data rows."""
    width = 1 << (depth + 1)
    assert sorted(permutation) == list(range(width))
    rows, cursor = [], 0
    for x in range(width):
        count = 1 + ((x >> depth) & 1) - (x & 1)
        rows.append(tuple(permutation[cursor : cursor + count]) + (x,))
        cursor += count
    assert cursor == width
    return tuple(rows)


def two_token_inverse(depth, permutation):
    """Recover the source square bits without being supplied any transfer amount."""
    rows = reinsert_two_token_anchors(depth, permutation)
    amounts = reverse_flow(depth, 2, rows)
    eta = tuple(x - 1 for x in amounts)
    predicted, choices = [0] * len(eta), []
    for cycle in two_token_squares(depth):
        values = {eta[edge] * sign for edge, sign in cycle.items()}
        assert len(values) == 1
        bit = values.pop()
        assert bit in (0, 1)
        choices.append(bit)
        for edge, sign in cycle.items():
            predicted[edge] = bit * sign
    assert tuple(predicted) == eta
    return tuple(choices)


def two_token_matching(depth, permutation):
    """Forget all colour names, retaining the two literal sites of every colour."""
    word = tuple(
        colour
        for row in reinsert_two_token_anchors(depth, permutation)
        for colour in row
    )
    places = defaultdict(list)
    for i, colour in enumerate(word):
        places[colour].append(i)
    partner = [-1] * len(word)
    for pair in places.values():
        assert len(pair) == 2
        a, b = pair
        partner[a], partner[b] = b, a
    assert all(partner[partner[i]] == i != partner[i] for i in range(len(word)))
    return tuple(partner)


def permutation_from_matching(depth, partner):
    """A root/direction fixes anchor sites and names every remaining site."""
    width = 1 << (depth + 1)
    assert len(partner) == 2 * width
    anchors, cursor = [], 0
    for x in range(width):
        cursor += 2 + ((x >> depth) & 1) - (x & 1)
        anchors.append(cursor - 1)
    assert cursor == len(partner)
    anchor_set = set(anchors)
    data = {partner[anchor]: x for x, anchor in enumerate(anchors)}
    assert len(data) == width and not anchor_set.intersection(data)
    assert anchor_set.union(data) == set(range(2 * width))
    return tuple(data[i] for i in range(2 * width) if i not in anchor_set)


def dihedral_matching(partner):
    """Canonical matching under the 4H rotations/reflections of its 2H sites."""
    size = len(partner)
    return min(
        tuple(
            (sign * partner[(sign * (i - shift)) % size] + shift) % size
            for i in range(size)
        )
        for sign in (1, -1)
        for shift in range(size)
    )


def two_token_fixture(depth, codes, canonical=False):
    outputs, matching_orbits = set(), Counter()
    minimum = maximum = 2
    for code in codes:
        permutation, extremes = two_token_execute(depth, code)
        assert two_token_inverse(depth, permutation) == tuple(code)
        matching = two_token_matching(depth, permutation)
        assert permutation_from_matching(depth, matching) == permutation
        assert permutation not in outputs
        outputs.add(permutation)
        if canonical:
            matching_orbits[dihedral_matching(matching)] += 1
        minimum = min(minimum, extremes[0])
        maximum = max(maximum, extremes[1])
    if canonical:
        assert max(matching_orbits.values()) <= 4 * (1 << (depth + 1))
    return {
        "depth": depth,
        "square_bits": len(two_token_squares(depth)),
        "sources": len(outputs),
        "minimum_stock": minimum,
        "maximum_stock": maximum,
        "dihedral_matching_classes": len(matching_orbits) if canonical else None,
    }


def two_token_regression():
    results = []
    for depth in range(1, 7):
        bits = len(two_token_squares(depth))
        results.append(two_token_fixture(depth, product((0, 1), repeat=bits), True))
    # This is deterministic bounded coexistence coverage, not exhaustive
    # coverage of the whole 2**16 population at depth seven.
    depth = 7
    bits = len(two_token_squares(depth))
    codes = set()
    for weight in range(3):
        for selected in combinations(range(bits), weight):
            selected = set(selected)
            codes.add(tuple(int(i in selected) for i in range(bits)))
    codes.add((1,) * bits)
    for missing in range(bits):
        codes.add(tuple(int(i != missing) for i in range(bits)))
    codes.update(tuple((i + shift) % 2 for i in range(bits)) for shift in (0, 1))
    results.append(two_token_fixture(depth, sorted(codes)))
    depth = 10
    bits = len(two_token_squares(depth))
    codes = {(0,) * bits, (1,) * bits}
    codes.update(tuple((i + shift) % 2 for i in range(bits)) for shift in (0, 1))
    results.append(two_token_fixture(depth, sorted(codes)))
    return results


def local_square_and_baseline():
    """Literal four-row table and the parked/travelling baseline formula."""
    correction = {
        (0, 5, 6): 1,
        (2, 6, 10): 1,
        (0, 9, 10): -1,
        (2, 5, 9): -1,
    }

    def local(corrected):
        rows = [
            ([("T", i)] if i & 1 else []) + [("P", i), ("anchor", i)] for i in range(16)
        ]
        for gate in gate_list(3):
            _, donor, receiver = gate
            amount = 1 + (correction.get(gate, 0) if corrected else 0)
            assert len(rows[donor]) > amount
            packet = rows[donor][:amount]
            del rows[donor][:amount]
            rows[receiver][:0] = packet
            assert rows[donor][-1] == ("anchor", donor)
            assert rows[receiver][-1] == ("anchor", receiver)
        return rows

    baseline, corrected = local(False), local(True)
    table = {
        (5, 0): (("P", 5), ("T", 3)),
        (9, 0): (("T", 3), ("T", 9)),
        (10, 1): (("P", 10), ("P", 5)),
        (12, 0): (("T", 9), ("P", 10)),
    }
    actual = {}
    for i, (old, new) in enumerate(zip(baseline, corrected)):
        assert len(old) == len(new) == 2 + ((i >> 3) & 1)
        for slot, (a, b) in enumerate(zip(old, new)):
            if a != b:
                actual[i, slot] = (a, b)
    assert actual == table
    permutation = dict(table.values())
    start = ("P", 5)
    orbit, token = [], start
    while token not in orbit:
        orbit.append(token)
        token = permutation[token]
    assert token == start and len(orbit) == 4

    cases = 0
    for depth in range(1, 11):
        width = 1 << (depth + 1)
        bits = len(two_token_squares(depth))
        output, _ = two_token_execute(depth, (0,) * bits)
        rows = reinsert_two_token_anchors(depth, output)
        expected = []
        for x in range(width):
            data = []
            if (x >> depth) & 1:
                traveller = ((x << 1) & (width - 1)) | 1
                assert (traveller >> 1) | (1 << depth) == x
                data.append(traveller)
            if not x & 1:
                data.append(x)
            assert rows[x] == tuple(data) + (x,)
            expected.extend(data)
        assert tuple(expected) == output
        cases += 1
    return {
        "local_changed_slots": len(actual),
        "local_cycle_length": len(orbit),
        "baseline_depths_checked": cases,
    }


def asymptotic_parameters():
    """Check arithmetic only; no large wire arrays are allocated."""
    for d in range(1, 10001):
        b = max(1, ceil(log2(d)))
        amplitude = d // (8 * b)
        assert d > (b + 2) * amplitude
    samples = []
    for power in (10, 15, 20, 30, 50):
        d = 1 << power
        b = max(1, ceil(log2(d)))
        amplitude = d // (8 * b)
        # log(fibre lower bound)/(k*log d), with W cancelled exactly.
        rate = (
            log(amplitude + 1) - 4 * ceil(d / b) / d * log(2 * b * amplitude + 1)
        ) / log(d)
        samples.append({"log2_depth": power, "normalized_log_bound": rate})
    fixed_rate = 0.25 - log2(129) / 64
    assert fixed_rate > 0.14
    return {
        "growing_slab_samples": samples,
        "fixed_slab_log2_count_per_Hd_limit": fixed_rate,
        "fixed_slab_minimum_stock_bound": 69 - (64 + 2),
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--depth", type=int)
    parser.add_argument("--slab", type=int)
    parser.add_argument("--amplitude", type=int, default=1)
    parser.add_argument("--stock", type=int, default=16)
    parser.add_argument("--cap", type=int, default=100000)
    args = parser.parse_args()
    if args.depth is not None:
        clock = Clock(args.depth, args.slab or args.depth, args.amplitude, args.stock)
        print(json.dumps(exhaustive_fibre(clock, args.cap), indent=2))
        return
    fixtures = [
        Clock(1, 1, 2, 16),
        Clock(2, 2, 2, 16),
        Clock(3, 1, 1, 12),
        Clock(3, 2, 1, 12),
        Clock(3, 3, 1, 12),
        Clock(4, 2, 0, 4),
    ]
    result = {
        "scope": "Exact word/flow checks only; no tetrahedra or topology tested.",
        "exhaustive_fibres": [exhaustive_fibre(c, args.cap) for c in fixtures],
        "four_square_family": square_family(),
        "fixed_stock_anchor_family": fixed_stock_anchors(),
        "two_token_matching_family": two_token_regression(),
        "local_square_and_baseline": local_square_and_baseline(),
        "large_parameter_arithmetic": asymptotic_parameters(),
    }
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
