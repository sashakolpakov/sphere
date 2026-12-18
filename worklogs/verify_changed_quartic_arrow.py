"""Check one changed coefficient against the fine permutations and ordered native rows."""

from itertools import permutations, product

from verify_quartic_rail_equation import inv
from verify_schreier_fibre_forests import ct
from verify_three_residue_quartic import exposed, mul


def walk(actions, start, word):
    i = start
    for g in word:
        i = actions[g][i]
    return i


def data(p, a):
    d = len(p)
    r = list(range(1, d)) + [0]
    mid = mul(inv(a), p, p)
    last = mul(r, p, mid)
    rows = [[i, p[i], mid[i], last[i]] for i in range(d)]
    s = last.index(0)
    return mid, mul(p, last), rows, s, [0] + rows[s][:3]


def changed(p, a, acts, j, colour):
    d, k = len(p), len(acts[0])
    mid, b, rows, s, y = data(p, a)
    assert j != s
    if any(walk(acts, i, y) != (i - 1) % k for i in range(k)):
        return
    if any(walk(acts, i, w) != i for h, w in enumerate(rows) if h not in (j, s) for i in range(k)):
        return
    changed_source = j if colour == "b" else mid[j]
    c = rows[j] if colour == "b" else rows[j][2:] + rows[j][:2]
    n = d * k
    r = list(range(1, n)) + [0]
    p_big = [d * acts[i % d][i // d] + p[i % d] for i in range(n)]
    a_big = [d * (i // d) + a[i % d] for i in range(n)]
    b_big = [d * (i // d) + b[i % d] for i in range(n)]
    coef = a_big if colour == "a" else b_big
    for i in range(k):
        slot = d * i + changed_source
        coef[slot] = d * walk(acts, i, c) + coef[slot] % d

    fine_mid = mul(inv(a_big), p_big, p_big)
    fine_last = mul(r, p_big, fine_mid)
    assert mul(p_big, fine_last) == b_big
    for i in range(k):
        slot = d * i + j
        row = [slot, p_big[slot], fine_mid[slot], fine_last[slot]]
        if colour == "a":
            row = row[2:] + row[:2]
        sheet = row[0] // d
        start = sheet
        path = []
        for g in c:
            path.append(d * sheet + g)
            sheet = acts[g][sheet]
        assert path == row
        assert coef[d * start + changed_source] // d == sheet
    return p_big, a_big, b_big


def reduced(word):
    x = []
    for t in word:
        if x and x[-1] == -t:
            x.pop()
        else:
            x.append(t)
    return x


def inverse_word(word):
    return [-i for i in reversed(word)]


def dihedral(k, q):
    # Words in the free basis y,D. Sheet names in this part are y-exponents.
    p, a = [0, 3, 1, 2], [1, 0, 2, 3]
    words = [[1, 2, -1], [1, -2, -2, -2], [2, -1], [2]]
    mid, b, rows, s, y = data(p, a)
    c = rows[1][2:] + rows[1][:2]
    assert b == list(range(4)) and mid[1] == 2 and s == 0

    def sub(w):
        return reduced([t for g in w for t in words[g]])

    assert sub(rows[2]) == sub(rows[3]) == []
    assert sub(y) == [1] and sub(c) == [2, -1, -2]

    def read(i, w):
        labels = []
        for t in w:
            if t == 1:
                if i == 0:
                    labels.append(k + 1)
                i = (i + 1) % k
            elif t == -1:
                i = (i - 1) % k
                if i == 0:
                    labels.append(-k - 1)
            elif t == 2:
                labels.append(i + 1)
                i = (q - i) % k
            else:
                i = (q - i) % k
                labels.append(-i - 1)
        return i, reduced(labels)

    # The numerical copy at exponent i is -i mod k.
    acts = [[(-read((-j) % k, w)[0]) % k for j in range(k)] for w in words]
    p_big, a_big, b_big = changed(p, a, acts, 1, "a")
    n = len(p_big)
    r = list(range(1, n)) + [0]
    assert ct(a_big) + ct(mul(r, a_big)) == n + 1
    assert b_big == list(range(n)) and exposed(b_big, p_big[0])
    assert ct(mul(r, p_big, p_big)) == 1

    for i in range(k):
        j = (i + 1) % k
        special = [-k - 1] if i == (q - 1) % k else []
        assert read(i, sub(c)) == (j, reduced([i + 1] + special + [-j - 1]))
    t = read(0, words[0])[0] or k
    end, m = read(0, [1] * t + inverse_word(words[0]))
    assert end == 0
    # After the changed rows: h=1 and all d_i coincide.
    assert reduced([1 if v > 0 else -1 for v in m if abs(v) <= k]) == [-1]


if __name__ == "__main__":
    hits = set()
    for p, a in product(permutations(range(2)), repeat=2):
        _, _, _, s, _ = data(p, a)
        for acts in product(permutations(range(3)), repeat=2):
            for side in "ab":
                if changed(p, a, acts, 1 - s, side):
                    hits.add(side)
    assert hits == {"a", "b"}
    for k in range(1, 27):
        for q in range(k):
            dihedral(k, q)
    print("Verified both coefficient rotations and every dihedral free-word elimination through index 26.")
