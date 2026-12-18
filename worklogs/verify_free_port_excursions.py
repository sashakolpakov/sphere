"""Check free Cayley returns and the order-free code on plane rotations."""

from random import Random


def example(rng, degrees):
    # Contract consecutive parts of a circle bearing a noncrossing pairing.
    # The order within each part is its pole rotation.
    order = list(range(2 * len(degrees)))
    rng.shuffle(order)
    slots, poles, circle = {}, {}, []
    for p in order:
        slots[p] = list(range(len(circle), len(circle) + degrees[p // 2]))
        circle.extend(slots[p])
        for a in slots[p]:
            poles[a] = p
    mate, fixed = {}, {}
    for p in range(0, len(order), 2):
        shift = rng.randrange(len(slots[p]))
        for i, a in enumerate(slots[p]):
            b = slots[p + 1][shift - i]
            mate[a], mate[b] = b, a
    while circle:
        i = rng.randrange(len(circle))
        a, b = circle[i], circle[i - 1]
        fixed[a], fixed[b] = b, a
        circle = [v for v in circle if v not in (a, b)]
    return slots, poles, fixed, mate


def circuits(poles, fixed, mate):
    todo = set(mate)
    while todo:
        a = min(todo)
        row = []
        while a in todo:
            p = poles[a]
            row.append((a, (p // 2 + 1) * (-1) ** (p % 2)))
            todo.remove(a)
            todo.remove(mate[a])
            a = fixed[mate[a]]
        assert a == row[0][0]
        yield row


def reduce_circle(row):
    alive = list(range(len(row)))
    while alive:
        for j, i in enumerate(alive):
            if row[i][1] + row[alive[j - 1]][1] == 0:
                alive = [v for v in alive if v not in (i, alive[j - 1])]
                break
        else:
            break
    return alive


def excursions(row, alive, mate):
    if not alive:
        alive = [-1]  # also check a fully deleted row
    for j, i in enumerate(alive):
        lo = alive[j - 1] + 1
        hi = i if j else i + len(row)
        if i == -1:
            hi = len(row)
        stack = []
        for k in range(lo, hi):
            a, x = row[k % len(row)]
            if not stack:
                start = a
            if stack and x == -stack[-1]:
                stack.pop()
            else:
                stack.append(x)
            if not stack:
                yield start, mate[a]
        assert not stack


def noncrossing(slots, poles, pairs):
    jump = {}
    for a, b in pairs:
        assert a != b and poles[a] == poles[b] and a not in jump and b not in jump
        jump[a], jump[b] = b, a
    recovered = {}
    for ports in slots.values():
        stack = []
        for a in ports:
            if a not in jump:
                continue
            if ports.index(jump[a]) > ports.index(a):
                stack.append(a)
            else:
                b = stack.pop()
                recovered[a], recovered[b] = b, a
        assert not stack
    assert recovered == jump
    return recovered


def decode(slots, poles, fixed, jump, pivots, seeds):
    answer = {}

    def install(a, b):
        left = slots[poles[a]]
        right = slots[poles[b]]
        assert len(left) == len(right)
        shift = left.index(a) + right.index(b)
        for j, u in enumerate(left):
            v = right[(shift - j) % len(right)]
            assert u not in answer and v not in answer
            answer[u], answer[v] = v, u

    for a, b in seeds:
        install(a, b)
    while pivots.difference(answer):
        before = len(answer)
        for a in sorted(pivots.difference(answer)):
            b = fixed[a]
            while b not in pivots:
                c = jump.get(b, answer.get(b))
                if c is None:
                    break
                b = fixed[c]
            else:
                install(a, b)
                break
        assert len(answer) > before
    return answer


def verify(slots, poles, fixed, mate):
    rows = []
    pairs = []
    for row in circuits(poles, fixed, mate):
        alive = reduce_circle(row)
        rows.append([row[j] for j in alive])
        pairs.extend(excursions(row, alive, mate))
    jump = noncrossing(slots, poles, pairs)
    for row in rows:
        for j, (a, _) in enumerate(row):
            nxt = fixed[mate[a]]
            while nxt in jump:
                nxt = fixed[jump[nxt]]
            assert nxt == row[(j + 1) % len(row)][0]

    unknown = set(range(1, len(slots) // 2 + 1))
    seeds, marks = [], set()
    while unknown:
        for row in rows:
            active = [(a, abs(x)) for a, x in row if abs(x) in unknown]
            if len(active) == 1:
                a, x = active[0]
                marks.update((a, mate[a]))
                unknown.remove(x)
                break
        else:
            a = slots[2 * (unknown.pop() - 1)][0]
            seeds.append((a, mate[a]))
    assert decode(slots, poles, fixed, jump, marks, seeds) == mate
    return len(pairs), len(marks) // 2


def staged():
    from verify_relative_matching_cuts import stats

    def match(pairs):
        return {u: v for a, b in pairs for u, v in ((a, b), (b, a))}

    slots = {
        0: list(range(7)),
        1: list(range(13, 6, -1)),
        2: [14],
        3: [15],
        4: [16, 17],
        5: [18, 19],
        6: [20],
        7: [21],
    }
    edges = [
        (0, 14),
        (3, 15),
        (1, 5),
        (2, 20),
        (4, 21),
        (6, 13),
        (7, 10),
        (8, 16),
        (9, 17),
        (11, 19),
        (12, 18),
    ]
    regs = [(i, i + 7) for i in range(7)] + [(14, 15), (16, 18), (17, 19), (20, 21)]
    poles = {v: p for p, ls in slots.items() for v in ls}
    fixed, mate = match(edges), match(regs)
    assert stats(list(slots.values()), list(map(fixed.get, range(len(fixed))))) == (
        1,
        5,
        0,
    )
    rows = list(circuits(poles, fixed, mate))
    assert [[x for a, x in row] for row in rows] == [
        [1, -1, -2],
        [1, 3, -1],
        [1, 3, -1, -4],
        [1],
    ]
    pairs = []
    for j in (0, 2):
        row = [(a, x) for a, x in rows[j] if abs(x) != 3]
        pairs.extend(excursions(row, reduce_circle(row), mate))
    assert pairs == [(0, 3), (2, 4)]
    verify(slots, poles, fixed, mate)


if __name__ == "__main__":
    staged()
    rng = Random(35912)
    tests = 1000
    output = []
    for _ in range(tests):
        ds = [rng.randint(1, 12) for _ in range(rng.randint(1, 12))]
        output.append(verify(*example(rng, ds)))
    print(
        tests,
        "records,",
        sum(a for a, b in output),
        "returns,",
        sum(b for a, b in output),
        "pivots",
    )
