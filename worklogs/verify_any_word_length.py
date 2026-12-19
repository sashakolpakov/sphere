"""Check the fixed-rotation transfer with unrestricted cyclic word lengths.

Run python3 -B worklogs/verify_any_word_length.py. No packages.
"""

from collections import Counter, defaultdict
from itertools import permutations, product
from math import comb, prod
from random import Random

RNG = Random(7844)
STATS = Counter()


def compose(a, b):
    return {x: a[y] for x, y in b.items()}


def partition(*perms):
    unseen = set(perms[0])
    groups, idx = [], {}
    while unseen:
        part = [unseen.pop()]
        for x in part:
            idx[x] = len(groups)
            for p in perms:
                if p[x] in unseen:
                    unseen.remove(p[x])
                    part.append(p[x])
        groups.append(part)
    return groups, idx


def cycles(p):
    return partition(p)[0]


def walk(turns):
    return [p for step in turns for p in step]


def make(words):
    stars, rot, link, mate = defaultdict(list), {}, {}, {}
    for word in words:
        pairs = []
        for x in word:
            a = len(mate)
            mate[a], mate[a + 1] = a + 1, a
            pairs.append((a, a + 1))
            stars[abs(x)].append(a + (x < 0))
        for (_, a), (b, _) in zip(pairs, pairs[1:] + pairs[:1]):
            link[a], link[b] = b, a
    for ports in stars.values():
        for a, b in zip(ports, ports[1:] + ports[:1]):
            rot[a] = b
            rot[mate[b]] = mate[a]
    return rot, link, mate


def components(rot, link):
    return len(partition(rot, link)[0])


def check(state):
    rot, link, mate = state
    assert rot.keys() == link.keys() == mate.keys()
    stars, idx = partition(rot)
    for x in rot:
        assert mate[mate[x]] == x and idx[mate[x]] != idx[x]
        assert link[link[x]] == x != link[x]
        assert rot[mate[rot[x]]] == mate[x]
    b = components(rot, link)
    return len(stars) + len(cycles(compose(link, rot))) - len(rot) // 2 == 2 * b


def rows(state):
    rot, link, mate = state
    theta = compose(link, mate)
    poles, tags = partition(rot)
    letter = {}
    for i, star in enumerate(poles):
        if i not in letter:
            number = 1 + len(letter) // 2
            j = tags[mate[star[0]]]
            letter[i], letter[j] = number, -number
    words, turns = [], []
    visited = set()
    for cycle in cycles(theta):
        if cycle[0] in visited:
            continue
        row = [(p, mate[p]) for p in cycle]
        visited.update(walk(row))
        turns.append(row)
        words.append([letter[tags[p]] for p in cycle])
    return words, turns


def rank(words):
    basis = {}
    for word in words:
        z = 0
        for x in word:
            z ^= 1 << abs(x)
        while z:
            b = z.bit_length()
            if b not in basis:
                basis[b] = z
                break
            z ^= basis[b]
    return len(basis)


def check_relators(words, removed, r):
    if r > 3 or not removed:
        return
    group = list(permutations(range(3)))
    inv = {g: tuple(g.index(i) for i in range(3)) for g in group}
    for choice in product(group, repeat=r):
        values = {i + 1: g for i, g in enumerate(choice)}
        values.update({-k: inv[g] for k, g in values.items()})

        def holds(word, values=values):
            acc = group[0]
            for x in word:
                acc = tuple(values[x][i] for i in acc)
            return acc == group[0]

        if all(holds(w) for i, w in enumerate(words) if i not in removed):
            assert all(holds(words[i]) for i in removed)
        STATS["S3 assignments"] += 1


def restrict(p, gone):
    out = {}
    for x, y in p.items():
        if x not in gone:
            while y in gone:
                y = p[y]
            out[x] = y
    return out


def potential(state):
    rot, link, _ = state
    return len(link) // 2 - len(cycles(rot)) + components(rot, link)


def delete_tree(state):
    rot, link, mate = state
    r = len(cycles(rot)) // 2
    words, turns = rows(state)
    theta, rev = compose(link, mate), compose(mate, rot)
    f = compose(link, rot)
    assert compose(theta, rev) == f
    parts, idx = partition(theta, rev)
    assert len(parts) - 1 == len(words) - r
    assert len(cycles(f)) + len(cycles(theta)) == len(link) // 2 + 2 * len(parts)
    removed, gone = set(), set()
    labels = list(range(len(parts)))
    for i in RNG.sample(range(len(words)), len(words)):
        x, y = turns[i][0]
        a, b = labels[idx[x]], labels[idx[y]]
        if a != b:
            labels = [a if u == b else u for u in labels]
            removed.add(i)
            gone.update(walk(turns[i]))
    assert len(removed) == len(parts) - 1
    check_relators(words, removed, r)
    ans = tuple(restrict(p, gone) for p in state)
    new, _ = rows(ans)
    assert check(ans) and len(new) == rank(new) == r
    assert potential(ans) <= potential(state)
    STATS["redundant rows removed"] += len(removed)
    return ans


def install(rot, learned, a, b):
    inv = {y: x for x, y in rot.items()}
    start = a
    while True:
        assert learned.setdefault(a, b) == b
        assert learned.setdefault(b, a) == a
        a, b = rot[a], inv[b]
        if a == start:
            break


def erase(state, used):
    rot, link, mate = state
    gone = set(used)
    out = {}
    for x, y in link.items():
        if x not in gone:
            while y in gone:
                y = link[used[y]]
            out[x] = y
    return restrict(rot, gone), out, restrict(mate, gone)


def remove_singletons(state):
    original = state
    marks = set()
    while True:
        _, turns = rows(state)
        possible = [row[0] for row in turns if len(row) == 1]
        if not possible:
            break
        x, y = RNG.choice(possible)
        marks.update((x, y))
        used = {}
        install(state[0], used, x, y)
        after = erase(state, used)
        assert check(after)
        assert potential(after) <= potential(state)
        words, _ = rows(after)
        assert len(words) == rank(words)
        state = after
        STATS["singleton removals"] += 1
    rot, link, mate = original
    learned = {}
    while marks - learned.keys():
        for x in sorted(marks - learned.keys()):
            y = link[x]
            while y in learned:
                y = link[learned[y]]
            if y in marks:
                install(rot, learned, x, y)
                break
        else:
            raise AssertionError("no available marked turn")
    assert erase(original, learned) == state
    assert all(mate[x] == y for x, y in learned.items())
    return state, learned


def remove_binary(state):
    rot, link, mate = state
    _, turns = rows(state)
    gone = {x for row in turns if len(row) == 2 for x in walk(row)}
    # Cross a contracted link before taking the next local rotation step.
    merged = restrict({x: rot[link[x] if x in gone else x] for x in rot}, gone)
    out = merged, restrict(link, gone), restrict(mate, gone)
    words, _ = rows(out)
    assert check(out) and len(words) == rank(words) == len(cycles(merged)) // 2
    assert potential(out) == potential(state)
    assert all(len(row) >= 3 for row in words)
    STATS["binary contractions"] += len(gone) // 4
    return out, gone


def triangulate(state):
    rot, link, mate = state
    _, turns = rows(state)
    new, pairs = dict(rot), dict(mate)
    triangles = []
    a = max(rot, default=-1) + 1
    for row in turns:
        if len(row) >= 4:
            STATS["long rows"] += 1
        while len(row) > 3:
            # One new letter with two occurrences in opposite directions.
            for i, j in ((a, a + 1), (a + 2, a + 3)):
                pairs[i], pairs[j] = j, i
            for i, j in ((a, a + 3), (a + 1, a + 2)):
                new[i], new[j] = j, i
            triangles.append(row[:2] + [(a, a + 1)])
            row = [(a + 2, a + 3)] + row[2:]
            a += 4
        triangles.append(row)
    links = {}
    for row in triangles:
        for (_, x), (y, _) in zip(row, row[1:] + row[:1]):
            links[x], links[y] = y, x
    out = new, links, pairs
    assert check(out)
    assert components(new, links) == components(rot, link)
    assert len(triangles) == len(rot) // 2 - len(cycles(rot))
    words, _ = rows(out)
    assert len(triangles) == rank(words)
    assert all(len(row) == 3 for row in words)
    used = set()
    for x in rot:
        y = links[x]
        while y not in rot:
            used.update((y, new[y]))
            y = links[new[y]]
        assert y == link[x]
    assert used == new.keys() - rot.keys()
    return {x: pairs[x] for x in rot}, len(triangles)


def test(state):
    rot, link, mate = state
    assert check(state) and components(rot, link) == 1
    assert rank(rows(state)[0]) == len(cycles(rot)) // 2
    balanced = delete_tree(state)
    no_pins, learned = remove_singletons(balanced)
    polygons, gone = remove_binary(no_pins)
    recovered, count = triangulate(polygons)
    assert count <= max(0, len(rot) // 2 - len(cycles(rot)))
    # Recover all pairings from the surviving ports and the contraction mask.
    pre_rot, pre_link, _ = no_pins
    known = {}
    for x, y in recovered.items():
        install(pre_rot, known, x, y)
    while len(known) < len(pre_rot):
        for x in set(known) & gone:
            if pre_link[x] not in known:
                install(pre_rot, known, pre_link[x], pre_link[known[x]])
                break
        else:
            raise AssertionError("no outgoing contraction link")
    known.update(learned)
    assert known == balanced[2]
    restored = {}
    for x, y in known.items():
        install(rot, restored, x, y)
    assert restored == mate
    STATS["full reversals recovered"] += 1


def insertion_check(words0, sizes):
    """For pinned base words, the new binary columns suffice by the forest proof."""
    rot, link, mate = make(words0)
    assert check((rot, link, mate))
    _, turns = rows((rot, link, mate))
    sites, high, extra = [], max(rot) + 1, {}
    for sites_in_word, word in zip(sizes, turns):
        for _ in range(sites_in_word):
            x, _ = RNG.choice(word)
            y = link[x]
            a, b = high, high + 1
            high += 2
            link[x], link[a], link[b], link[y] = a, x, y, b
            rot[a], rot[b] = b, a
            sites.append((a, b))

    def count(remaining):
        if not remaining:
            STATS["inserted pairing checks"] += 1
            state = rot, link, {**mate, **extra}
            assert check(state)
            return int(rank(rows(state)[0]) == len(cycles(rot)) // 2)
        total = 0
        a, b = remaining[0]
        for j in range(1, len(remaining)):
            for c, d in (remaining[j], remaining[j][::-1]):
                extra[a], extra[b], extra[c], extra[d] = c, d, a, b
                total += count(remaining[1:j] + remaining[j + 1 :])
        return total

    expected = prod(0 if s % 2 else comb(s, s // 2) // (s // 2 + 1) for s in sizes)
    assert count(sites) == expected


def main():
    for sizes in ((2, 0), (1, 1), (2, 2), (2, 4), (1, 5), (4, 4), (8, 0)):
        insertion_check([[1, 1, -1], [2, 1, -1]], sizes)
    for n in range(1, 14):
        test(make([[x] for x in range(1, n + 1)] + [list(range(1, n + 1))]))
        long = [[x] + [1, -1] * (1 + x % 4) for x in range(1, n + 1)]
        binary = [[x, x + 1] for x in range(n, n + 4)]
        test(make(long + binary))
    # Random stress cases need only binary rank, so they also test the
    # rotation and reconstruction steps outside the trivial-group locus.
    for _ in range(1200):
        r = RNG.randint(1, 4)
        m = RNG.randint(2 * r - 1, 2 * r + 4)
        word = list(range(1, r + 1)) + [RNG.randint(1, r) for _ in range(m - r)]
        RNG.shuffle(word)
        rows0 = [[] for _ in range(RNG.randint(r, min(r + 2, m)))]
        for i, x in enumerate(word):
            rows0[i % len(rows0)].append(RNG.choice((-x, x)))
        state = make(rows0)
        if check(state) and components(*state[:2]) == 1 and rank(rows0) == r:
            test(state)
    for key, val in sorted(STATS.items()):
        print(key, val)


if __name__ == "__main__":
    main()
