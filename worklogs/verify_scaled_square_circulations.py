"""Exact finite checks for scaled square circulations and parked-slot deletion.

Run: python3 -B worklogs/verify_scaled_square_circulations.py

Standard library only; no files are written.  The independent checks compare
literal prefix transfers, the three indexed packet tables, reversal using
only repeated colour names, and a separately computed threshold butterfly.
These are combinatorial certificates, not sphere recognition or a new mesh
bound.  See scaled-square-circulations-and-four-packet-thresholds.md.
"""

from __future__ import annotations

import json
from itertools import product
from random import Random


def square_keys(depth):
    """A key is (first stage, outside bits); bit zero is fixed to zero."""
    count = 1 << (depth + 1)
    return tuple(
        (j, base)
        for j in range(1, depth - 2, 3)
        for base in range(count)
        if not (base & ((15 << j) | 1))
    )


def gate_amount(j, donor, width, choices):
    start = 1 + 3 * ((j - 1) // 3)
    if j == 0 or donor & 1 or j - start == 1:
        return width
    base = donor & ~(15 << start)
    z = choices.get((start, base), 0)
    local = (donor >> start) & 15
    if j == start:
        return width + {5: z, 9: -z}.get(local, 0)
    return width + {5: -z, 6: z}.get(local, 0)


def packet_table(rows, width, z):
    """The six rows are A=5, B=6, C=9, J=10, E=3, F=12, locally."""
    a1, a2, a = rows[5][:width], rows[5][width:-1], rows[5][-1:]
    b1, b = rows[6][:-1], rows[6][-1:]
    c1, c2, c = rows[9][:width], rows[9][width:-1], rows[9][-1:]
    j1, anchor_j = rows[10][:-1], rows[10][-1:]
    e1, e2, e = rows[3][:width], rows[3][width:-1], rows[3][-1:]
    f1, f = rows[12][:-1], rows[12][-1:]
    assert all(len(packet) == width for packet in (a1, a2, b1, c1, c2, j1, e1, e2, f1))
    first = {
        5: a2[z:] + a,
        6: a1 + a2[:z] + b1 + b,
        9: c1[width - z :] + c2 + c,
        10: c1[: width - z] + j1 + anchor_j,
        3: e1 + e2 + e,
        12: f1 + f,
    }
    middle = first | {
        5: e1 + a2[z:] + a,
        10: j1[z:] + anchor_j,
        3: e2 + e,
        12: c1[: width - z] + j1[:z] + f1 + f,
    }
    last = middle | {
        5: e1[width - z :] + a2[z:] + a,
        6: b1 + b,
        9: e1[: width - z] + c1[width - z :] + c2 + c,
        10: a1 + a2[:z] + j1[z:] + anchor_j,
    }
    # A separate extraction checks the four moving packets, including z=0,D.
    assert last[5][:-1] == e1[width - z :] + a2[z:]
    assert last[9][:width] == e1[: width - z] + c1[width - z :]
    assert last[12][:width] == c1[: width - z] + j1[:z]
    assert last[10][width:-1] == a2[:z] + j1[z:]
    return first, middle, last


def predicted_stock(depth, j, x, width, choices):
    answer = width + 1 + width * (((x >> (j + 1)) & 1) - (x & 1))
    if j >= 1:
        start = 1 + 3 * ((j - 1) // 3)
        if start + 2 < depth and j - start < 2 and not x & 1:
            z = choices.get((start, x & ~(15 << start)), 0)
            answer += {5: -z, 6: z, 9: z, 10: -z}.get((x >> start) & 15, 0)
    return answer


def simulate(depth, width, choices, *, tables=True):
    count = 1 << (depth + 1)
    stock = width + 1
    assert set(choices) <= set(square_keys(depth))
    assert all(0 <= z <= width for z in choices.values())
    rows = [list(range(x * stock, (x + 1) * stock)) for x in range(count)]
    table_checks = 0
    pending = {}
    for j in range(depth):
        if tables and j in range(1, depth - 2, 3):
            pending = {}
            for start, base in square_keys(depth):
                if start == j:
                    local = {i: rows[base | (i << j)][:] for i in (5, 6, 9, 10, 3, 12)}
                    pending[base] = packet_table(
                        local, width, choices.get((j, base), 0)
                    )
        for donor in range(count):
            if (donor >> j) & 3 != 1:
                continue
            receiver = donor ^ (3 << j)
            amount = gate_amount(j, donor, width, choices)
            assert 0 <= amount < len(rows[donor])
            moved = rows[donor][:amount]
            rows[donor] = rows[donor][amount:]
            rows[receiver] = moved + rows[receiver]
        for x, row in enumerate(rows):
            assert len(row) == predicted_stock(depth, j, x, width, choices)
            assert 1 <= len(row) <= 3 * width + 1
            assert row[-1] == x * stock + width
        if pending:
            start = 1 + 3 * ((j - 1) // 3)
            offset = j - start
            for base, expected in pending.items():
                for i, row in expected[offset].items():
                    assert rows[base | (i << start)] == row
                    table_checks += 1
            if offset == 2:
                pending = {}
    return rows, table_checks


def reverse_colours(depth, width, rows):
    """No occurrence labels or transfer amounts are supplied to this inverse."""
    count = 1 << (depth + 1)
    work = [row[:] for row in rows]
    amounts = {}
    for j in reversed(range(depth)):
        for donor in range(count):
            if (donor >> j) & 3 != 1:
                continue
            receiver = donor ^ (3 << j)
            row = work[receiver]
            amount = next(
                (i for i, colour in enumerate(row) if (colour >> (j + 1)) & 1),
                len(row),
            )
            assert amount < len(row)  # The receiver's own anchor remains.
            assert all((colour >> (j + 1)) & 1 for colour in row[amount:])
            assert all(not ((colour >> (j + 1)) & 1) for colour in work[donor])
            work[donor] = row[:amount] + work[donor]
            work[receiver] = row[amount:]
            amounts[j, donor] = amount
    assert work == [[x] * (width + 1) for x in range(count)]
    recovered = {
        (j, base): amounts[j, base | (5 << j)] - width for j, base in square_keys(depth)
    }
    assert all(0 <= z <= width for z in recovered.values())
    for (j, donor), amount in amounts.items():
        assert amount == gate_amount(j, donor, width, recovered)
    return recovered


def cyclic_run_count(word):
    return sum(word[i] != word[i - 1] for i in range(len(word))) or 1


def anonymous_contracted_record(word):
    """Canonical dihedral cyclic partition; used only on the small fixtures."""
    starts = [i for i in range(len(word)) if word[i] != word[i - 1]]
    reduced = [word[i] for i in starts] if starts else word[:1]
    readings = []
    for directed in (reduced, reduced[::-1]):
        for offset in range(len(directed)):
            names = {}
            reading = []
            for colour in directed[offset:] + directed[:offset]:
                reading.append(names.setdefault(colour, len(names)))
            readings.append(tuple(reading))
    return min(readings)


def check_fixture(depth, width, choices, *, anonymous=False):
    rows, checked = simulate(depth, width, choices)
    colours = [[token // (width + 1) for token in row] for row in rows]
    expected = {key: choices.get(key, 0) for key in square_keys(depth)}
    assert reverse_colours(depth, width, colours) == expected
    # Delete anchors; these are D copies of each colour, NOT distinct colours.
    payload = [colour for row in colours for colour in row[:-1]]
    count = 1 << (depth + 1)
    assert len(payload) == width * count
    multiplicities = [0] * count
    for colour in payload:
        multiplicities[colour] += 1
    assert multiplicities == [width] * count
    restored = []
    position = 0
    for x in range(count):
        size = width * (1 + ((x >> depth) & 1) - (x & 1))
        restored.append(payload[position : position + size] + [x])
        position += size
    assert position == len(payload)
    recovered = reverse_colours(depth, width, restored)
    assert recovered == expected
    # Occurrence identities can be restored OFFLINE using the decoded choices.
    reconstructed, _ = simulate(depth, width, recovered, tables=False)
    assert reconstructed == rows
    word = [colour for row in colours for colour in row]
    assert cyclic_run_count(word) <= count + depth * count // 4
    record = anonymous_contracted_record(word) if anonymous else None
    if anonymous:
        names = list(reversed(range(count)))
        renamed = [names[colour] for colour in word]
        shift = len(word) // 3
        rotated = renamed[shift:] + renamed[:shift]
        assert anonymous_contracted_record(rotated[::-1]) == record
    return tuple(payload), record, checked


def private_fibre_choices(levels, width, values):
    """Normalised traveller t has each base-eight digit either 1 or 4."""
    depth = 3 * levels + 1
    choices = {}
    travellers = {}
    parked = set()
    edge_list = []
    for vertex in range(1 << levels):
        t = sum((4 if (vertex >> i) & 1 else 1) << (3 * i) for i in range(levels))
        travellers[vertex] = 4 * t + 1
    cursor = 0
    for i in range(levels):
        j = 1 + 3 * i
        for vertex in range(1 << levels):
            if (vertex >> i) & 1:
                continue
            original = travellers[vertex]
            # Move initial bit 0 to position j, shifting the intervening bits.
            wire = (
                ((original >> 1) & ((1 << j) - 1))
                | (1 << j)
                | (original & ~((1 << (j + 1)) - 1))
            )
            assert not wire & 1 and (wire >> j) & 15 == 3
            base = wire & ~(15 << j)
            key = (j, base)
            assert key not in choices
            choices[key] = values[cursor]
            cursor += 1
            for local in (5, 10):
                stationary = base | (local << j)
                assert stationary not in parked
                parked.add(stationary)
            edge_list.append((vertex, vertex ^ (1 << i), choices[key]))
    assert cursor == len(values) == levels * (1 << (levels - 1))
    assert set(choices) <= set(square_keys(depth))
    return choices, travellers, parked, edge_list


def check_private_fibre(levels, width, values):
    depth = 3 * levels + 1
    choices, travellers, parked, edges = private_fibre_choices(levels, width, values)
    actual, _ = simulate(depth, width, choices, tables=False)
    baseline, _ = simulate(depth, width, {}, tables=False)
    normalised = {
        old: slot
        for actual_row, baseline_row in zip(actual, baseline, strict=True)
        for old, slot in zip(actual_row, baseline_row, strict=True)
    }
    stock = width + 1
    retained = {
        address * stock + lane
        for address in travellers.values()
        for lane in range(width)
    }
    private = {address * stock + lane for address in parked for lane in range(width)}
    assert retained.isdisjoint(private)
    assert all(
        old in retained | private or new == old for old, new in normalised.items()
    )
    # First-return deletion is evaluated independently of the packet formula.
    first_return = {}
    for old in retained:
        new = normalised[old]
        visited = {old}
        while new not in retained:
            assert new in private and new not in visited
            visited.add(new)
            new = normalised[new]
        first_return[old] = new
        assert old % stock == new % stock  # The lane is literally unchanged.
    # Direct classic butterfly: one suffix swap on each coordinate edge.
    slots = {
        vertex: [address * stock + lane for lane in range(width)]
        for vertex, address in travellers.items()
    }
    for left, right, z in edges:
        prefix = width - z
        slots[left][prefix:], slots[right][prefix:] = (
            slots[right][prefix:],
            slots[left][prefix:],
        )
    expected = {
        token: travellers[vertex] * stock + lane
        for vertex, row in slots.items()
        for lane, token in enumerate(row)
    }
    assert first_return == expected
    return tuple(first_return[x] for x in sorted(retained))


def main():
    rng = Random(20261210)
    exhaustive = []
    table_checks = 0
    fixture_count = 0
    for depth, width in ((4, 1), (4, 2), (4, 4), (5, 1), (5, 2), (6, 1)):
        keys = square_keys(depth)
        assert len(keys) == (1 << (depth + 1)) // 32 * ((depth - 1) // 3)
        named, anonymous = set(), set()
        for values in product(range(width + 1), repeat=len(keys)):
            payload, record, checked = check_fixture(
                depth, width, dict(zip(keys, values, strict=True)), anonymous=True
            )
            assert payload not in named
            named.add(payload)
            anonymous.add(record)
            table_checks += checked
            fixture_count += 1
        assert len(named) == (width + 1) ** len(keys)
        exhaustive.append(
            {
                "depth": depth,
                "D": width,
                "independent_thresholds": len(keys),
                "named_outputs": len(named),
                "anonymous_contracted_records": len(anonymous),
            }
        )
    for depth, width in ((7, 1), (7, 3), (8, 4), (10, 2), (10, 10), (13, 2)):
        keys = square_keys(depth)
        trials = (
            {key: 0 for key in keys},
            {key: width for key in keys},
            {key: rng.randrange(width + 1) for key in keys},
        )
        for choices in trials:
            _, _, checked = check_fixture(depth, width, choices)
            table_checks += checked
            fixture_count += 1
    private_results = []
    for levels, width in ((1, 1), (1, 3), (2, 1), (2, 2)):
        edges = levels * (1 << (levels - 1))
        outputs = set()
        for values in product(range(width + 1), repeat=edges):
            result = check_private_fibre(levels, width, values)
            assert result not in outputs
            outputs.add(result)
        assert len(outputs) == (width + 1) ** edges
        private_results.append(
            {"levels": levels, "D": width, "exhaustive_outputs": len(outputs)}
        )
    for levels, width in ((3, 1), (3, 3), (4, 2)):
        edges = levels * (1 << (levels - 1))
        for values in (
            [0] * edges,
            [width] * edges,
            [rng.randrange(width + 1) for _ in range(edges)],
        ):
            check_private_fibre(levels, width, values)
        private_results.append({"levels": levels, "D": width, "trials": 3})
    print(
        json.dumps(
            {
                "status": "PASS",
                "scope": "exact finite combinatorics; no new sphere mesh bound",
                "full_network_fixtures": fixture_count,
                "indexed_local_rows_checked": table_checks,
                "exhaustive_full_networks": exhaustive,
                "private_fibre_first_return": private_results,
            },
            indent=2,
        )
    )


if __name__ == "__main__":
    main()
