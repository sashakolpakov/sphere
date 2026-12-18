"""Compare the arithmetic classification with native first-return presentations."""

from math import gcd

from verify_two_block_cubic_six_words import filled_group


def after(*rows):
    p = tuple(range(len(rows[0])))
    for q in reversed(rows):
        p = tuple(q[i] for i in p)
    return p


def cycles(p):
    seen = set()
    count = 0
    for i in range(len(p)):
        if i in seen:
            continue
        count += 1
        while i not in seen:
            seen.add(i)
            i = p[i]
    return count


def involutions(available):
    if not available:
        yield {}
        return
    i, *rest = available
    for output in involutions(rest):
        yield {**output, i: i}
    for p, j in enumerate(rest):
        for output in involutions(rest[:p] + rest[p+1:]):
            yield {**output, i: j, j: i}


def verify(d):
    unit = tuple(range(d))
    clock = tuple((i+1) % d for i in unit)
    half = d if d % 2 else d//2
    expected = set()
    if half % 2:
        for r_type in range(1 if d % 2 else 2):
            if d % 2 == 0 and r_type:
                continue
            for q in unit:
                if (d % 2 == 0 and q % 2) or gcd(q, half) != 1 or gcd(q-1, half) != 1:
                    continue
                expected.add((r_type, tuple((r_type-q-i) % d for i in unit)))
    passed = set()
    for r_type in range(1 if d % 2 else 2):
        r = tuple((r_type-i) % d for i in unit)
        a = after(clock, r)
        for matching in involutions(list(unit)):
            s = tuple(matching[i] for i in unit)
            y = after(a, r, s, r)
            b = after(s, y)
            if after(b, b) != unit or cycles(y) != 1:
                continue
            group = filled_group(
                {"x": clock, "y": y, "z": a},
                ["x", "y", "z", "zX", "zY", "YzXyx"],
            )
            if str(group.abelianisation()) != "0":
                continue
            group.simplify()
            assert group.countGenerators() == 0, (d, r_type, s)
            passed.add((r_type, s))
    assert passed == expected, (d, expected ^ passed)
    return len(passed)


if __name__ == "__main__":
    print("Exact full-clock counts:", [verify(d) for d in range(1, 9)])
