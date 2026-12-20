"""Direct list calculations for opposite-combs-and-gaps-between-selected-sites.md."""

from itertools import chain
from random import Random


def inv(word):
    return tuple(-a for a in reversed(word))


def product(words):
    a = []
    for i in chain.from_iterable(words):
        if a and a[-1] == -i:
            a.pop()
        else:
            a.append(i)
    return tuple(a)


def check(sizes, rounds):
    letters, names, lengths = [], [], []
    events, prefixes, gaps = [], [], []
    root = (-1, 0)
    sites = [(0, j) for j in range(1, sizes[0] + 2)]
    sites += [(1, j) for j in range(sizes[1] + 1, 0, -1)]
    sentinels = [(i, m + 1) for i, m in enumerate(sizes)]
    open_at = sentinels.copy()
    live = {}
    active = 0
    row_price = 0

    def fresh():
        letters.append(len(letters) + 1)
        return (letters[-1],)

    def region(sites):
        return product(live[p][1] for p in sites if p in live)

    def insert(site, name, label):
        assert site not in live
        prefixes.append(region(sites[: sites.index(site)]))
        names.append(name)
        lengths.append(len(label))
        events.append(len(names))
        live[site] = len(names), label

    def delete(site):
        prefixes.append(region(sites[: sites.index(site)]))
        index, _ = live.pop(site)
        events.append(-index)
        return names[index - 1]

    def gap(left, right):
        a, b = sorted([sites.index(left), sites.index(right)])
        return region(sites[a + 1 : b])

    def move(to, name, label):
        start = open_at[active]
        middle = gap(start, to)
        gaps.append(len(middle))
        insert(start, name, label)
        assert delete(to) == name
        delta = product([inv(prefixes[-2]), prefixes[-1]])
        assert len(delta) <= len(middle) + max(lengths)
        return middle

    def switch(side, q):
        nonlocal active
        if active != side:
            assert move(open_at[side], root, fresh()) == q
            active = side

    def exposed(q):
        boundary = sites.index(sentinels[1])
        x = region(sites[sites.index(open_at[0]) + 1 : boundary])
        y = region(sites[boundary : sites.index(open_at[1])])
        assert product([x, y]) == q
        return x, y

    for site in sites:
        if site == sentinels[0]:
            continue
        if site == sentinels[1]:
            insert(site, root, fresh())
        else:
            label = fresh()
            row_price += 1
            insert(site, site, inv(label) if site[0] else label)
    initial = len(names)

    for forward in rounds:
        history, q = [], ()
        assert exposed(q) == ((), ())
        for site in forward:
            side, j = site
            switch(side, q)
            before = open_at[side]
            assert j < before[1]
            middle = gap(site, before)
            row_price += len(middle)
            new = fresh()
            x, y = exposed(q)
            if side:
                push = product([inv(q), new])
                label = product([push, inv(middle)])
                y = product([y, push])
            else:
                push = product([new, inv(q)])
                label = product([inv(middle), push])
                x = product([push, x])
            assert move(site, site, label) == middle
            open_at[side] = site
            history.append((site, before, q, middle))
            q = new
            assert exposed(q) == (x, y)
        if (
            forward
            and len(forward) % 2 == 0
            and all(u == k % 2 for k, (u, _) in enumerate(forward))
        ):
            assert tuple(map(len, exposed(q))) == (len(forward) - 1, len(forward))
        for site, before, prev, middle in reversed(history):
            side = site[0]
            switch(side, q)
            assert open_at[side] == site
            label = fresh()
            row_price += 1
            assert move(before, site, inv(label) if side else label) == middle
            open_at[side] = before
            q = prev
            exposed(q)
        switch(0, ())
        assert open_at == sentinels

    for site in sites:
        if site in live:
            delete(site)
    assert len(events) == 2 * len(letters) == 2 * len(names)
    steps = len(names) - initial
    known = names[:initial]
    decoded = []
    for j in range(steps):
        add, remove = events[initial + 2 * j : initial + 2 * j + 2]
        assert add == len(known) + 1 and 0 < -remove <= len(known)
        u = known[-remove - 1]
        known.append(u)
        if u != root:
            decoded.append(u)
    assert decoded == [p for block in rounds for p in block + block[::-1]]
    s = sum(map(len, rounds))
    u = steps - 2 * s
    assert 0 <= u <= 2 * s
    assert sum(lengths) <= row_price + 2 * s + u + 1
    assert sum(gaps) <= 2 * row_price + u
    previous = ()
    cost = sum(lengths)
    for p in prefixes:
        cost += len(product([inv(previous), p]))
        previous = p
    assert cost <= 6 * sum(lengths) + sum(gaps)


def main():
    rng = Random(101)
    for n in (1, 2, 5, 12):
        check((n, n), [[(side, j) for j in range(n, 0, -1) for side in (0, 1)]])
    for _ in range(100):
        sizes = [rng.randrange(10) for _ in range(2)]
        rounds = []
        for _ in range(5):
            rows = [
                sorted(rng.sample(range(1, m + 1), rng.randrange(m + 1))) for m in sizes
            ]
            order = [i for i, row in enumerate(rows) for _ in row]
            rng.shuffle(order)
            rounds.append([(i, rows[i].pop()) for i in order])
        check(sizes, rounds)
    print("Checked alternating cancellations and 100 five-round schedules")


if __name__ == "__main__":
    main()
