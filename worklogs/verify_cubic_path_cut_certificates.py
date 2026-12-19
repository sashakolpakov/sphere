"""Check the two cut boundaries and the alternating walks for a cubic."""

from itertools import permutations, product
from random import Random

from verify_paired_path_differences import iv, mul, path
from verify_two_interval_substitutions import parity, rank, station


def apply_binary(rows, vector):
    result = 0
    while vector:
        bit = vector & -vector
        result ^= rows[bit.bit_length() - 1]
        vector ^= bit
    return result


def site_image(sites, permutation):
    return {permutation[i] for i in sites}


def station_boundary(sites):
    return parity(station(i) for i in sites) >> 1


def integrate_z_pairs(boundary, s):
    selected = set()
    inside = 0
    for j in reversed(range(s)):
        inside ^= (boundary >> j) & 1
        if inside:
            selected.update((2 * j, 2 * j + 1))
    assert station_boundary(selected) == boundary
    return selected


def check(y, subsets):
    n = len(y)
    s = n // 2
    x, z = path(s)
    inv_y = iv(y)
    w = mul(y, mul(x, inv_y))
    w2 = mul(y, mul(w, inv_y))
    pairs = [(inv_y[2 * j], inv_y[2 * j + 1]) for j in range(s)]
    offsets = [sorted(map(station, edge)) for edge in pairs]
    rows = [sum(1 << j for j in range(left, right)) for left, right in offsets]
    if all(
        apply_binary(rows, apply_binary(rows, image))
        ^ apply_binary(rows, image)
        ^ image
        == 0
        for image in rows
    ):
        m = mul(inv_y, mul(z, y))
        unseen = set(range(n))
        circuits = []
        while unseen:
            first = min(unseen)
            component = {first}
            todo = [first]
            while todo:
                i = todo.pop()
                for j in (x[i], m[i]):
                    if j not in component:
                        component.add(j)
                        todo.append(j)
            unseen -= component
            if 0 not in component:
                circuits.append(component)
        translated = [site_image(component, y) for component in circuits]
        assert rank(
            [
                parity(
                    j
                    for j, other in enumerate(translated)
                    if len(component & other) % 2
                )
                for component in circuits
            ]
        ) == len(circuits)
    zero_count = 0
    for subset in subsets:
        ends = set()
        intervals = set()
        for j in range(s):
            if (subset >> j) & 1:
                ends.update(pairs[j])
                left, right = offsets[j]
                intervals.symmetric_difference_update(range(2 * left, 2 * right))
        images = [ends]
        for _ in range(3):
            images.append(site_image(images[-1], y))
        powers = [subset]
        for _ in range(3):
            powers.append(apply_binary(rows, powers[-1]))
        for a, b, c in product(range(2), repeat=3):
            corrected = intervals.copy()
            if a:
                corrected ^= images[1]
            if b:
                corrected ^= images[2]
            f = station_boundary(site_image(corrected, inv_y))
            g = station_boundary(images[1]) if c else 0
            selected = integrate_z_pairs(f, s)
            defect = station_boundary(site_image(selected, inv_y)) ^ g
            actual = powers[3] ^ (a * powers[2]) ^ (b * powers[1]) ^ (c * subset)
            assert defect == actual ^ (actual >> 1)
            if defect:
                continue
            zero_count += 1
            for side in [selected, set(range(n)) - selected]:
                transported = site_image(side, y)
                first = corrected ^ transported
                second = transported ^ (images[3] if c else set())
                assert first == site_image(first, w)
                assert second == site_image(second, w2)
                odd = len(side) % 2
                assert (y[0] in first) == (y[y[0]] in second) == bool(odd)
                degrees = [0] * (s + 1)
                for mask, matching in [(first, w), (second, w2)]:
                    for i in mask:
                        if matching[i] != i:
                            degrees[station(i)] ^= 1
                if odd:
                    for i in (y[0], y[y[0]]):
                        degrees[station(i)] ^= 1
                for include, ends_at in zip((1, a, b, c), images):
                    if include:
                        for i in ends_at:
                            degrees[station(i)] ^= 1
                assert not any(degrees)
    return zero_count


def main():
    checked = sum(check(y, range(4)) for y in permutations(range(5)))
    rng = Random(2629)
    for s in (3, 5, 8, 13):
        for _ in range(72):
            y = list(range(2 * s + 1))
            rng.shuffle(y)
            samples = [0, *[1 << j for j in range(s)]]
            samples.extend(rng.randrange(1 << s) for _ in range(16))
            checked += check(tuple(y), samples)
    print(
        f"Verified the cubic identities and both walk parities in {checked} zero-defect sums."
    )


if __name__ == "__main__":
    main()
