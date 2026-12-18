"""Compare multi-arrow seam words with the original free-mother first returns."""
from itertools import permutations
from random import Random

from verify_tree_shore_positive_cycles import compose, cycles, inverse
from verify_two_block_cubic_six_words import filled_group, regina


def marked_contours(l, m, marks):
    index = {site: i for i, site in enumerate(marks)}
    li, mi = inverse(l), inverse(m)
    comm = compose(l, compose(mi, compose(li, m)))
    readings = []
    for orbit in cycles(comm):
        word = []
        for site in orbit:
            if site in index:
                word.append(2 * index[site])
            back = mi[li[m[site]]]
            if back in index:
                word.append(2 * index[back] + 1)
        if word:
            readings.append(word)
    return readings


def successor(readings, n):
    p = [None] * n
    for word in readings:
        for x, y in zip(word, word[1:] + word[:1]):
            p[x] = y
    assert None not in p
    return tuple(p)


def circle(words):
    return sorted(min(tuple(word[i:] + word[:i]) for i in range(len(word)))
                  for word in words)


def presentation(n, words):
    g = regina.GroupPresentation(n)
    for word in words:
        rel = regina.GroupExpression()
        for x in word:
            rel.addTermLast(abs(x) - 1, 1 if x > 0 else -1)
        g.addRelation(rel)
    return g


def check(l, m, marks, sigma):
    b = len(marks)
    lifted = list(range(len(l)))
    for i, mark in enumerate(marks):
        lifted[mark] = marks[sigma[i]]
    mp = compose(m, lifted)
    inv = inverse(sigma)
    phi = successor(marked_contours(l, m, marks), 2 * b)
    rho = tuple(phi[x ^ 1] for x in range(2 * b))
    new_twin = tuple(2 * inv[x // 2] if x % 2 else 2 * sigma[x // 2] + 1
                     for x in range(2 * b))
    predicted = [[-(inv[x // 2] + 1) if x % 2 else x // 2 + 1 for x in face]
                 for face in cycles(compose(rho, new_twin))]
    actual = [[-(x // 2 + 1) if x % 2 else x // 2 + 1 for x in face]
              for face in marked_contours(l, mp, marks)]
    assert circle(actual) == circle(predicted)
    seam_words = [[x + 1 for x in cyc] for cyc in cycles(sigma)]
    reduced = presentation(b, seam_words + predicted)
    native = filled_group(dict(l=l, m=mp), ("l", "m", "mLMl"))
    assert native.abelianisation() == reduced.abelianisation()
    for group in (native, reduced):
        group.simplify()
    assert (native.countGenerators() == 0) == (reduced.countGenerators() == 0)
    good = native.countGenerators() == 0
    return good and len(cycles(compose(l, mp))) == 1 and tuple(range(b)) != sigma


def recover(l, mp, ordering):
    n = len(l)
    component = {i: part[0] for part in cycles(l) for i in part}
    kept = set()
    for i in ordering:
        tail, head = component[i], component[mp[i]]
        if tail != head:
            kept.add(i)
            component = {j: tail if value == head else value for j, value in component.items()}
    assert len(kept) == len(cycles(l)) - 1
    marks = sorted(set(range(n)) - kept)
    m = list(mp)
    for first in marks:
        start = mp[first]
        end = start
        while end in kept:
            end = mp[end]
        m[end] = start
    assert all(len(set(part) & set(marks)) == 1 for part in cycles(m))
    assert len(cycles(m)) + len(cycles(l)) == n + 1
    assert len(cycles(compose(l, m))) == 1
    im = inverse(m)
    sigma = tuple(marks.index(im[mp[i]]) for i in marks)
    for site in range(n):
        old = marks[sigma[marks.index(site)]] if site in marks else site
        assert m[old] == mp[site]
    return m, marks, sigma


def test():
    random = Random(1407)
    total = successful_splices = 0
    for n in range(4, 14):
        for trial in range(3):
            rows = [[[0]], [[0]]]
            for site in range(1, n):
                side = random.randrange(2)
                random.choice(rows[side]).append(site)
                rows[1 - side].append([site])
            for half in rows:
                for orbit in half:
                    random.shuffle(orbit)
            l, m = (successor(half, n) for half in rows)
            marks = [random.choice(orbit) for orbit in random.sample(rows[1], min(5, len(rows[1])))]
            for sigma in permutations(range(len(marks))):
                successful_splices += check(l, m, marks, sigma)
                total += 1
    for n in range(1, 20):
        for trial in range(4):
            l = tuple(random.sample(range(n), n))
            t = tuple(range(1, n)) + (0,)
            mp = compose(inverse(l), t)
            m, marks, sigma = recover(l, mp, random.sample(range(n), n))
            check(l, m, marks, sigma)
    assert successful_splices > 0
    print(f"{total} shuffles agree on the literal signed face words and group checks; "
          f"{successful_splices} nonidentity shuffles certify a full-clock passing action. "
          "76 arbitrary polygons reconstruct at the same degree.")


if __name__ == "__main__":
    test()
