"""Compare the two sorted-bank returns to the signed matching circuits."""

from collections import Counter, deque
from random import Random

from verify_positive_tree_branch_extension import (
    cyclic_word, cycles, inverse, invert_word, product, word_rows,
)


def verify(rng, packets, width):
    n = packets * width
    queue = deque()
    order = []
    born = 0
    while born < packets or queue:
        if not queue or (born < packets and rng.randrange(2)):
            item = (born, 0)
            born += 1
        else:
            item = queue.popleft()
        order.append(item)
        j, k = item
        if k + 1 < width:
            queue.append((j, k + 1))
    ix = {j: i for i, j in enumerate(order)}
    f = tuple(ix[j, (k+1) % width] for j, k in order)
    cut = {ix[j, width-1] for j in range(packets)}
    assert [f[i] for i in range(n) if i not in cut] == sorted(f[i] for i in range(n) if i not in cut)
    pair = list(range(packets))
    shuffled = rng.sample(range(packets), packets)
    for j, k in zip(shuffled[::2], shuffled[1::2]):
        if width % 2 or rng.randrange(2):
            pair[j], pair[k] = k, j
    h = tuple(ix[pair[j], width-1-k] for j, k in order)
    assert all(i != j for i, j in enumerate(h))
    letters = [
        () if pair[j] == j else ((j+1,) if j < pair[j] else (-pair[j]-1,))
        for j, _ in order
    ]

    # Four lists E_I, E_J, a, b in separate storage, with the actual circular order below.
    clock = []
    for i in range(n):
        clock += [i, 2*n+i]
    for i in reversed(range(n)):
        clock += [n+i, 3*n+i]
    pi = tuple(n+h[i] for i in range(n)) + h
    s = list(range(2*n))
    eo = [i for i in clock if i < 2*n]
    for i, j in zip(eo, eo[1:] + eo[:1]):
        s[i] = j
    sp = product(s, pi)
    moving = sp + tuple(3*n+h[i] for i in range(n)) + tuple(2*n+h[i] for i in range(n))
    independent = [(i+1,) for i in range(n)]
    gi = independent + [(-h[i]-1,) for i in range(n)]
    extra = independent + [(-h[i]-1,) for i in range(n)]
    for partial in (False, True):
        fold = list(range(4*n))
        for i in range(n):
            if not (partial and i in cut):
                j = f[i] if partial else i
                a, b = 2*n+i, 3*n+j
                fold[a], fold[b] = b, a
        actual = word_rows(product(fold, moving), gi+extra)
        d = product(inverse(f), h) if partial else h
        expected = Counter()
        for c in cycles(d):
            if partial and cut.intersection(c):
                continue
            w = tuple(i+1 for i in c)
            expected[cyclic_word(w)] += 1
            expected[cyclic_word(invert_word(w))] += 1
        assert actual == word_rows(sp, gi) + expected
    assert not word_rows(pi, letters+letters)
    c = tuple((i+1) % n for i in range(n))
    u = product(c, product(h, inverse(c)))
    circuits = Counter()
    seen = set()
    for start in range(n):
        if start in seen:
            continue
        i = start
        word = []
        while True:
            seen.add(i)
            word.extend(letters[i])
            i = h[i]
            seen.add(i)
            word.extend(letters[(i-1) % n])
            i = u[i]
            if i == start:
                break
        if start:
            for w in (word, invert_word(word)):
                if cyclic_word(w):
                    circuits[cyclic_word(w)] += 1
    assert word_rows(sp, letters+letters) == circuits


if __name__ == "__main__":
    rng = Random(6283)
    for count in (2, 4, 6, 10):
        for width in range(1, 7):
            for _ in range(12):
                verify(rng, count, width)
    print("Checked both folds before substitutions and the based splice after substitutions.")
