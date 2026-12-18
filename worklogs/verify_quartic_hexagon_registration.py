"""Check the six signed crossings of active hexagons against native binary homology."""

from random import Random

from verify_folded_comparison_returns import Components, cycles, inverse, product
from verify_universal_involutive_comparison import first_betti_mod_two, rank


def classes(rows):
    groups = Components(len(rows[0]))
    for row in rows:
        for i, j in enumerate(row):
            groups.join(i, j)
    return tuple(groups.root(i) for i in range(len(rows[0])))


def check(a, b, c):
    n = len(a)
    if len(set(classes((a, b, c)))) != 1:
        return None
    labels = []
    us = []
    for side in (b, c):
        labels.append(classes((a, side)))
        marginal_components = len(set(labels[-1]))
        euler = n//4 + n//2 + len(cycles(product(inverse(a), side))) - n
        if euler != 2 * marginal_components:
            return None
        us.append(marginal_components)
    shared = tuple(b[i] if b[i] == c[i] else i for i in range(n))
    common = classes((a, shared))
    shared_rank = len(set(common)) - sum(us) + 1
    seen = set()
    rows = []
    words = []
    for i in range(n):
        if i in seen or b[i] == c[i]:
            continue
        dart = i
        row = 0
        word = []
        for side in (b, c, b, c, b, c):
            assert dart not in seen
            seen.add(dart)
            word.append(dart)
            row ^= 1 << common[dart]
            dart = side[dart]
        assert dart == i
        rows.append(row)
        words.append(word)
    total = 0
    for row in rows:
        total ^= row
    assert total == 0
    absolute_rank = first_betti_mod_two((tuple(range(n)), a, b, c))
    assert shared_rank - rank(rows) == absolute_rank
    if not absolute_rank and shared_rank:
        test_decoder(labels, common, words, b, c)
    return shared_rank, len(rows), absolute_rank


def test_decoder(labels, common, words, b, c):
    n = len(b)
    vertices = Components(2*n)
    surplus = []
    for e in sorted(set(common)):
        left, right = labels[0][e], n + labels[1][e]
        if not vertices.join(left, right):
            surplus.append(e)
    # A full binary rank gives a matching from all cotree columns to odd rows.
    owners = {}

    def assign(e, tried):
        for i, word in enumerate(words):
            if i in tried or sum(common[d] == e for d in word) % 2 == 0:
                continue
            tried.add(i)
            if i not in owners or assign(owners[i], tried):
                owners[i] = e
                return True
        return False

    assert all(assign(e, set()) for e in surplus)
    chosen = {e: words[i] for i, e in owners.items()}
    for shift in range(5):
        levels = {e: (e+shift) % 5 for e in surplus}
        kept = {e for e in surplus if all(
            levels[e] < levels[f] for f in {common[i] for i in chosen[e]}
            if f in levels and f != e)}
        for level in range(4, -1, -1):
            for e in sorted(kept):
                if levels[e] != level:
                    continue
                found = False
                for start in chosen[e]:
                    if common[start] != e:
                        continue
                    dart, shore = start, 0
                    for _ in range(6):
                        dart = (b, c)[shore][dart]
                        if common[dart] in kept:
                            found |= shore == 1 and common[dart] == e
                            break
                        shore = 1 - shore
                assert found
            kept = {e for e in kept if levels[e] < level}


def trials(k, rng):
    n = 4*k
    a = tuple(i - i % 4 + (i+1) % 4 for i in range(n))
    for _ in range(350):
        darts = rng.sample(range(n), n)
        c, b = list(range(n)), list(range(n))
        for i, j in zip(darts[::2], darts[1::2]):
            c[i], c[j] = j, i
        b[:] = c
        t = rng.randrange(1, n//6+1)
        for u in range(t):
            x = darts[6*u:6*u+6]
            for i, j in ((x[1], x[2]), (x[3], x[4]), (x[5], x[0])):
                b[i], b[j] = j, i
        yield a, tuple(b), tuple(c)


if __name__ == '__main__':
    rng = Random(72311)
    fixture = (
        (1, 2, 3, 0, 5, 6, 7, 4, 9, 10, 11, 8),
        (9, 8, 5, 10, 7, 2, 11, 4, 1, 0, 3, 6),
        (3, 10, 11, 0, 5, 4, 7, 6, 9, 8, 1, 2),
    )
    assert check(*fixture) == (1, 2, 0)
    records = [check(*fixture)]
    for k in range(2, 11):
        for a, b, c in trials(k, rng):
            result = check(a, b, c)
            if result is not None:
                records.append(result)
    assert any(r and r == t-1 and not beta for r, t, beta in records)
    assert any(beta > 0 for _, _, beta in records)
    print(f"Verified the exact hexagon rank, binary dependence and native Betti rank "
          f"on {len(records)} connected planar-marginal tables.")
