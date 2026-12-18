"""Check the folded block quotient on the double-star template."""

from itertools import permutations

from verify_two_step_matching_rotation import cycles, inverse, mod_two_rank


def product(left, right):
    return [left[i] for i in right]


def check(registration):
    k = len(registration) - 1
    n = 2 * k + 1
    s, u, c = [list(range(n)) for _ in range(3)]
    whites = [0] + [k + i for i in registration[1:]]
    blacks = list(range(k + 1))
    for table, order in [(s, blacks), (u, whites)]:
        for i, j in zip(order, order[1:] + order[:1]):
            table[i] = j
    for i in range(1, k + 1):
        c[i], c[k + i] = k + i, i
    assert len(cycles(s)) + len(cycles(u)) == n + 1
    assert len(cycles(product(s, inverse(u)))) == 1
    for page in (u, s):
        assert len(cycles(page)) + len(cycles(c)) + len(
            cycles(product(c, inverse(page)))) == n + 2
    ub = inverse(u)
    before_black = product(c, ub)
    b = product(inverse(s), before_black)
    white_labels = {site: i for i, site in enumerate(whites)}
    rows = []
    theta = []
    for start, site in enumerate(whites):
        indices = []
        while not indices or site not in white_labels:
            indices.append(site)
            site = b[site]
        target = white_labels[site]
        theta.append(target)
        jumps = sum(before_black[j] in blacks for j in indices)
        assert jumps == 1
        assert registration[target] == (registration[start - 1] - jumps) % (k + 1)

    def block(x):
        return x if x <= k else x - k

    for orbit in cycles(b):
        row = 0
        for x in orbit:
            for letter in (block(x), block(ub[x])):
                if letter:
                    row ^= 1 << letter
        rows.append(row)
    defect = k - mod_two_rank(rows)
    assert defect == k + 1 - len(cycles(theta))
    assert (defect == 0) == (list(registration) == [0, *range(k, 0, -1)])


if __name__ == '__main__':
    total = 0
    for k in range(1, 8):
        for tail in permutations(range(1, k + 1)):
            check((0, *tail))
            total += 1
    print(f'Checked the folded port quotient for {total} registrations.')
