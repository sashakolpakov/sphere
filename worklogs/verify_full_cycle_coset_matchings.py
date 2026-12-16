"""Check the two full-cycle counts and the nonabelian switch words."""

from itertools import permutations
from math import factorial


def matchings(sites):
    if not sites:
        yield {}
        return
    first, *others = sites
    for i, mate in enumerate(others):
        for smaller in matchings(others[:i] + others[i + 1 :]):
            yield {first: mate, mate: first, **smaller}


def shifted_path(d):
    n = len(d)
    root = 0
    seen = {root}
    todo = [root]
    while todo:
        i = todo.pop()
        for j in (d[i], (d[(i + 1) % n] - 1) % n):
            if j not in seen:
                seen.add(j)
                todo.append(j)
    return len(seen) == n


def full_order(f, start):
    order = [start]
    here = f[start]
    while here != start:
        order.append(here)
        here = f[here]
    return order if len(order) == len(f) else []


def transporter_diagrams(k):
    n = 2 * k + 1
    a = [i ^ 1 for i in range(n - 1)] + [n - 1]
    diagrams = set()
    for targets in permutations(range(k)):
        for signs in range(1 << k):
            f = [n - 1] + [-1] * (n - 1)
            for i, j in enumerate(targets):
                first = 2 * j + ((signs >> i) & 1)
                f[2 * i + 1 : 2 * i + 3] = [first, a[first]]
            order = full_order(f, n - 1)
            if order:
                pos = {d: i for i, d in enumerate(order)}
                d = tuple(pos[a[x]] for x in order)
                assert d not in diagrams
                diagrams.add(d)
    return diagrams


def chord_words(n, oriented_chords):
    """Traverse circle darts, then take the selected switch at their ends."""
    jumps = {}
    for name, (i, j) in enumerate(oriented_chords, 1):
        jumps[i] = j, name
        jumps[j] = i, -name
    seen = set()
    words = []
    for start in range(n):
        if start in seen:
            continue
        i = start
        word = []
        while i not in seen:
            seen.add(i)
            end = (i + 1) % n
            i, letter = jumps.get(end, (end, 0))
            if letter:
                word.append(letter)
        assert i == start
        words.append(word)
    return words


def noncrossing(chords):
    return all(
        not (i < r < j < s or r < i < s < j)
        for i, j in chords
        for r, s in chords
    )


def peels(words, chord_count):
    killed = set()
    while True:
        live = [[abs(x) for x in word if abs(x) not in killed] for word in words]
        new = {word[0] for word in live if len(word) == 1}
        if not new:
            return len(killed) == chord_count
        killed.update(new)


def binary_basis(rows):
    pivots = {}
    for row in rows:
        while row:
            i = row.bit_length() - 1
            if i not in pivots:
                pivots[i] = row
                break
            row ^= pivots[i]
    return list(pivots.values())


def state_basis(n, pairs, mask):
    sites = [i for i in range(len(pairs)) if mask & (1 << i)]
    words = chord_words(n, [pairs[i] for i in sites])
    rows = []
    for word in words:
        row = 0
        for x in word:
            row ^= 1 << sites[abs(x) - 1]
        rows.append(row)
    basis = binary_basis(rows)
    crossing_rows = []
    for i in sites:
        neighbours = sum(1 << j for j in sites if not noncrossing([pairs[i], pairs[j]]))
        crossing_rows.append(neighbours)
        assert all((neighbours & v).bit_count() % 2 == 0 for v in basis)
    assert len(basis) + len(binary_basis(crossing_rows)) == len(sites)
    return basis


def check_folds(d):
    n = len(d)
    # For pi the full forward cycle, a=D. Paired ends induce one tree.
    parent = [min(i, d[i]) for i in range(n)]

    def root(x):
        while parent[x] != x:
            x = parent[x]
        return x

    for i, j in enumerate(d):
        if i < j:
            left, right = root((i + 1) % n), root((j + 1) % n)
            assert left != right
            parent[left] = right
    assert len({root(i) for i in range(n)}) == 1


def main():
    for k in range(1, 8):
        n = 2 * k + 1
        diagrams = set()
        for pairs in matchings(list(range(1, n))):
            d = tuple([0] + [pairs[i] for i in range(1, n)])
            if shifted_path(d):
                diagrams.add(d)
        assert len(diagrams) == 2 ** (k - 1) * factorial(k - 1)
        if k <= 6:
            assert diagrams == transporter_diagrams(k)
        # Verify every switch set on each of the 384 five-chord diagrams.
        if k <= 5:
            for d in diagrams:
                check_folds(d)
                pairs = [(i, j) for i, j in enumerate(d) if i < j]
                bases = []
                for mask in range(1 << k):
                    chosen = [p for j, p in enumerate(pairs) if mask & (1 << j)]
                    words = chord_words(n, chosen)
                    assert sum(map(len, words)) == 2 * len(chosen)
                    if noncrossing(chosen):
                        assert peels(words, len(chosen))
                    bases.append(state_basis(n, pairs, mask))
                for red in range(1 << k):
                    blue = (1 << k) - 1 - red
                    full = len(binary_basis(bases[red] + bases[blue] + bases[-1])) == k
                    assert full == all(
                        noncrossing([p for j, p in enumerate(pairs) if mask & (1 << j)])
                        for mask in (red, blue)
                    )
        print(k, len(diagrams))


if __name__ == "__main__":
    main()
