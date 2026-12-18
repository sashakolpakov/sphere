"""Trace both signs of every P arrow in the original four-residue equations."""

from random import Random

from verify_imprimitive_quartic_factors import clock, lift, planar
from verify_quartic_rail_equation import inv
from verify_schreier_fibre_forests import ct
from verify_three_residue_quartic import exposed


def reduced(letters):
    s = []
    for x in letters:
        if s and s[-1] == -x:
            s.pop()
        else:
            s.append(x)
    return tuple(s)


def chain(*args):
    v = list(range(len(args[0])))
    for w in args:
        v = [w[i] for i in v]
    return v


def check(p, u):
    k = len(p)
    t = clock(k)
    idle = list(range(k))
    h = inv(p)
    d = chain(h, u, p)
    y = inv(d)
    b = chain(t, y)
    v = chain(h, b, p)
    assert chain(p, v, h, h, u, p) == t

    # Words read in P and the fixed U. Negative powers use capital letters.
    yw = "PUp"
    hw = "p" + yw

    def inverse(word):
        return word[::-1].swapcase()

    aw = yw + "p"
    fw = yw + inverse(hw) * 3
    gw = inverse(hw) * 2 + inverse(fw)

    def path(i, word):
        labels = []
        for c in word:
            if c == "p":
                labels.append(i + 1)
            i = {"p": p, "P": h, "u": u, "U": inv(u)}[c][i]
            if c == "P":
                labels.append(-i - 1)
        return i, reduced(labels)

    words = [aw, fw, gw, hw]
    regs = [[path(i, w) for i in idle] for w in words]
    q = lift([0, 3, 1, 2], [[item[0] for item in a] for a in regs])
    left = lift([1, 0, 2, 3], [idle, idle, u, idle])
    right = lift([0, 1, 2, 3], [v, idle, idle, idle])
    r = clock(4 * k)
    middle = chain(q, q, inv(left))
    last = chain(middle, q, r)
    assert chain(last, q) == right
    assert ct(chain(q, q, r)) == ct(chain(u, d, v, y))
    assert planar(left) == planar(u)
    assert planar(right) == planar(v)
    if planar(v):
        f = chain(v, t)
        orbit = {0}
        j = f[0]
        while j:
            orbit.add(j)
            j = f[j]
        assert exposed(right, q[0]) == (p[-1] in orbit)
    out = {}
    for j in range(4 * k):
        seq = [j, q[j], middle[j]]
        if last[j]:
            seq.append(last[j])
        row = reduced(s for z in seq for s in regs[z % 4][z // 4][1])
        if j % 4:
            assert not row
            continue
        i = h[j // 4]
        expected = [-i - 1]
        if i != k - 1:
            expected.extend([-h[t[i]] - 1, h[b[i]] + 1, b[i] + 1])
        assert row == reduced(expected)
        out[i] = row
    return out, v


if __name__ == "__main__":
    rows, v = check([2, 3, 4, 1, 0], [4, 3, 2, 1, 0])
    assert v == [4, 0, 1, 2, 3]
    killed = set()
    for i in (4, 1, 0, 3, 2):
        assert reduced(z for z in rows[i] if abs(z) not in killed) == (-i - 1,)
        killed.add(i + 1)
    rng = Random(20261218)
    for trial in range(500):
        k = rng.randrange(1, 30)
        check(rng.sample(range(k), k), rng.sample(range(k), k))
    print(
        "Verified free substitution on 500 actions and the positive five-copy example."
    )
