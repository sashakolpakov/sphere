"""Exact base-map and symbolic stopping checks, not a native gem conversion."""


def cycles(p):
    unseen = set(p)
    answer = []
    while unseen:
        a = next(iter(unseen))
        cycle = []
        while a in unseen:
            unseen.remove(a)
            cycle.append(a)
            a = p[a]
        answer.append(cycle)
    return answer


rotations = [
    [(1, 0), (5, 0)],
    [(2, 1), (7, 1)],
    [(2, 0), (3, 0), (6, 0)],
    [(1, 1), (5, 1), (4, 1)],
    [(4, 0), (7, 0)],
    [(3, 1), (6, 1)],
]
rotation = {
    a: row[(i + 1) % len(row)]
    for row in rotations
    for i, a in enumerate(row)
}
face = {a: rotation[(a[0], 1 - a[1])] for a in rotation}
faces = cycles(face)
assert sorted(map(len, faces)) == [2, 2, 10]
assert 6 - 7 + len(faces) == 2

# The specified mate maps reverse the three actual spot rotations.
mates = [
    {2: 1, 7: 5},
    {1: 2, 4: 3, 5: 6},
    {3: 4, 6: 7},
]
for j, mate in enumerate(mates):
    plus = [a[0] for a in rotations[2 * j]]
    minus = [a[0] for a in rotations[2 * j + 1]]
    mapped = [mate[a] for a in minus]
    reversed_plus = plus[::-1]
    assert any(
        mapped == reversed_plus[k:] + reversed_plus[:k]
        for k in range(len(plus))
    )
turn_next = {incoming: outgoing for mate in mates for incoming, outgoing in mate.items()}
assert sorted(sorted(c) for c in cycles(turn_next)) == [[1, 2], [3, 4], [5, 6, 7]]


def chain_map(r):
    words = {}
    for i in range(r):
        words["p", i] = [("x", i), ("y", i)] + (
            [("x", i + 1), ("y", i + 1)] if i + 1 < r else []
        )
        words["q", i] = [("y", i), ("z", i)]
        words["t", i] = [("x", i), ("y", i), ("z", i)]
    darts = {}
    for word, letters in words.items():
        for j, a in enumerate(letters):
            b = letters[(j + 1) % len(letters)]
            darts[a, 1, word] = (word, j, 0)
            darts[b, -1, word] = (word, j, 1)
    rotation = {}
    for i in range(r):
        p, q, t = ("p", i), ("q", i), ("t", i)
        ym = [q, t, p] + ([("p", i - 1)] if i else [])
        xp = ym[1:][::-1]
        zm = [q, t]
        lists = {
            ("x", 1): xp, ("x", -1): xp[::-1],
            ("y", -1): ym, ("y", 1): ym[::-1],
            ("z", -1): zm, ("z", 1): zm[::-1],
        }
        for (letter, side), order in lists.items():
            seq = [darts[(letter, i), side, word] for word in order]
            for j, dart in enumerate(seq):
                rotation[dart] = seq[(j + 1) % len(seq)]
    face = {d: rotation[(d[0], d[1], 1 - d[2])] for d in rotation}
    faces = cycles(face)
    assert len(faces) == 3 * r
    assert sum(len(f) == 2 for f in faces) == 3 * r - 1
    assert 6 * r - sum(map(len, words.values())) + len(faces) == 2


def family(r):
    words = []
    for i in range(r - 1):
        words += [
            [(f"x{i}", 1), (f"y{i}", 1), (f"u{i}", -1)],
            [(f"u{i}", 1), (f"x{i+1}", 1), (f"y{i+1}", 1)],
        ]
    words.append([(f"x{r-1}", 1), (f"y{r-1}", 1)])
    for i in range(r):
        words += [
            [(f"y{i}", 1), (f"z{i}", 1)],
            [(f"x{i}", 1), (f"y{i}", 1), (f"z{i}", 1)],
        ]
    cores = []
    for i in range(r):
        core = {f"x{i}", f"z{i}"}
        if i == 0:
            core.add(f"y{i}")
        else:
            occurrences = [
                (wi, li)
                for wi, word in enumerate(words)
                for li, (name, sign) in enumerate(word)
                if name == f"y{i}"
            ]
            assert len(occurrences) == 4
            # Any legal geometric 2+2 consecutive split has the same
            # properties checked here; this is a symbolic representative.
            for j, (wi, li) in enumerate(occurrences):
                name = f"y{i}_{j // 2}"
                words[wi][li] = (name, words[wi][li][1])
                core.add(name)
            words.append([(f"y{i}_0", 1), (f"y{i}_1", -1)])
        cores.append(core)
    return words, cores


for r in range(1, 9):
    chain_map(r)
    words, cores = family(r)
    all_names = {name for word in words for name, sign in word}
    assert len(all_names) == len(words) == 5 * r - 2
    assert sum(map(len, words)) == 13 * r - 6
    assert max(map(len, words)) <= 3
    degrees = {name: sum(name == a for w in words for a, _ in w) for name in all_names}
    assert max(degrees.values()) <= 3
    for word in words:
        names = {a for a, _ in word}
        assert len(names) == len(word)
        for core in cores:
            assert len(names & core) != 1
    known = {f"x{i}" for i in range(r)}
    while True:
        previous = set(known)
        for word in words:
            unknown = {name for name, _ in word} - known
            if len(unknown) == 1:
                known.update(unknown)
        if known == previous:
            break
    assert known == all_names
    print(f"r={r}: genus={len(words)}, crossings={sum(map(len, words))}, stopping cores={r}")

print("Base and chain plane maps, mate orders, ternary counts, and all stopping predicates pass.")
