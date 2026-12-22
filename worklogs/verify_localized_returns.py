"""Find the local nonsingular blocks from internal port marks, with hidden mates."""

from collections import Counter
from random import Random

from verify_registration_blocks import rank


def mask(word):
    b = 0
    for i in word:
        b ^= 1 << i
    return b


def marked_input(m, rows, rng):
    basis = []
    for i, w in enumerate(rows):
        if rank([mask(rows[j]) for j in basis] + [mask(w)]) > len(basis):
            basis.append(i)
    if len(basis) != m:
        return
    matching = {}

    def assign(i, seen):
        for j in rows[i]:
            if j in seen or not (mask(rows[i]) >> j) & 1:
                continue
            seen.add(j)
            if j not in matching or assign(matching[j], seen):
                matching[j] = i
                return True
        return False

    for i in basis:
        assert assign(i, set())
    column = {i: j for j, i in matching.items()}
    reach = [set(rows[matching[j]]) for j in range(m)]
    for j in range(m):
        for S in reach:
            if j in S:
                S.update(reach[j])
    block = [frozenset(k for k in reach[j] if j in reach[k]) for j in range(m)]
    names = rng.sample(range(2 * m), 2 * m)
    mates = {names[j]: names[j ^ 1] for j in range(2 * m)}
    order = Counter()
    marks = {j: {} for j in names}
    turns = {}
    for i, w in enumerate(rows):
        left = []
        right = []
        keep = block[column[i]] if i in column else set()
        size = sum(j in keep for j in w)
        for j in w:
            z = 2 * j + rng.randrange(2)
            p, q = names[z], names[z ^ 1]
            index = order[j]
            order[j] += 1
            left.append((p, index))
            right.append((q, index))
            if j in keep:
                marks[p][index] = marks[q][index] = size
        for a, b in zip(right, left[1:] + left[:1]):
            turns[a] = b
            turns[b] = a
    truth = {frozenset(names[2 * j + k] for j in B for k in (0, 1)) for B in block}
    return turns, marks, mates, truth


def component(turns, marks, known):
    # This search has no access to the hidden pairing or to the rows.
    paths = {}
    for p in marks:
        if p in known:
            continue
        for i in marks[p]:
            t, j = turns[p, i]
            while j not in marks[t] and t in known:
                t, j = turns[known[t], j]
            if j in marks[t]:
                assert marks[t][j] == marks[p][i]
                paths[p, i] = (t, j)
    for root in sorted(set(marks) - set(known)):
        todo = [root]
        seen = {root}
        valid = True
        for p in todo:
            for i in marks[p]:
                if (p, i) not in paths:
                    valid = False
                    continue
                u, _ = paths[p, i]
                if u not in seen:
                    todo.append(u)
                    seen.add(u)
        if valid:
            return frozenset(seen), paths
    raise AssertionError("no complete component")


def check(m, words, rng, stats):
    data = marked_input(m, words, rng)
    if not data:
        return
    turns, marks, mates, truth = data
    known = {}
    stats["instances"] += 1
    while len(known) < 2 * m:
        sites, paths = component(turns, marks, known)
        assert sites in truth
        assert all(mates[p] in sites for p in sites)
        truth.remove(sites)
        stats["blocks"] += 1
        if len(sites) > 2:
            stats["large"] += 1
        ports = {(p, i) for p in sites for i in marks[p]}
        tri = []
        short = []
        while ports:
            u = min(ports)
            word = []
            p, i = u
            while True:
                word.append(min(p, mates[p]))
                ports.remove((p, i))
                ports.remove((mates[p], i))
                p, i = paths[mates[p], i]
                if (p, i) == u:
                    break
            assert len(word) == marks[p][i]
            (tri if len(word) == 3 else short).append(mask(word))
        assert rank(short + tri) == len(sites) // 2
        assert rank(short) == len(sites) // 2 - len(tri)
        if tri and short:
            stats["mixed"] += 1
        known.update({p: mates[p] for p in sites})
    assert not truth


def main():
    rng = Random(6033)
    stats = Counter()
    for m in range(2, 21):
        for _ in range(50):
            words = [
                rng.choices(range(m), k=rng.choice((2, 3, 3, 3))) for _ in range(2 * m)
            ]
            check(m, words, rng, stats)
    assert stats["mixed"] and stats["instances"] and stats["large"]
    print(stats)


if __name__ == "__main__":
    main()
