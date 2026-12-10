"""Compare star rail formulas with cycles of the actual middle-disk monodromies."""

from itertools import permutations

from verify_hurwitz_row_routing import inverse, product, row, successor


def reversed_word(word):
    return tuple(-letter for letter in reversed(word))


def multiply_words(*words):
    result = []
    for word in words:
        for letter in word:
            if result and result[-1] == -letter:
                result.pop()
            else:
                result.append(letter)
    return tuple(result)


def check_order(targets):
    n = len(targets)
    q = 2*n + 3
    clock = successor(q)
    prefix = tuple(range(q))
    rails = [[] for _ in range(q)]
    for j, target in enumerate(targets, 1):
        _, second = row(clock, prefix)
        swap = list(range(q))
        site = 2*target + 1
        swap[1], swap[site] = swap[site], swap[1]
        middle = product(swap, second)
        sheet = 1
        while True:
            rails[sheet].append(j)
            sheet = middle[sheet]
            if sheet == 1:
                break
        prefix = product(prefix, swap)

    odd = [tuple(rails[2*k + 1]) for k in range(n + 1)]
    even = [tuple(rails[2*k]) for k in range(n + 1)]
    suffixes = [tuple(i for i, other in enumerate(targets, 1)
                      if i > j and other > target)
                for j, target in enumerate(targets, 1)] + [()]
    assert not rails[-1] and not odd[-1]
    assert even[0] == suffixes[0]

    # Express each rank-basis generator in the chronological disk basis.
    by_rank = {k: multiply_words(reversed_word(odd[k]), odd[k-1])
               for k in range(1, n + 1)}
    rank_suffixes = [tuple(sorted((targets[i-1] for i in suffix), reverse=True))
                     for suffix in suffixes]
    for j, k in enumerate(targets, 1):
        left = tuple(i for i in range(1, j) if targets[i-1] > k)
        right, following = suffixes[j-1:j+1]
        assert odd[k] == left + right
        assert odd[k-1] == left + (j,) + right
        assert even[k] == left + (j,) + following
        assert by_rank[k] == multiply_words(reversed_word(right), (j,), right)

        rank_right, rank_following = rank_suffixes[j-1:j+1]
        assert multiply_words(*(by_rank[r] for r in rank_right)) == right
        difference = multiply_words(reversed_word(rank_right), rank_following)
        assert len(difference) == abs(len(right) - len(following))

    # Check cuff registration from the bottom and top B disk rotations.
    _, bottom = row(clock, tuple(range(q)))
    _, top = row(clock, prefix)
    ranks = [2*k+1 for k in range(n+1)]
    for k, start in enumerate(ranks):
        end = ranks[(k+1) % (n+1)]
        def open_gap(rotation):
            inside = []
            sheet = rotation[start]
            while sheet != end:
                inside.append(sheet)
                sheet = rotation[sheet]
            return inside
        gaps = open_gap(bottom), open_gap(top)
        shift = product(inverse(clock), product(prefix, clock))
        assert gaps[1] == [shift[sheet] for sheet in gaps[0]]
    return prefix


if __name__ == '__main__':
    count = 0
    for n in range(1, 8):
        orders = list(permutations(range(1, n+1)))
        assert len({check_order(order) for order in orders}) == len(orders)
        count += len(orders)
    print(f'Checked middle-disk rails, free words and cuff registration for {count} star orders.')
