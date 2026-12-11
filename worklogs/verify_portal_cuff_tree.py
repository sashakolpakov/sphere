"""Trace the mixed spanning tree of actual paired-portal cuffs."""
from itertools import permutations

from verify_portal_disk_exchanges import Components
from verify_two_face_portal_word_certificates import compile_certificate, dynamic_certificate


def cuff_graph(rows, chords):
    h = len(rows) // 2
    band = {p: b for b, row in rows.items() for p in row}
    partner = [{p: q for pair in side for p, q in (pair, pair[::-1])} for side in chords]
    edges = [(1 + len(rows[2 * i]), i, (i + 1) % (h + 1), "red") for i in range(h + 1)]
    active_ends = {(s, p) for p, b in band.items() if b % 2 for s in (0, 1)}
    assert all(set(side) == set(band) for side in partner)

    def cuff(side, terminal):
        b = band[terminal]
        assert b % 2
        return (b + 1) // 2 if side else 0

    remaining = set(active_ends)
    neutral_visits = 0
    while remaining:
        side, p = start = min(remaining)
        remaining.remove(start)
        passages = 0
        while True:
            p = partner[side][p]
            if band[p] % 2:
                break
            side ^= 1
            passages += 1
            assert passages <= len(band)
        remaining.remove((side, p))
        edges.append((1 + passages, cuff(*start), cuff(side, p), "green"))
        neutral_visits += passages
    assert neutral_visits == sum(len(row) for b, row in rows.items() if not b % 2)
    return h, edges


def price(rows, chords):
    h, edges = cuff_graph(rows, chords)
    cuffs = tuple(range(h + 1))
    green_tree = Components(cuffs)
    for _, a, b, colour in edges:
        if colour == "green":
            green_tree.join(a, b)
    assert len({green_tree.root(c) for c in cuffs}) == 1
    tree = Components(cuffs)
    selected = []
    for weight, a, b, colour in sorted(edges):
        if tree.join(a, b):
            selected.append((weight, colour))
    assert len(selected) == h
    total = sum(w for w, _ in selected)
    remaining = 0
    for t in range(max(w for w, _ in selected)):
        small = Components(cuffs)
        for w, a, b, _ in edges:
            if w <= t:
                small.join(a, b)
        remaining += len({small.root(c) for c in cuffs}) - 1
    assert remaining == total
    return total, sum(w for w, _, _, c in edges if c == "red") - max(
        w for w, _, _, c in edges if c == "red"
    )


if __name__ == "__main__":
    cases = cheaper = 0
    for h in range(1, 7):
        for order in permutations(range(1, h + 1)):
            rows, chords, _, _ = compile_certificate(order, dynamic_certificate(order))
            mixed, red = price(rows, chords)
            assert mixed <= red
            cheaper += mixed < red
            cases += 1
    print(f"{cases} compiled diagrams; {cheaper} strictly shorter mixed trees")
