"""Round-trip asymmetric switch orders through two queues of cycle splits."""

from collections import deque
from random import Random

from verify_double_coset_paths import clock, cycles, g, jump, mul, orbits, perm


def switched(a, pair):
    return mul(a, perm(len(a), pair))


def bitmaps(start, pairs):
    masks = []
    for a in start:
        sig = [0] * len(a)
        for row in cycles(a):
            ind = {v: i for i, v in enumerate(row)}
            for i, j in pairs:
                if i in ind and j in ind:
                    u, v = sorted((i, j), key=ind.get)
                    sig[u], sig[v] = 1, 2
        masks.append(sig)
    return masks


def recover(start, bits, code, known=None):
    # With a known matching, write split lengths instead of reading them.
    todo = deque()
    side = list(start)
    learned = set()

    def split(r, i, j):
        pair = tuple(sorted((i, j)))
        assert pair not in learned
        learned.add(pair)
        todo.append((1 - r, pair))
        side[r] = switched(side[r], pair)

    for r, a in enumerate(start):
        for row in cycles(a):
            stack = []
            for i in row:
                if bits[r][i] == 1:
                    stack.append(i)
                if bits[r][i] == 2:
                    split(r, i, stack.pop())
            assert not stack

    def process(r, left, right):
        if known is not None:
            hit = next(
                (
                    (i, j)
                    for i, v in enumerate(left)
                    for j, w in enumerate(right)
                    if tuple(sorted((v, w))) in known - learned
                ),
                None,
            )
            if hit is None:
                code.append(None)
                return
            i, j = hit
            x, y = len(left) - 1 - i, j + 1
            p, q = len(right) - 1 - j, i + 1
            msg = (0, x, y) if x + y <= p + q else (1, p, q)
            code.append(msg)
        else:
            msg = next(code)
            if msg is None:
                return
        flip, x, y = msg
        if flip:
            i, j = y - 1, len(right) - 1 - x
        else:
            i, j = len(left) - 1 - x, y - 1
        split(r, left[i], right[j])
        process(r, left[i + 1 :], right[: j + 1])
        process(r, right[j + 1 :], left[: i + 1])

    while todo:
        r, (i, j) = todo.popleft()

        def interval(root, r=r):
            a = side[r]
            row = [a[root]]
            while row[-1] != root:
                row.append(a[row[-1]])
            return row

        left, right = interval(i), interval(j)
        assert set(left).isdisjoint(right)
        side[r] = switched(side[r], (i, j))
        process(r, left, right)
    return learned


def inflate(start, pairs):
    n = len(start[0])
    sizes = [max(1, sum(i in e for e in pairs)) for i in range(n)]
    copies = [list(range(sum(sizes[:i]), sum(sizes[: i + 1]))) for i in range(n)]

    def expanded(a):
        return perm(
            sum(sizes), *[[s for v in row for s in copies[v]] for row in cycles(a)]
        )

    old = list(start)
    first = [x[0] for x in copies]
    expanded_start = tuple(map(expanded, start))
    new = list(expanded_start)
    matching = set()
    for i, j in pairs:
        nxt = tuple(sorted((copies[i].pop(), copies[j].pop())))
        matching.add(nxt)
        for r in (0, 1):
            old[r] = switched(old[r], (i, j))
            new[r] = switched(new[r], nxt)
            for t in range(n):
                s = new[r][first[t]]
                while s not in first:
                    s = new[r][s]
                assert s == first[old[r][t]]
    return expanded_start, matching


def labels(parts):
    return {v: i for i, p in enumerate(parts) for v in p}


def run(n, rng):
    a = tuple(rng.sample(range(n), n))
    start = (a, mul(clock(n), a))
    live = list(start)
    path = []
    while True:
        current = [labels(cycles(p)) for p in live]
        joint = [labels(orbits(p, q)) for p, q in zip(start, live)]
        choices = [
            (i, j)
            for i in range(n)
            for j in range(i)
            if any(
                current[r][i] == current[r][j] and joint[1 - r][i] != joint[1 - r][j]
                for r in (0, 1)
            )
        ]
        if not choices:
            break
        pair = rng.choice(choices)
        path.append(pair)
        live = [switched(p, pair) for p in live]
        assert g(live[0]) == g(a) and jump(a, live[0])[-1] == 0
    bigger, pairs = inflate(start, path)
    masks = bitmaps(bigger, pairs)
    code = []
    assert recover(bigger, masks, code, pairs) == pairs
    assert recover(bigger, masks, iter(code)) == pairs
    price = sum(
        (1 + x).bit_length() + (1 + y).bit_length() for _, x, y in filter(None, code)
    )
    assert price <= 20 * len(masks[0])
    return sum(s is not None for s in code)


if __name__ == "__main__":
    rng = Random(237)
    assert sum(run(n, rng) for n in range(3, 30) for _ in range(8)) > 0
    print(
        "Verified the disjoint copies, split records and decoding without a schedule."
    )
