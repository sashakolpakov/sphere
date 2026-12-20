"""Check imprimitive actions and finite label groups using GAP."""

from subprocess import run

from verify_klein_central_circuits import compare, relations
from verify_two_square_powers import power
from verify_uniform_eight_cycle import cycles, inv, mul, perm

Q60 = (
    28,
    11,
    18,
    55,
    50,
    9,
    22,
    53,
    36,
    49,
    32,
    27,
    16,
    59,
    30,
    43,
    26,
    33,
    10,
    5,
    24,
    37,
    8,
    51,
    4,
    47,
    42,
    31,
    14,
    45,
)
F60 = [
    (0, 14),
    (1, 13),
    (2, 3),
    (4, 5, 6),
    (7, 9),
    (11, 12),
    (15, 16, 17, 18, 56, 57, 59),
    (19, 22, 23, 51, 52, 53, 55),
    (24, 50),
    (26, 27, 47, 48),
    (32, 33, 41, 42),
    (35, 36),
    (37, 39, 40),
    (43, 45),
]
Q84 = (
    40,
    56,
    27,
    79,
    71,
    54,
    76,
    23,
    18,
    31,
    77,
    6,
    28,
    2,
    81,
    67,
    74,
    51,
    22,
    83,
    42,
    61,
    50,
    75,
    16,
    38,
    45,
    55,
    5,
    36,
    52,
    17,
    24,
    7,
    11,
    72,
    4,
    68,
    15,
    43,
    20,
    63,
)
F84 = [
    (0, 83),
    (2, 3, 4, 5),
    (6, 14),
    (7, 9),
    (10, 11),
    (12, 13),
    (15, 17),
    (18, 19),
    (20, 21, 22),
    (23, 81),
    (24, 25, 27),
    (28, 31, 32, 72, 75, 76),
    (29, 30),
    (33, 71),
    (34, 36, 37, 38, 66, 67, 69, 70),
    (39, 65),
    (40, 41, 42, 62, 63, 64),
    (43, 44, 45, 46),
    (47, 48),
    (49, 52, 55),
    (53, 54),
    (56, 57, 59),
    (60, 61),
    (73, 74),
    (78, 79, 80),
]


def check(images, rows, order):
    b = len(images)
    n = 2 * b
    q = images + tuple((i + b) % n for i in images)
    f = perm(n, *rows)
    s = perm(n, list(range(n)))
    l = mul(s, inv(q))
    t = mul(s, inv(f))
    m = mul(q, inv(f))
    assert power(l, 2) == power(q, 3) == power(s, b)
    assert cycles(f) + cycles(t) == n + 1
    assert mul(l, m) == t and mul(m, f) == q and power(m, 4) == perm(n)
    assert compare(l, q, m, 4) == (1 + b // 6, 1)
    words = [
        "*".join(f"x[{abs(i)}]" + ("^-1" if i < 0 else "") for i in w)
        for w in relations(l, q, m, 4)
    ]
    cmd = f"""
 Free:=FreeGroup({n});;x:=GeneratorsOfGroup(Free);;
 G:=Free/[{",".join(words)}];;
 H:=Image(IsomorphismSimplifiedFpGroup(G));;
 Print(Size(H)," ",IsPerfectGroup(H),"\\n");
 quit;
 """
    result = run(
        ["gap", "-q", "-b"],
        input=cmd,
        text=True,
        capture_output=True,
        timeout=50,
        check=True,
    )
    assert result.stdout.strip() == f"{order} true", result
    print(n, "names, circuit rank", 1 + b // 6, "perfect label group of order", order)


if __name__ == "__main__":
    check(Q60, F60, 1)
    check(Q84, F84, 120)
    other = [row for row in F84 if row[0] not in (20, 40)]
    check(Q84, [*other, (20, 22), (40, 41, 42, 62, 64)], 120)
    check(Q84, [*other[1:], (0, 20, 21, 22, 82, 83), (41, 42), (62, 63, 64)], 120)
