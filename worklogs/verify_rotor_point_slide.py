"""Test a native relator slide on rotation systems with registered occurrences."""

from itertools import permutations, product

from verify_adaptive_cycle_certificates import compose
from verify_clock_cycle_substitution import cycles, inverse
from verify_smoothing_complete_bigons import planar, rotation


def is_planar(blocks, words):
    r, f = rotation(blocks), rotation(words)
    return planar(r, compose(inverse(f), compose(r, f)))


def slide(blocks, words, old, new):
    """old, new are cyclically aligned as (U,x) and (U,y)."""
    before = rotation(blocks)
    assert all(before[p] == q for p, q in zip(old[:-1], new[:-1]))
    retained = sorted(set(range(len(before))) - set(old[:-1]))
    renumber = {site: i for i, site in enumerate(retained)}
    y_extra, c1, c2 = range(len(retained), len(retained) + 3)
    x, y = old[-1], new[-1]
    out_blocks = []
    for block in blocks:
        kept = []
        for site in block:
            if site == y:
                kept.append(y_extra)
            if site in renumber:
                kept.append(renumber[site])
        if kept:
            out_blocks.append(kept)
    out_blocks.append([c1, c2])
    out_words = [
        [renumber[site] for site in word] for word in words if set(word) != set(old)
    ]
    out_words.extend([[renumber[x], c1], [y_extra, c2]])
    return out_blocks, out_words, renumber


def local_cases():
    count = 0
    for shared, extras in ((1, 4), (2, 3), (3, 3)):
        row_size = shared + 1
        size = 2 * row_size + extras
        old = list(range(row_size))
        new = list(range(row_size, 2*row_size))
        unused_sources = [i for i in range(size) if i not in old[:-1]]
        unused_images = [i for i in range(size) if i not in new[:-1]]
        other = list(range(2*row_size, size))
        for images in permutations(unused_images):
            r = [None]*size
            for i, j in zip(old[:-1] + unused_sources, new[:-1] + list(images)):
                r[i] = j
            blocks = cycles(r)
            names = {i: n for n, block in enumerate(blocks) for i in block}
            if len({names[i] for i in old + [new[-1]]}) != row_size + 1:
                continue
            for tail in (other, other[::-1]):
                words = [old, new, tail]
                if is_planar(blocks, words):
                    out_blocks, out_words, _ = slide(blocks, words, old, new)
                    assert is_planar(out_blocks, out_words)
                    count += 1
    return count


def repeated_cases():
    count = 0
    for changes in product(range(4), repeat=4):
        state = list(range(4))
        raw = [state.copy()]
        for fresh, address in enumerate(changes, 4):
            state[address] = fresh
            raw.append(state.copy())
        next_site = 0
        blocks = [[] for _ in range(8)]
        words = []
        for row in raw:
            word = []
            for name in row:
                word.append(next_site)
                blocks[name].append(next_site)
                next_site += 1
            words.append(word)
        assert is_planar(blocks, words)
        rows = words.copy()
        for i, changed in enumerate(changes):
            def aligned(word):
                return word[changed + 1:] + word[:changed + 1]
            blocks, words, rename = slide(blocks, words, aligned(rows[i]), aligned(rows[i+1]))
            assert is_planar(blocks, words)
            for k in range(i+1, len(rows)):
                rows[k] = [rename[site] for site in rows[k]]
        assert sum(map(len, words)) == 4 + 4 * len(changes)
        count += 1
    return count


if __name__ == "__main__":
    print("Local planar slides:", local_cases())
    print("Repeated four-address updates:", repeated_cases())
