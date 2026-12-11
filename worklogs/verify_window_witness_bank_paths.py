"""Trace the two physical witness banks after exposing the parent and child tickets."""
from itertools import product

from fixed_spatial_window_chords import native_window_chart


def remaining_green_paths(chart):
    rows = chart['rows']
    letter = chart['letter']
    source = chart['source']
    n = len(source)
    source_at_rank = dict(zip(chart['permutation'], source))
    symbol = {v: k for k, v in chart['labels'].items()}
    band = {p: b for b, row in rows.items() for p in row}
    partners = [{a: b for pair in side for a, b in (pair, pair[::-1])} for side in chart['chords']]
    split = {p for cut in chart['cuts'].values() for p in cut['slots']}
    split.update(partners[0][p] for p in tuple(split))

    def second_write(b, side):
        if side and b % 6 == 3 and b < 6*n:
            site, half = source_at_rank[b // 6]
            if half == 2:
                return site
        return None

    result = {}
    for p, b in band.items():
        start = second_write(b, 1)
        label = symbol.get(abs(letter[p]), ())
        if start is None or label[:1] != ('cell',):
            continue
        passage, side = p, 1
        crossed = []
        while side or passage not in split:
            passage = partners[side][passage]
            b = band[passage]
            if b % 2:
                end = second_write(b, side)
                break
            crossed.append(b)
            side ^= 1
        else:
            end = None
        key = (start, label)
        assert key not in result
        result[key] = end, crossed
    return result


def check(depth, spacing, seed, prune):
    chart = native_window_chart(depth, spacing, seed=seed, prune=prune)
    paths = remaining_green_paths(chart)
    bottom = spacing.bit_length() - 1
    rank = dict(zip(chart['source'], chart['permutation']))
    tested = removed = 0
    for (height, start), data in chart['cuts'].items():
        if height <= bottom:
            continue
        size = 1 << height
        children = [chart['cuts'][height-1, a] for a in (start, start+size//2)]
        ticket_letters = {abs(chart['letter'][p]) for cut in [data, *children] for p in cut['slots']}
        first, stop = start // spacing, (start+size) // spacing
        sites = {q: q*spacing+height-bottom for q in range(first, stop)}
        epoch = {q: rank[site, 2] for q, site in sites.items()}
        write_bands = {q: {2*(3*rank[site, half]+f) for half, f in product((1,2), repeat=2)}
                       for q, site in sites.items()}
        for q in range(first, stop-1):
            lo, hi = sorted((epoch[q], epoch[q+1]))
            for bank in (height-1, height):
                label = ('cell', q, bank)
                if chart['labels'][label] in ticket_letters:
                    continue
                end0 = paths.get((sites[q], label))
                end1 = paths.get((sites[q+1], label))
                if end0 is None:
                    assert prune and end1 is None
                    removed += 1
                    continue
                assert end1 is not None
                assert end0[0] == sites[q+1] and end1[0] == sites[q]
                assert end0[1] == list(reversed(end1[1]))
                for s in range(q+2, stop):
                    hits = [b for b in end0[1] if b in write_bands[s]]
                    expected = write_bands[s] if lo < epoch[s] < hi else set()
                    assert set(hits) == expected and len(hits) == len(expected)
                tested += 1
    return tested, removed


if __name__ == '__main__':
    kept = gone = 0
    for depth, spacing in ((4,4), (5,4), (6,8)):
        for seed, prune in product((31,72), (False,True)):
            n, m = check(depth, spacing, seed, prune)
            kept += n
            gone += m
    print(f'{kept} internal witness-bank paths traced in both directions; {gone} removed under pruning')
