"""Check the three-involution and cubic presentations of a marked polygon."""

from random import Random

from verify_perfect_matching_cubic_mother import (
    after,
    compare,
    components,
    nine_blocks,
    positive,
)
from verify_polygon_interval_substitution import inflate, passes
from verify_two_block_cubic_six_words import filled_group


def check(row, expect=None):
    k = len(row)
    assert row[0] == 0
    r = [i ^ 1 for i in range(2 * k)]
    s = [0] * (2 * k)
    a = s.copy()
    for i, j in enumerate(row):
        x = 2 * i
        y = 2 * ((i + 1) % k) + 1
        z = 2 * j + 1
        s[x], s[y] = y, x
        a[x], a[z] = z, x
    original = filled_group(
        {"r": r, "s": s, "a": a}, ("rr", "ss", "aa", "ar", "as", "asr")
    )
    cut = s.copy()
    cut[0], cut[s[0]] = 0, s[0]
    compare(positive(r, cut, a), original)
    e = 2 * k
    u, v, t = r + [e], cut + [0], a + [e]
    v[0] = e
    assert len(components(after(u, v))) == 1
    compare(positive(u, v, t), original)
    compare(nine_blocks(u, v, t), original)
    if expect is not None:
        assert passes(row) == expect
        assert (original.countGenerators() == 0) == expect


if __name__ == "__main__":
    check((0,), True)
    check((0, 4, 3, 1, 2), True)
    check((0, 3, 1, 2), False)
    for child in ((1, 0), (0,), (2, 4, 0, 1, 3)):
        wrapped = inflate((1, 2, 0), (child, (), ()))
        check((0,) + tuple(i + 1 for i in wrapped), True)
    rng = Random(7201)
    for k in range(3, 11):
        check((0,) + tuple(rng.sample(range(1, k), k - 1)))
    print("Checked the opening, the four spare sites and the cubic returns.")
