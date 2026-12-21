"""Check cycle orders, angle closure and the equations on class differences."""

from collections import Counter
from itertools import combinations
from random import Random

from verify_residue_complements import cycles, mul
from verify_split_vertex_angles import components, count, flag_matchings, rank, regina


def state(p0, p1, p2, sigma, B, known):
    arcs = [(i, p0[i]) for i in known]
    links = [(i, B[i]) for i in known]
    sites = range(len(B))
    a = components(sites, list(enumerate(sigma)) + links)
    d = components(sites, list(enumerate(p1)) + list(enumerate(p2)) + links)
    t = components(sites, list(enumerate(p1)) + arcs)
    return a, d, t


def differences(p0, p1, p2, t, known, stats):
    def pair(i, j):
        return tuple(sorted((i, j)))

    packets = components(range(len(p0)), list(enumerate(p0)) + list(enumerate(p1)))
    classes = {v: set() for v in packets.values()}
    for i, x in packets.items():
        classes[x].add(t[i])
    pairs = {
        pair(i, j) for block in classes.values() for i, j in combinations(block, 2)
    }
    same = []
    for i, j in enumerate(p0):
        k, l = p2[i], p2[j]
        assert (i in known) == (t[i] == t[j]) == (t[k] == t[l])
        if i not in known:
            same.append((pair(t[i], t[j]), pair(t[k], t[l])))
    parts = components(pairs, same)
    indices = {a: i for i, a in enumerate(set(parts.values()))}
    rels = []
    for block in classes.values():
        first, *rest = sorted(block)
        for j, k in combinations(rest, 2):
            row = 0
            for x, y in combinations((first, j, k), 2):
                row ^= 1 << indices[parts[x, y]]
            rels.append(row)
    assert rank(rels) == len(indices)
    if max(map(len, classes.values())) <= 2:
        assert len(known) == len(p0)
    stats["nonempty difference systems"] += int(bool(indices))


def check(tri, rng, stats):
    p0, p1, p2 = flag_matchings(tri)
    B = mul(p2, p0)
    sigma = mul(p1, p2)
    sites = range(len(B))
    assert all(B[B[i]] == i != B[i] for i in sites)
    assert (
        sum(len(cycles(x)) for x in (sigma, B, mul(sigma, B)))
        == len(B) + 2 * tri.countVertices()
    )
    for extra in (0,) if tri.size() > 10 else (0, 1, 2, 4, 6, 10):
        for _ in range(8):
            order = list(cycles(B))
            rng.shuffle(order)
            links = list(enumerate(p1)) + list(enumerate(p2))
            e = count(components(sites, links))
            start = set()
            for i, j in order:
                parts = components(sites, links)
                if parts[i] != parts[j] or rng.randrange(12) < extra:
                    start.update([i, j])
                    links.append((i, j))
            a, d, _ = state(p0, p1, p2, sigma, B, start)
            assert count(d) == 1
            charge = e + 1 - count(a)
            assert 0 <= charge <= len(start) // 2 - e + 1
            if extra == 0:
                assert charge == 0
            answers = []
            for direction in (order, order[::-1]):
                known = start.copy()
                while True:
                    a, d, t = state(p0, p1, p2, sigma, B, known)
                    assert count(d) == 1
                    for i, j in direction:
                        if i in known:
                            continue
                        inside = t[i] == t[p2[j]] or t[j] == t[p2[i]]
                        if a[i] == a[j] or inside:
                            stats["only via rotation"] += int(not inside)
                            known.update((i, j))
                            break
                    else:
                        break
                answers.append(known)
            assert answers[0] == answers[1]
            differences(p0, p1, p2, t, known, stats)
            stats["completed"] += int(len(known) == len(B))
            stats["runs"] += 1


def main():
    rng = Random(72078)
    stats = Counter()
    for tri in (
        regina.Example3.threeSphere(),
        regina.Example3.sphere(),
        regina.Example3.simplicialSphere(),
        regina.Triangulation3.fromIsoSig(
            "sLLLvMQzLPzQQbddighjhlolpoqrqqprabfaofabshfdciiiigc"
        ),
    ):
        check(tri, rng, stats)
    print(stats)
    assert all(stats.values())


if __name__ == "__main__":
    main()
