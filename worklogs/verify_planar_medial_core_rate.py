"""Add rooted nonseparable bi-Eulerian medial cores to the native sphere operator."""

from math import comb

from verify_reusable_lune_channels import certify, library


def nonseparable_counts(half_cutoff):
    """Extract the blocks in b(t) = 1 + sum c_j (t b(t)^4)^j."""
    maps = [1]
    for h in range(1, half_cutoff + 1):
        count, remainder = divmod(3**(h - 1) * comb(3 * h, h + 1), h * (2 * h + 1))
        if remainder:
            raise ArithmeticError("nonintegral map coefficient")
        maps.append(count)

    def multiply(left, right):
        return [sum(left[j] * right[i - j] for j in range(i + 1))
                for i in range(half_cutoff + 1)]

    one = [1] + [0] * half_cutoff
    square = multiply(maps, maps)
    fourth = multiply(square, square)
    powers = [one]
    blocks = [0]
    for h in range(1, half_cutoff + 1):
        count = maps[h] - sum(blocks[j] * powers[j][h - j] for j in range(1, h))
        if count <= 0:
            raise ArithmeticError("nonpositive block coefficient")
        blocks.append(count)
        powers.append(multiply(powers[-1], fourth))
    return {2 * h: blocks[h] for h in range(2, half_cutoff + 1) if h != 3}


def medial_library():
    stock, profiles, coarse = library()
    blocks = nonseparable_counts(40)
    if [blocks[n] for n in (4, 8, 10, 12, 14, 16)] != [2, 54, 442, 4032, 39706, 413358]:
        raise ArithmeticError("unexpected first block coefficients")
    for n, flags in blocks.items():
        profile = (n, 0, 0, 2 * n, 0, 0, 0, 0, n)
        if profile in profiles:
            raise ValueError("overlap with previous census profile")
        profiles[profile] = flags
    return stock, profiles, coarse


if __name__ == "__main__":
    certify("9.40949348", "0.45904459", "0.0000015", medial_library())
