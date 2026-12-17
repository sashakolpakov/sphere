"""Read direct window and horizontal rows and optionally simplify the sphere cases."""

from argparse import ArgumentParser
from itertools import permutations
from math import gcd

from verify_sheet_selective_square_root_fillings import cycles


def check(p, k, engine):
    n = len(p)
    u = list(range(n))
    for _ in range(k):
        u = [p[i] for i in u]
    d = u[0]
    if any(j != (i + d) % n for i, j in enumerate(u)):
        return None
    m = gcd(n, d)
    length = n // m
    b = [p[i] % m for i in range(m)]
    black = cycles(b)
    white = cycles([b[(i - 1) % m] for i in range(m)])
    if len(black) + len(white) != m + 1:
        return False
    exceptional = [k // len(c) for c in black if len(c) != k]
    assert all(k % len(c) == 0 for c in black)
    if len(exceptional) > (1 if length > 1 else 2):
        return False
    v = [p[(i - 1) % n] for i in range(n)]
    h = []
    words = []
    z = n + 1
    for start in range(n):
        i = start
        window = []
        for _ in range(k):
            i = p[i]
            window.append(i + 1)
        words.append(window + [-z])
    for cycle in white:
        i = start = cycle[0]
        letters = []
        for block in cycle:
            assert i % m == block
            i = v[i]
            letters.append(i + 1)
        target = start
        drift = 0
        while target != i:
            target = u[target]
            drift += 1
            assert drift < length
        h.append(drift)
        words.append(letters)
    if not exceptional:
        # Leave the last torus open. The native group must be infinite cyclic.
        h.pop()
        words.pop()
    else:
        ordinary = len(black) - len(exceptional)
        exponent = sum(h) - ordinary
        if len(exceptional) == 1:
            a = exceptional[0]
            target = next((w for w in (0, 1) if abs(a * w - 1) == 1
                           and (w - exponent) % length == 0), None)
            condition = length == 1 or (d // m - a) % length == 0 or (
                a == 2 and (d // m + 2) % length == 0
            )
            assert (target is not None) == condition
            if target is None:
                return False
        else:
            if sorted(exceptional) != [2, 3]:
                return False
            target = 1
        h[0] += target - exponent
    for i, count in enumerate(h):
        words[n + i] += ([-z] * count if count > 0 else [z] * -count)
    if engine is not None:
        group = engine.GroupPresentation(n + 1)
        for w in words:
            word = engine.GroupExpression()
            for letter in w:
                word.addTermLast(abs(letter) - 1, 1 if letter > 0 else -1)
            group.addRelation(word)
        group.simplify()
        assert group.countGenerators() == int(not exceptional), (p, k, group.str())
        assert group.countRelations() == 0, (p, k, group.str())
    return True


if __name__ == "__main__":
    parser = ArgumentParser()
    parser.add_argument("--native", action="store_true")
    args = parser.parse_args()
    engine = None
    if args.native:
        from regina import engine
    total = filled = 0
    for n in range(3, 7):
        for p in permutations(range(n)):
            for k in range(1, 9):
                result = check(p, k, engine)
                if result is not None:
                    total += 1
                    filled += result
    print(f"Checked {total} admissible power equations and {filled} constructive cases.")
