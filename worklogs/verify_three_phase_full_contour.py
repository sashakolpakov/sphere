"""Check coarse Schreier words, literal permutations and the intrinsic inverse."""

from collections import Counter
from random import Random


def product(*perms):
    values = list(range(len(perms[0])))
    for perm in perms:
        values = [perm[i] for i in values]
    return tuple(values)


def inverse(p):
    inv = [0] * len(p)
    for i, j in enumerate(p):
        inv[j] = i
    return tuple(inv)


def cycles(p):
    unseen = set(range(len(p)))
    out = []
    while unseen:
        i = min(unseen)
        cycle = []
        while i in unseen:
            unseen.remove(i)
            cycle.append(i)
            i = p[i]
        out.append(cycle)
    return out


def check_symbolic():
    x = ((1, "U"), (0, "V"), (2, "B"))
    y = ((1, ""), (2, ""), (0, "R"))
    records = []
    for word in ((x, y), (x, x, y, y, y)):
        unseen = set(range(3))
        while unseen:
            phase = min(unseen)
            letters = []
            while phase in unseen:
                unseen.remove(phase)
                for arrow in word:
                    phase, label = arrow[phase]
                    letters.append(label)
            records.append("".join(letters))
    assert records == ["UBR", "V", "UVR", "VUR", "BBR"]

    def reduce(word):
        stack = []
        for x in word:
            if stack and stack[-1] == x.swapcase():
                stack.pop()
            else:
                stack.append(x)
        return "".join(stack)

    # P and Q in upper case, their inverses in lower case.
    expansion = {"V": "P", "B": "P", "R": "ppQ", "U": "qPPp"}
    images = [reduce("".join(expansion[x] for x in word)) for word in records]
    assert images == ["", "P", "", "PqpQ", "Q"]


def check_lift(p, q, rng):
    d = len(p)
    r = product(inverse(p), inverse(p), q)
    u = product(inverse(r), inverse(p))
    x = tuple(j * d + k for j, transport in ((1, u), (0, p), (2, p)) for k in transport)
    t = tuple(
        j * d + k
        for j, transport in ((1, range(d)), (2, range(d)), (0, r))
        for k in transport
    )
    original_a = product(x, t)
    original_w = product(t, original_a, inverse(t), original_a, t)
    second_return = product(x, x, t, t, t)
    assert sorted(map(len, cycles(original_w))) == sorted(
        map(len, cycles(second_return))
    )
    assert Counter(map(len, cycles(t))) == Counter(3 * len(c) for c in cycles(r))
    expected = (
        tuple(range(d)),
        product(p, inverse(q), inverse(p), q),
        q,
    )
    assert second_return == tuple(
        i * d + j for i, perm in enumerate(expected) for j in perm
    )
    assert original_a[d : 2 * d] == tuple(d + j for j in p)
    if any(len(c) != 3 for c in cycles(p)):
        return
    assert r == product(p, q)
    names = tuple(rng.sample(range(3 * d), 3 * d))
    anew = product(inverse(names), original_a, names)
    tnew = product(inverse(names), t, names)
    phase = {j for c in cycles(anew) if len(c) == 3 for j in c}
    assert phase == set(names[d : 2 * d])
    qnew = product(anew, anew, tnew, tnew, tnew)
    for i in range(d):
        assert anew[names[d + i]] == names[d + p[i]]
        assert qnew[names[d + i]] == names[d + q[i]]


def main():
    check_symbolic()
    rng = Random(22)
    tested = 0
    for d in (1, 3, 6, 12, 24, 51):
        for k in range(4):
            if k == 0 or d % 3:
                p = tuple(rng.sample(range(d), d))
            else:
                labels = rng.sample(range(d), d)
                p = [None] * d
                for a, b, c in zip(labels[::3], labels[1::3], labels[2::3]):
                    p[a], p[b], p[c] = b, c, a
                p = tuple(p)
            if k == 3:
                full = tuple((i + 1) % d for i in range(d))
                q = product(inverse(p), full)
            else:
                q = tuple(rng.sample(range(d), d))
            check_lift(p, q, rng)
            tested += 1
    print(f"Verified five symbolic returns and {tested} permutation lifts.")


if __name__ == "__main__":
    main()
