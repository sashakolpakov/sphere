"""Tietze certificates for the full relative voltage group of the 18-dart comb."""
from random import Random

from verify_cyclic_comb_pairing_voltages import (
    EDGE,
    LEAVES,
    OUTER,
    ROTATION,
    SIX,
    cyclic_word,
    inverse_word,
    multiply,
    native_images,
    path,
    returns,
    reverse,
    schreier_voltages,
)
from verify_full_wreath_native_doubling import inverse
from verify_two_block_cubic_six_words import filled_group


def cyclic_class(word):
    word = cyclic_word(word)
    if not word:
        return ()
    return min(v[j:] + v[:j] for v in (word, inverse_word(word)) for j in range(len(v)))


def two_jumps(phase, partners):
    a, b = [(i, ()) for i in ROTATION], [(i, ()) for i in EDGE]
    r = [None] * len(a)
    for j, dart in enumerate(OUTER):
        r[dart] = OUTER[(phase-j) % len(OUTER)], (0,)
    for letter, (i, j) in enumerate(partners, 1):
        r[LEAVES[i]] = LEAVES[j], (letter,)
        r[LEAVES[j]] = LEAVES[i], (-letter,)
    s = path(r, b, r)
    h = path(reverse(a), s)
    return native_images(r, s, h)


def schreier_names(gens):
    size = len(gens['x'])
    forest = list(range(size))

    def root(i):
        while forest[i] != i:
            i = forest[i]
        return i

    rank = 0
    names = {}
    for letter in ('x', 'y', 'z'):
        lab = []
        for i, (j, _) in enumerate(gens[letter]):
            u, v = root(i), root(j)
            if u == v:
                rank += 1
                lab.append((j, (rank,)))
            else:
                forest[u] = v
                lab.append((j, ()))
        names[letter], names[letter.upper()] = lab, reverse(lab)
    assert len({root(i) for i in range(size)}) == 1
    return rank, names


def eliminate(rows, rank):
    live = set(range(1, rank+1))
    while True:
        rows = sorted({cyclic_class(row) for row in rows} - {()}, key=lambda v: (len(v), v))
        pivot = next(((row, i) for row in rows for i, v in enumerate(row)
                      if sum(abs(e) == abs(v) for e in row) == 1), None)
        if pivot is None:
            return live, rows
        row, i = pivot
        name = row[i]
        live.remove(abs(name))
        following = row[i+1:] + row[:i]
        value = inverse_word(following) if name > 0 else following
        replacements = {abs(name): value, -abs(name): inverse_word(value)}
        rows = [multiply(*(replacements.get(e, (e,)) for e in w)) for w in rows if w != row]


def onto(words):
    # Fold the bouquet of loop words. Zero is its own inverse in the voltage group.
    parent, edges = [0], []
    for w in words:
        current = 0
        for i, letter in enumerate(w):
            other = 0
            if i+1 < len(w):
                other = len(parent)
                parent.append(other)
            edges.extend(((current, letter, other), (other, -letter, current)))
            current = other

    def root(i):
        while parent[i] != i:
            parent[i] = parent[parent[i]]
            i = parent[i]
        return i

    while True:
        target = {}
        changed = False
        for i, letter, j in edges:
            key = root(i), letter
            j = root(j)
            if key not in target:
                target[key] = j
            else:
                k = root(target[key])
                if k != j:
                    parent[j] = k
                    changed = True
        if not changed:
            return all(target.get((root(0), e)) == root(0) for e in (0, 1, 2))


def verify(gens):
    rank, names = schreier_names(gens)
    assert rank == 73 and onto(schreier_voltages(gens))
    rows, nonzero = [], set()
    for word in SIX:
        labels = path(*(names[ch] for ch in word))
        voltages = path(*(gens[ch] for ch in word))
        for (orbit, row), (other, voltage) in zip(returns(labels), returns(voltages)):
            assert orbit == other
            v = cyclic_class(voltage)
            if v:
                nonzero.add(v)
            if not v:
                rows.append(row)
            elif v == (0,):
                rows.append(row + row)
    live, rel = eliminate(rows, rank)
    assert len(live) == 3 and len(rel) == 1
    assert len(rel[0]) == 2 and rel[0][0] == rel[0][1] and abs(rel[0][0]) in live
    return nonzero



def native_lift_test():
    rng = Random(17541)
    base = two_jumps(5, ((0, 1), (2, 3)))
    u, v = 'BAb', 'Aba'
    w = u + 'n' + v
    comm = w + 'n' + w.swapcase()[::-1] + 'n'
    tested = passing = 0
    for k in range(1, 7):
        for _ in range(12):
            unit = tuple(range(k))
            p, q, slots = (rng.sample(unit, k) for _ in range(3))
            nu = list(unit)
            for i, j in zip(slots[::2], slots[1::2]):
                nu[i], nu[j] = j, i
            level = {0: nu, 1: p, 2: q, -1: inverse(p), -2: inverse(q)}
            seen, pending = {0}, [0]
            while pending:
                i = pending.pop()
                for perm in (nu, p, q):
                    j = perm[i]
                    if j not in seen:
                        seen.add(j)
                        pending.append(j)
            if len(seen) != k:
                continue

            def evaluate(word, i, permutations=level):
                for letter in word:
                    i = permutations[letter][i]
                return i

            native = {ch: tuple(k*j + evaluate(word, i)
                                for j, word in base[ch] for i in unit) for ch in ('x', 'y', 'z')}
            reduced = {'a': tuple(evaluate((-1, 0), i) for i in unit),
                       'b': tuple(evaluate((-2, 0), i) for i in unit), 'n': nu}
            full = filled_group(native, SIX)
            small = filled_group(reduced, ('n', 'a', 'b', comm))
            assert full.abelianisation() == small.abelianisation()
            full.simplify()
            small.simplify()
            assert (full.countGenerators() == 0) == (small.countGenerators() == 0)
            tested += 1
            passing += small.countGenerators() == 0
    return tested, passing


def main():
    a, b, n = (-1, 0), (-2, 0), (0,)
    u = multiply(inverse_word(b), inverse_word(a), b)
    v = multiply(inverse_word(a), b, a)
    w = multiply(u, n, v)
    comm = multiply(w, n, inverse_word(w), n)
    cases = 0
    for matching in (((0, 1), (2, 3)), ((0, 2), (1, 3)), ((0, 3), (1, 2))):
        for phase in range(14):
            nonzero = verify(two_jumps(phase, matching))
            if phase == 5 and matching[0] == (0, 1):
                assert nonzero == {cyclic_class(word) for word in (a, b, n, comm)}
            cases += 1
    print(f'All {cases} relative presentations reduce by 70 single-letter eliminations to C2 * F2.')
    print('Phase five has exactly four distinct nontrivial peripheral conjugacy classes up to inversion.')
    tested, passing = native_lift_test()
    print(f'Compared {tested} transitive native lifts directly, with {passing} trivial simplifications.')


if __name__ == '__main__':
    main()
