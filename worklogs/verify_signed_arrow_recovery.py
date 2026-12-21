"""Recover signed cycle arrows from the two mixed words, with no orbit list."""

from itertools import product
from random import Random

from verify_cubic_repair_budget import parts
from verify_mixed_return_pairing import at, bank, basis, mixed, returns
from verify_ternary_cubic import inv


def decode(f, h, types, hard, tree, extra):
    out = dict(extra)
    back = {(k, j): i for (k, i), j in out.items()}
    inverse = {(k, j): i for (k, i), j in hard.items()}

    def learn(k, i, j):
        sign = types[k, i]
        if sign is None:
            assert hard[k, i] == j
            return
        if not sign:
            assert i == j
            return
        if sign < 0:
            i, j = j, i
        assert out.setdefault((k // 2, i), j) == j
        assert back.setdefault((k // 2, j), i) == i

    def follow(k, i, direction):
        sign = types[k, i]
        if sign is None:
            return (hard if direction > 0 else inverse)[k, i]
        if not sign:
            return i
        return (out if direction * sign > 0 else back).get((k // 2, i))

    for pin in tree:
        learn(*pin)
    while True:
        before = len(out)
        for left, right, row in ((0, 3, f), (2, 1, h)):
            for i, j in enumerate(row):
                u = follow(left, i, 1)
                v = follow(right, j, -1)
                if u is not None:
                    learn(right, u, j)
                elif v is not None:
                    learn(left, i, v)
        if len(out) == before:
            break
    return tuple(tuple(follow(k, i, 1) for i in range(len(f))) for k in range(4))


def describe(pair):
    p, q, words = pair
    comp = parts(p, q)
    for start, u, v in words:
        sites = [i for i, c in enumerate(comp) if c == comp[start]]
        m = len(sites)
        choices = []
        for x in (p, q, inv(p), inv(q)):
            for s, t in product((-1, 0, 1), repeat=2):
                if not (s or t):
                    continue
                runs = {0: tuple(range(len(p))), 1: x, -1: inv(x)}
                if all((p[i], q[i]) == (runs[s][i], runs[t][i]) for i in sites):
                    assert (u * s + v * t) % m == 0
                    choices.append((((u * s + v * t) // m) % 2, (s, t), x))
        yield sites, min(choices, default=(0, (None, None), None))


def check(x, y):
    f, h, rels, mix = mixed(x, y)
    n = len(f)
    if len(basis(rels + [at(mix, r) for r in returns(f, h)])) != 3 * n + 1:
        return None
    perms = (*x[:2], *y[:2])
    comp = parts(f, h)
    tree = []
    for k, p in enumerate(perms):
        for i, j in enumerate(p):
            if comp[i] != comp[j]:
                tree.append((k, i, j))
                comp = [comp[i] if c == comp[j] else c for c in comp]
    assert len(set(comp)) == 1
    types, hard, cycles = {}, {}, {}
    e = 0
    for side, pair in enumerate((x, y)):
        for sites, (bad, signs, cycle) in describe(pair):
            e += bad
            for i in sites:
                if cycle:
                    cycles[side, i] = cycle[i]
                for r, sign in enumerate(signs):
                    k = 2 * side + r
                    types[k, i] = sign
                    if sign is None:
                        hard[k, i] = perms[k][i]

    # Choose coordinate pins before hiding the original arrows.
    variables = list(cycles)
    substitution = []
    for k, p in enumerate(perms):
        for i in range(n):
            sign = types[k, i]
            substitution.append(
                0
                if not sign
                else 1 << variables.index((k // 2, i if sign > 0 else p[i]))
            )
    rows = basis(
        [at(substitution, w) for w in mix]
        + [substitution[k * n + i] for k, i, _ in tree]
    )
    assert len(variables) - len(rows) <= e
    extra = {}
    for t, key in enumerate(variables):
        updated = basis(rows + [1 << t])
        if len(updated) > len(rows):
            extra[key] = cycles[key]
            rows = updated
    assert len(rows) == len(variables)
    assert decode(f, h, types, hard, tree, extra) == perms
    return len(tree), len(hard), len(extra)


def main():
    rng = Random(3151)
    for n in (3, 10, 31, 64):
        p = tuple(range(1, n)) + (0,)
        assert check((p, inv(p), [(0, 1, 1)]), (p, inv(p), [(0, n, 0)])) == (
            n - 1,
            0,
            1,
        )
    seen = set()
    for n in range(2, 10):
        for _ in range(700):
            x, y = bank(n, rng), bank(n, rng)
            if len(set(parts(*x[:2], *y[:2]))) == 1:
                z = check(x, y)
                if z:
                    seen.update(i for i, v in enumerate(z) if v > 0)
    assert seen == {0, 1, 2}, seen
    print("Signed arrow recovery checked with tree, nonsigned and exception data.")


if __name__ == "__main__":
    main()
