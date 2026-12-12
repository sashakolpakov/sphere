"""Round-trip real owner edges under whole-circle merges with dummy replacements."""

from random import Random


def joined_graph(height, width, rng):
    assemblies = []
    for chart in range(1 << height):
        slope = chart.bit_count() % 2
        registers = {}
        for row in range(width):
            indices = [(rank + slope * row) % width for rank in range(width)]
            registers[row, ()] = [
                ((chart, 0, index), (chart, 1, index)) for index in indices
            ]
        assemblies.append(registers)

    decisions, final_edges = {}, set()
    for t in range(height):
        next_assemblies = []
        for group, (left, right) in enumerate(zip(assemblies[::2], assemblies[1::2])):
            new = {}
            for (row, word), lhs in left.items():
                rhs = right[row, word]
                for track in (*zip(*lhs), *zip(*rhs)):
                    assert track.count(None) <= t
                if t:
                    clean = [
                        rank for rank, (a, b) in enumerate(zip(lhs, rhs))
                        if None not in (*a, *b)
                    ]
                    assert len(clean) >= width - 4 * t
                    rank = rng.choice(clean)
                    decisions[t, group, row, word] = rank
                    for slots in (lhs, rhs):
                        edge = tuple(sorted(slots[rank]))
                        assert edge not in final_edges
                        final_edges.add(edge)
                        slots[rank] = (None, None)
                for bank in (0, 1):
                    new[row, (*word, bank)] = [
                        (a[bank], b[bank]) for a, b in zip(lhs, rhs)
                    ]
            next_assemblies.append(new)
        assemblies = next_assemblies
    for slots in assemblies[0].values():
        for pair in slots:
            if None not in pair:
                edge = tuple(sorted(pair))
                assert edge not in final_edges
                final_edges.add(edge)
    return final_edges, decisions


def decode(edges, height, width):
    decisions = {}
    for ((a, bank, x), (b, other_bank, y)) in edges:
        delta = a ^ b
        assert delta.bit_count() == 1 and bank == other_bank
        t = delta.bit_length()
        if t == height or a & (1 << t):
            continue
        even, odd = (y, x) if a.bit_count() % 2 else (x, y)
        word = (bank, *((a >> j) & 1 for j in range(t - 1)))
        key = (t, a >> (t + 1), (odd - even) % width, word)
        assert key not in decisions
        decisions[key] = even
    return decisions


if __name__ == "__main__":
    rng = Random(98481)
    for height, width in ((2, 9), (3, 10), (4, 19), (5, 24)):
        for _ in range(10):
            edges, decisions = joined_graph(height, width, rng)
            assert decode(edges, height, width) == decisions
    print("All 40 complete sparse-retirement schedules recovered from simple graphs.")
