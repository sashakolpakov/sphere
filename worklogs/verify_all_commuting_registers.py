"""Check finite-index transfer in Z * Z^2 including disconnected pairs."""

from random import Random

from verify_commuting_packet_registers import build
from verify_cross_cycle_label_exchanges import smith
from verify_dual_commuting_registers import HORIZONTAL, H, K, R
from verify_five_directed_returns import parts
from verify_individual_cycle_thinning import rotations
from verify_two_block_five_returns import relations
from verify_uniform_eight_cycle import cycles, eliminate, inv, mul, perm, transitive


def invariants(n, rows):
    diag = smith(
        [[row.count(i) - row.count(-i) for i in range(1, n + 1)] for row in rows]
    )
    return n - len(diag), [d for d in diag if d != 1]


def based(moves, words):
    n = len(moves[0])
    rows = relations(moves, words)
    seen = {0}
    queue = [0]
    for i in queue:
        for j, g in enumerate(moves):
            if g[i] not in seen:
                seen.add(g[i])
                queue.append(g[i])
                rows.append([j * n + i + 1])
    assert len(seen) == n
    return rows


def pins(blocks, s):
    parent = {i: j for j, c in enumerate(blocks) for i in c}
    result = []
    for i, j in enumerate(s):
        a, b = parent[i], parent[j]
        if a != b:
            result.append(i)
            parent = {k: a if v == b else v for k, v in parent.items()}
    assert len(result) == len(blocks) - 1
    return result


def register(r, h, s, extra):
    m = len(r)
    reps = {c[0] for c in parts(r)}
    _, _, _, ps = build(r, h, s)
    pin = []
    for c in parts(ps[1]):
        if c[0] in reps:
            assert c == [c[0], c[0] + 4 * m, c[0] + 3 * m, c[0] + 5 * m]
            pin.extend(([c[0] + 5 * m, c[0]], c[1:3]))
        else:
            remove = [j for j in c if j - m in extra]
            pin.extend([j] for j in remove)
            pin.append([j for j in c if j not in remove])
    ps[2] = rotations(pin)
    diff = [mul(inv(a), b) for a, b in zip(ps, ps[1:] + ps[:1])]
    assert sum(6 * m - cycles(g) for g in diff) == 12 * m - 2
    assert transitive(*ps)
    rows = [[j + 1 for j in c] for g in ps for c in parts(g)]
    return diff, rows


def check(r, s, v, solve=False):
    m = len(r)
    assert mul(v, s) == mul(s, v) and transitive(r, s, v)
    h = mul(v, inv(s))
    big = mul(v, r, s)
    bigk = mul(big, r)
    prime = mul(inv(r), inv(v), inv(s))
    bigp = mul(v, prime, s)
    groups = parts(r, big)
    dual = parts(prime, bigp)
    u, w = len(groups), len(dual)
    length = cycles(r) + cycles(big) + cycles(bigk)
    native = based((r, s, v), [(2, 3, -2, -3), HORIZONTAL, R, H, K])
    model = invariants(3 * m, native)
    assert model[0] >= m + u + w - length >= abs(u - w)
    if length != m + u + w:
        assert not solve
        return model, False
    assert u == w
    diff, rows = register(r, h, s, pins(dual, s))
    assert invariants(6 * m, rows) == model
    if not model[0]:
        assert transitive(*diff)
    if solve:
        eliminate(native, 3 * m)
        eliminate(rows, 6 * m)
    return model, u > 1


def double(a, b, h, y, solve=False):
    n = len(a)
    assert mul(h, y) == mul(y, h)
    # Generators a,b,h,y. T=h y. The words are read in traversal order.
    words = [
        (3, 4, -3, -4),
        (1,),
        (2,),
        (3,),
        (2, 4, 3),
        (1, 4, 3),
        (1, 2, 4, 3),
        (2, 4, 1, 3),
    ]
    rows = based((a, b, h, y), words)
    r = tuple(a) + tuple(n + i for i in b)
    s = tuple(range(n, 2 * n)) + tuple(y)
    v = mul(tuple(h) + tuple(n + i for i in h), s)
    model, split = check(r, s, v, solve)
    assert model == invariants(4 * n, rows)
    if solve:
        eliminate(rows, 4 * n)
    return split


def main():
    one = perm(1)
    check(one, one, one)
    assert double(one, one, one, one, solve=True)
    for n in (2, 3, 4):
        full = perm(n, list(range(n)))
        one = perm(n)
        assert double(full, one, one, one, solve=True)
    rng = Random(156)
    failures = passes = 0
    for n in (3, 5, 6):
        for _ in range(10):
            a, b, h = [tuple(rng.sample(range(n), n)) for _ in range(3)]
            y = rng.choice([h, inv(h), perm(n)])
            if transitive(a, b, h):
                if double(a, b, h, y):
                    passes += 1
                else:
                    failures += 1
            if transitive(a, h):
                check(a, h, y)
    assert failures and passes
    print("Two orbit bounds, spanning-tree pins and seven lifted words checked.")


if __name__ == "__main__":
    main()
