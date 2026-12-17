"""Check the two numerical arc systems on the original private-triple return."""

from math import prod

from verify_private_height_meridian_tracks import check_frontier


def perfect_matchings(indices):
    if not indices:
        yield ()
        return
    first, *others = indices
    for j, second in enumerate(others):
        for rest in perfect_matchings(others[:j] + others[j + 1:]):
            yield ((first, second), *rest)


def check(matching):
    p = 2 * len(matching)
    sigma = list(range(2 * p + 1))
    for i, j in matching:
        sigma[2 * i + 1], sigma[2 * j + 1] = 2 * j + 1, 2 * i + 1
    inverse = [0] * len(sigma)
    for old, new in enumerate(sigma):
        inverse[new] = old

    used = set()
    for i, j in matching:
        band = 2 * i
        word = []
        for _ in range(2):
            word.append((band, 1))
            band = inverse[sigma[band] ^ 1]
            word.append((band, -1))
            band ^= 1
        assert band == 2 * i
        assert word[-1:] + word[:-1] == [
            (2 * i + 1, -1), (2 * i, 1), (2 * j + 1, -1), (2 * j, 1)
        ]
        assert used.isdisjoint(t for t, _ in word)
        used.update(t for t, _ in word)
    assert used == set(range(2 * p))


if __name__ == "__main__":
    check_frontier()
    p = 12
    count = 0
    for matching in perfect_matchings(list(range(p))):
        check(matching)
        count += 1
    assert count == prod(range(1, p, 2)) == 10395
    print(f"Checked the private packet trace and all {count} matchings on {p} pair indices.")
