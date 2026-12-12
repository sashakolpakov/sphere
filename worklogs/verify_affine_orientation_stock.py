"""Check affine stock averaging against geometric ears and decode numerical parents."""

from itertools import permutations, product
from math import gcd
from random import Random


def fragments(width, ears):
    """One run of ears joins the first ears+1 original pairs on a shore."""
    end = 2 * (ears + 1)
    return [tuple(range(end))] + [(v, v + 1) for v in range(end, width, 2)]


def candidates(bank):
    width = len(bank)
    return {frozenset((a, b)) for a, b in zip(bank[1::2], bank[2::2])
            if (a % 2 and (a + 1) % width == b)
            or (b % 2 and (b + 1) % width == a)}


def good_banks(order, parts):
    ears = {frozenset((a, a + 1)) for a in parts[0][1:-1:2]}
    for signs in product((1, -1), repeat=len(order)):
        bank = tuple(v for i, sign in zip(order, signs) for v in parts[i][::sign])
        if candidates(bank) == ears:
            yield signs, bank


def changed(order, a):
    return tuple((a * x) % len(order) for x in order)


def neighbours(order):
    u = len(order)
    return sum((b - a) % u in (1, u - 1) for a, b in zip(order, order[1:]))


def check_stock(stock, exhaustive_signs):
    u = len(stock[0])
    units = [a for a in range(1, u) if gcd(a, u) == 1]
    totals = {a: sum(neighbours(changed(order, a)) for order in stock) for a in units}
    inverses = sum(gcd(y - x, u) == 1 for order in stock for x, y in zip(order, order[1:]))
    assert sum(totals.values()) == 2 * inverses
    chosen = next(a for a in units if len(units) * totals[a] <= 2 * (u - 1) * len(stock))
    # The proof selects ONE common multiplier, then counts all good signed orders.
    parts = fragments(2 * (u + 1), 1)
    actual = 0
    for order in stock:
        for a in units if exhaustive_signs else (chosen,):
            relabelled = changed(order, a)
            n = sum(1 for _ in good_banks(relabelled, parts))
            assert n >= 1 << (u - neighbours(relabelled))
            if a == chosen:
                actual += n
    count = len(stock)
    assert actual**count >= count**count * (1 << (u * count - totals[chosen]))
    return chosen


def inverse(order):
    result = [None] * len(order)
    for i, x in enumerate(order):
        result[x] = i
    return result


def decode_parent(matching, ears, unit):
    width = len(matching)
    site = range(width)
    backward = inverse(matching)

    def numerical_ears(partners):
        return {frozenset((i, i + 1)) for i in range(1, width - 1, 2)
                if partners[i] ^ 1 == partners[i + 1]}

    observed = (numerical_ears(matching), numerical_ears(backward))
    possibilities = []
    # Choose the numerical image of canonical x_0^0 and walk the alternating cycle.
    for start in site:
        x, y = [], []
        v = start
        for _ in range(width // 2):
            x.extend((v, v ^ 1))
            mate = matching[v ^ 1]
            y.extend((mate, mate ^ 1))
            v = backward[mate ^ 1]
        if len(set(x)) != width or v != start:
            continue
        predicted = tuple({frozenset((bank[2 * i + 1], bank[2 * i + 2]))
                           for i in range(ears)} for bank in (x, y))
        if predicted == observed:
            possibilities.append((inverse(x), inverse(y)))
    assert len(possibilities) == 1

    parts = fragments(width, ears)
    u = len(parts)
    unscale = pow(unit, -1, u)
    starts = {p[0]: (i, 1) for i, p in enumerate(parts)}
    starts.update({p[-1]: (i, -1) for i, p in enumerate(parts)})

    def unpack(bank):
        indices, signs = [], []
        pos = 0
        while pos < width:
            i, sign = starts[bank[pos]]
            path = parts[i][::sign]
            assert tuple(bank[pos:pos + len(path)]) == path
            indices.append(i * unscale % u)
            signs.append(sign)
            pos += len(path)
        return tuple(indices), tuple(signs)

    return tuple(unpack(bank) for bank in possibilities[0])


def check_parents(stock, unit, limit=None):
    u = len(stock[0])
    width = 2 * (u + 1)
    parts = fragments(width, 1)
    signed = []
    for child in stock:
        banks = list(good_banks(changed(child, unit), parts))
        if limit is not None:
            banks = banks[:limit]
        signed.extend((child, signs, bank) for signs, bank in banks)
    seen = set()
    for y, sy, target in signed:
        target_rank = inverse(target)
        for x, sx, source in signed:
            parent = tuple(target_rank[(site - 1) % width] for site in source)
            assert parent not in seen
            seen.add(parent)
            assert decode_parent(parent, 1, unit) == ((x, sx), (y, sy))
    assert len(seen) == len(signed)**2
    return len(seen)


def main():
    if not __debug__:
        raise RuntimeError("Run without -O to enable the checks.")
    small = 0
    for u in (3, 4, 5, 6):
        stock = list(permutations(range(u)))
        check_stock(stock, exhaustive_signs=True)
        small += len(stock)

    rng = Random(1463)
    for u in (8, 9, 10, 12):
        stock = [tuple(rng.sample(range(u), u)) for _ in range(6)]
        check_stock(stock, exhaustive_signs=True)

    four = list(permutations(range(4)))[::4]
    parents = check_parents(four, check_stock(four, True))
    eight = [tuple((i + shift) % 8 for i in range(8)) for shift in (0, 1, 3)]
    unit = check_stock(eight, True)
    assert unit == 3
    sampled = check_parents(eight, unit, limit=4)
    print(f"All affine/sign tests on {small} exhaustive child orders and 24 larger orders passed. "
          f"Decoded {parents} distinct exhaustive-stock parents at width 10 and "
          f"{sampled} at width 18 with common multiplier {unit} modulo 8.")


if __name__ == "__main__":
    main()
