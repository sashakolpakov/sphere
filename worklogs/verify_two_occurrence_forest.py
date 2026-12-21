"""Check the forest inverse and free-jump decoder on imprimitive lifts."""

from random import Random

from verify_factor_assignment_block import data, inv, lift2, mul, network, order, rows
from verify_free_port_excursions import (
    circuits,
    excursions,
    noncrossing,
    reduce_circle,
)


def first_returns(ports, link, cross):
    out = {}
    for a in ports:
        b = link[a]
        while b not in ports:
            b = link[cross[b]]
        out[a] = b
    return out


def local_steps(slots, selected):
    return {a: b for p in selected for a, b in [slots[p], slots[p][::-1]]}


def contours(slots, selected, link, known):
    local = local_steps(slots, selected)
    next_link = first_returns(local, link, known)
    unseen = set(local)
    while unseen:
        x = min(unseen)
        row = []
        while x in unseen:
            row.append(x)
            unseen.remove(x)
            unseen.remove(local[x])
            x = next_link[local[x]]
        assert x == row[0]
        yield row


def inverse(slots, poles, z, link, known, partner):
    # The encoder uses partner only to generate the bracket bits.
    output = {}
    for contour in contours(slots, z, link, known):
        positions = {poles[a]: i for i, a in enumerate(contour)}
        bits = [positions[poles[a]] < positions[partner[poles[a]]] for a in contour]
        stack = []
        for a, opening in zip(contour, bits):
            if opening:
                stack.append(poles[a])
            else:
                b = stack.pop()
                output[b] = poles[a]
                output[poles[a]] = b
        assert not stack
    assert output == {p: partner[p] for p in z}


def decode_pivots(slots, poles, fixed, jump, marks):
    answer = {}
    while marks.difference(answer):
        before = len(answer)
        for a in sorted(marks.difference(answer)):
            b = fixed[a]
            while b not in marks:
                c = jump.get(b, answer.get(b))
                if c is None:
                    break
                b = fixed[c]
            else:
                left, right = slots[poles[a]], slots[poles[b]]
                shift = right.index(b) - left.index(a)
                for i, u in enumerate(left):
                    v = right[(i + shift) % len(right)]
                    answer[u], answer[v] = v, u
                break
        assert len(answer) > before
    return answer


def check(h, f, rng):
    s, t = network(h, order(h))
    ps, ell = data(h, tuple(f))
    s, t = lift2(s, t, ps, {t[-1]: inv(ell)})
    k = mul(s, t)
    kt = mul(k, t)
    n = len(k)
    ports = rng.sample(range(2 * n), 2 * n)
    fixed = {}
    mate = {}
    for i in range(n):
        a, b = ports[2 * i : 2 * i + 2]
        fixed[a], fixed[b] = b, a
        c = ports[2 * k[i] + 1]
        mate[a], mate[c] = c, a

    slots = {}
    z = set()
    for m, row in enumerate(rows(t)):
        for sign in range(2):
            p = 2 * m + sign
            lst = [ports[j] for i in row[sign::2] for j in (2 * i, 2 * kt[i] + 1)]
            start = rng.randrange(len(lst))
            slots[p] = lst[start:] + lst[:start]
            if len(row) == 2:
                z.add(p)
    assert len(z) == 4 * len(f)
    poles = {a: p for p, u in slots.items() for a in u}
    assert all(poles[b] == poles[a] ^ 1 for a, b in mate.items())
    active = {a for a, p in poles.items() if p not in z}
    fixed2 = first_returns(active, fixed, local_steps(slots, z))
    m2 = {a: mate[a] for a in active}
    pairs = []
    reduced = []
    for row in circuits(poles, fixed2, m2):
        keep = reduce_circle(row)
        reduced.append([row[i] for i in keep])
        pairs.extend(excursions(row, keep, m2))
    jump = noncrossing(slots, poles, pairs)
    unknown = {p // 2 + 1 for p in slots if p not in z}
    marks = set()
    while unknown:
        for row in reduced:
            pending = [(a, abs(x)) for a, x in row if abs(x) in unknown]
            if len(pending) == 1:
                a, x = pending[0]
                marks.update((a, mate[a]))
                unknown.remove(x)
                break
        else:
            raise AssertionError("No pivot")
    known = decode_pivots(slots, poles, fixed2, jump, marks)
    assert known == m2
    inverse(slots, poles, z, fixed, known, {p: p ^ 1 for p in z})


def tree_check(parents, rng):
    # Random relator orders on a tree, including an empty merged word.
    n = len(parents)
    names = rng.sample(range(2 * n), 2 * n)
    ports = rng.sample(range(4 * n), 4 * n)
    slots = {p: ports[2 * i : 2 * i + 2] for i, p in enumerate(names)}
    poles = {a: p for p, u in slots.items() for a in u}
    partner = {p: names[i ^ 1] for i, p in enumerate(names)}
    circles = [[] for _ in range(n + 1)]
    for i, j in enumerate(parents):
        p, q = names[2 * i : 2 * i + 2]
        circles[j].append((slots[p][0], slots[q][0]))
        circles[i + 1].append((slots[q][1], slots[p][1]))
    link = {}
    for row in circles:
        rng.shuffle(row)
        for i, (a, _) in enumerate(row):
            b = row[i - 1][1]
            link[a], link[b] = b, a
    inverse(slots, poles, set(slots), link, {}, partner)


def main():
    rng = Random(971)
    for n in (1, 2, 17, 80):
        tree_check([0] * n, rng)
        tree_check(list(range(n)), rng)
        tree_check([rng.randrange(i + 1) for i in range(n)], rng)
    for h in (4, 6, 10):
        for d in (h, h + 3):
            for f in (
                [1] * d,
                [i % h + 1 for i in range(d)],
                rng.choices(range(1, h + 1), k=d),
            ):
                check(h, f, rng)
    print("Forest brackets, suppressed rotations and lifted pivot recovery passed")


if __name__ == "__main__":
    main()
