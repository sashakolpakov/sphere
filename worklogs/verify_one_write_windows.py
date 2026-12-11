"""Read all epoch choices back from the two orders of a delayed coarsening."""

from itertools import product


def window_sizes(widths):
    sizes = [2]
    copies = []
    for width in widths:
        count = 1
        while count * sizes[-1] < width:
            count *= 2
        copies.append(count)
        sizes.append(count * sizes[-1] + 2)
    return sizes, copies


def construct(children, gap):
    m = len(children[0])
    old = tuple(
        x + (len(children) - i - 1) * m
        for i, child in enumerate(children)
        for x in child
    )
    return (*old[:gap], len(old) + 1, len(old) + 2, *old[gap:])


def recover(order, sizes, copies):
    if not copies:
        assert order == (2, 1)
        return ()
    gap = order.index(len(order) - 1)
    assert gap > 0 and order[gap + 1] == len(order)
    old = order[:gap] + order[gap + 2 :]
    m, count = sizes[-2], copies[-1]
    children = tuple(
        tuple(x - (count - i - 1) * m for x in old[i * m : (i + 1) * m])
        for i in range(count)
    )
    return gap, tuple(recover(child, sizes[:-1], copies[:-1]) for child in children)


def check(widths):
    sizes, copies = window_sizes(widths)
    stock = {(2, 1): ()}
    for j, count in enumerate(copies, 1):
        next_stock = {}
        for children in product(stock, repeat=count):
            for gap in range(1, sizes[j] - 1):
                order = construct(children, gap)
                expected = (gap, tuple(stock[child] for child in children))
                assert recover(order, sizes[: j + 1], copies[:j]) == expected
                assert order not in next_stock
                next_stock[order] = expected
        assert len(next_stock) == len(stock) ** count * (sizes[j] - 2)
        stock = next_stock
    return len(stock)


if __name__ == "__main__":
    print(
        f"{sum(check(w) for w in ((2, 5, 7), (5, 6, 7), (2, 3, 11)))} orders recovered"
    )
