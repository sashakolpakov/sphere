"""Check the prime padding and compute orders of the doubled groups with GAP."""

from math import factorial
from random import Random
import subprocess

from verify_prime_symmetric_path_padding import least_prime_above, pad, remove
from verify_two_rail_involution_path import after, cycles, inverse
from verify_universal_involutive_comparison import first_betti_mod_two


def sign(row):
    return (-1) ** (len(row) - len(cycles(row)))


def block_pair(upper, lower):
    return tuple(upper) + tuple(len(upper) + i for i in lower)


def gap_permutation(row):
    return "PermList([" + ",".join(str(i + 1) for i in row) + "])"


def check(original, rng):
    size = len(original[0])
    p = max(7, least_prime_above(2 * (size + 1)))
    table = original
    b_marked = sign(table[2]) == 1
    if b_marked:
        table = pad(table, 2, rng.randrange(size), 1)
    old_size = len(table[0])
    tail = rng.randrange(old_size)
    table = pad(table, 3, tail, p - old_size)
    ident, a, b, c = table
    w = after(inverse(c), inverse(a), b, a)
    assert len(cycles(w)) == 1 and sign(b) == sign(c) == -1
    assert after(a, c, w, inverse(a)) == b

    x = tail
    string = set()
    for _ in range(p - old_size):
        x = c[x]
        string.add(x)
    restored = remove(table, 3, string)
    if b_marked:
        restored = remove(restored, 2, {size})
    assert restored == original

    flip = tuple(range(p, 2 * p)) + ident
    u = block_pair(a, inverse(a))
    v = block_pair(b, inverse(c))
    clock = after(flip, v, u)
    assert len(cycles(clock)) == 1 and after(clock, clock)[:p] == w
    doubled = (tuple(range(2 * p)), flip, u, v)
    assert first_betti_mod_two(doubled) == first_betti_mod_two(original)
    gens = ",".join(gap_permutation(row) for row in (flip, u, v))
    return f'Print(Size(Group([{gens}])),"\\n");', factorial(p)**2


def main():
    rng = Random(31173)
    commands, expected = [], []
    for size in (1, 2, 3, 5, 8, 10):
        ident = tuple(range(size))
        clock = ident[1:] + ident[:1]
        for iteration in range(3):
            a, c = (tuple(rng.sample(ident, size)) for _ in range(2))
            if iteration == 0:
                a, c = ident, inverse(clock)
            b = after(a, c, clock, inverse(a))
            command, order = check((ident, a, b, c), rng)
            commands.append(command)
            expected.append(order)
    result = subprocess.run(
        ["gap", "-q", "-b"], input="\n".join(commands + ["QUIT;"]),
        text=True, capture_output=True, check=True,
    )
    assert not result.stderr, result.stderr
    assert [int(line) for line in result.stdout.split()] == expected
    print(f"Verified native returns, padding inverse, doubled clock and exact GAP orders on {len(commands)} inputs.")


if __name__ == "__main__":
    main()
