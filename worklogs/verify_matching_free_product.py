"""Test the free product by nonabelian hom counts from the original seven-block words."""

from collections import Counter, defaultdict
from itertools import permutations, product

from verify_complementary_matching_forests import number, orbit_labels
from verify_folded_periodic_quotients import native_rank
from verify_open_alternating_face_forests import involutions
from verify_positive_tree_branch_extension import cycles, inverse
from verify_seven_block_lifts import cancel, compose, inv, labelled, mul


def tests(u, j, c, q):
    n = len(j)
    r = number(u, q)
    k = number(u, j)
    if 2 * number(u) + number(q) != n + 2 * r:
        return None
    vertices = orbit_labels(u, q)
    mixed = 0
    forced = []
    choices = []
    for w in cycles(c):
        if min(w) > min(j[i] for i in w):
            continue
        fixed = j[w[0]] in w
        if len(w) % 3 == 0:
            mixed += 1 if fixed else 2
            if not fixed:
                choices.append([(vertices[i], vertices[j[i]]) for i in w[:3]])
        elif not fixed:
            i = w[0]
            forced.append((vertices[i], vertices[j[i]]))
    if k != mixed + 1:
        return None
    assert len(forced) + len(choices) == r - k
    for design in product(*choices):
        tree = vertices.copy()
        for x, y in (*forced, *design):
            a, b = tree[x], tree[y]
            tree = [b if t == a else t for t in tree]
        if len(set(tree)) == k:
            return len(forced), len(choices)
    return None


def labels(j, tree):
    words = [() for _ in j]
    gen = 0
    for i, h in enumerate(j):
        if i < h:
            a, b = tree[i], tree[h]
            if a != b:
                tree = [b if x == a else x for x in tree]
            else:
                gen += 1
                words[i], words[h] = (gen,), (-gen,)
    return gen, (j, words)


def factors(u, j, q):
    n, t = labels(j, orbit_labels(u))
    a = labelled(u)
    b = compose(t, a, t)
    p, words = compose(b, a, inv(b), inv(a))
    assert p == q
    return n, [cancel(sum((words[i] for i in row), ())) for row in cycles(q)]


def original(l, x, k, h):
    n, t = labels(l, [0] * len(l))
    assert compose(labelled(inverse(h)), t)[0] == x
    words = t[1]
    y = mul(inverse(x), h, x, x)
    return n, [
        cancel(
            words[i] + words[x[i]] + words[l[y[i]]] + words[k[y[i]]] + words[l[k[i]]]
        )
        for i in range(len(k))
    ]


s3 = list(permutations(range(3)))
table = [[s3.index(mul(a, b)) for b in s3] for a in s3]
rev = [s3.index(inverse(a)) for a in s3]


def satisfies(rows, assignment):
    lookup = (0,) + assignment + tuple(rev[x] for x in reversed(assignment))
    for row in rows:
        r = 0
        for t in row:
            r = table[r][lookup[t]]
        if r:
            return False
    return True


def hom(n, rows):
    return sum(satisfies(rows, a) for a in product(range(6), repeat=n))


def check(p, h, k, l, x, stats):
    u = mul(p, h, p)
    j = mul(p, inverse(h), l, h, p)
    c = mul(j, p)
    q = mul(c, c, c)
    b = mul(j, u, j)
    assert q == mul(b, u, inverse(b), inverse(u))
    signature = tests(u, j, c, q)
    if signature is None:
        assert native_rank(k, x, l) < len(k)
        stats["infinite rank witness"] += 1
        return
    s, m = signature
    native = hom(*original(l, x, k, h))
    predicted = hom(*factors(u, j, q)) * 3**s
    assert native == predicted
    stats["comparisons"] += 1
    stats["nontrivial hom"] += int(native > 1)
    stats["C3 factor"] += int(s > 0)
    stats["three-neighbour join"] += int(m > 0)


def main():
    stats = Counter()
    for n in range(2, 9):
        k = tuple(range(1, n)) + (0,)
        data = defaultdict(list)
        for v in involutions(n):
            data[number(v)].append(tuple(v))
        for count, stock in data.items():
            for p in stock:
                h = mul(k, p)
                if number(h) + count != n + 1:
                    continue
                for l in stock:
                    x = mul(inverse(h), l)
                    step = mul(x, k, inverse(x))
                    if mul(step, l) == mul(p, step):
                        check(p, h, k, l, x, stats)
    assert stats["comparisons"] + stats["infinite rank witness"] == 1243
    assert stats["three-neighbour join"] and stats["C3 factor"]
    print(dict(stats))


if __name__ == "__main__":
    main()
