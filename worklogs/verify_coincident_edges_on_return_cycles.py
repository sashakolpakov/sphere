"""Check mixed-colour cancellations and the predicted lengths of return cycles."""

from collections import Counter
from itertools import permutations, product
from random import Random
from verify_six_sheet_three_page_returns import cycles


def cycle_matching(rows, cycle):
    # Alternate black i, white v[i], black v[i] along this polygon.
    v = rows[1]
    options = []
    for i in cycle:
        for c in (1, 0):
            j = i if c else v[i]
            end = rows[c][j]
            extra = next((z for z in (2, 3, 1-c) if rows[z][j] == end), None)
            options.append((j, end, tuple(sorted((c, extra)))) if extra is not None else None)

    def path_best(seq):
        prev, curr = [], []
        for edge in seq:
            use = prev + [edge] if edge is not None else []
            prev, curr = curr, max((curr, use), key=len)
        return curr

    straight = path_best(options[1:])
    first = options[0]
    wrap = [first] + path_best(options[2:-1]) if first is not None else []
    return max((straight, wrap), key=len)


def check(rows, counts):
    chosen = []
    sizes = []
    reduced_long = False
    for cy in cycles(rows[1]):
        matching = cycle_matching(rows, cy)
        assert len({i for i, _, _ in matching}) == len({j for _, j, _ in matching}) == len(matching)
        if len(cy) != len(matching):
            sizes.append(len(cy)-len(matching))
        reduced_long |= len(cy) > 1 and len(matching) >= len(cy)-1
        chosen.extend(matching)
    # Keep actual names on the two shores. Splice each row across the removed pairs.
    old = [dict(enumerate(row)) for row in rows]
    types = sorted({colours for _, _, colours in chosen})
    for pair in types:
        removed = {i: j for i, j, which in chosen if which == pair}
        back = {j: i for i, j in removed.items()}
        assert all(old[c][i] == j for c in pair for i, j in removed.items())
        new = []
        for g in old:
            row = {}
            for i in g.keys()-removed.keys():
                j = g[i]
                while j in back:
                    j = g[back[j]]
                row[i] = j
            new.append(row)
        old = new
    back = {j: i for i, j in old[0].items()}
    survivors = sorted(old[0])
    new_names = {i: s for s, i in enumerate(survivors)}
    diff = tuple(new_names[back[old[1][i]]] for i in survivors)
    assert sorted(map(len, cycles(diff))) == sorted(sizes)
    counts[len(types) > 1, reduced_long] += 1


if __name__ == '__main__':
    counts = Counter()
    for n in (2, 3, 4):
        unit = tuple(range(n))
        perms = list(permutations(unit))
        for other in product(perms, repeat=3):
            check((unit, *other), counts)
    rng = Random(8362)
    for n in (6, 10, 18):
        unit = tuple(range(n))
        for _ in range(400):
            other = [tuple(rng.sample(unit, n)) for _ in range(3)]
            check((unit, *other), counts)
    print('charts', sum(counts.values()), 'using several colour pairs',
          sum(value for flags, value in counts.items() if flags[0]))
