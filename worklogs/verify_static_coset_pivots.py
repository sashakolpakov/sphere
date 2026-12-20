"""Verify the order-free recovery scan on static interval words."""

from random import Random

from verify_positive_three_letter_return import inv, mul, orbits
from verify_static_coset_intervals import build


def check(k, intervals):
    r, p, idx = build(k, intervals)
    L = mul(r, p, r, inv(p))
    D = mul(r, p)
    m = len(intervals)
    A = {i: ("A", j) for j, c in enumerate(orbits(r)) for i in c}
    B = {i: ("B", j) for j, c in enumerate(orbits(r)) for i in c}
    F = {i: ("F", j) for j, c in enumerate(orbits(L)) for i in c}
    assert all(F[j] == F[0] == F[r[j]] and r[j] != j for j in range(k))
    keep = {i for i in range(len(r)) if L[i] != i}
    assert set(range(k + m)) <= keep
    known = {F[0]}
    walks = {}
    for i in keep:
        j = D[i]
        row = [F[i], A[i], B[i]]
        while j not in keep:
            row.extend([A[j], B[j]])
            j = D[j]
        row.append(F[j])
        walks[i] = row

    def determine(row):
        pending = [a for a in row if a not in known]
        assert len(pending) == 1
        known.add(pending[0])

    for i in range(k):
        determine([F[i], A[i]])
        determine(walks.pop(i))
    private = [walks.pop(i) for i in range(k, k + m)]
    graph = {}
    for row in walks.values():
        assert all(x in known for x in row[1:-1])
        for i in [0, -1]:
            graph.setdefault(row[i], []).append(row[-1 - i])
    queue = [F[0]]
    for u in queue:
        for v in graph.get(u, []):
            if v not in known:
                determine([u, v])
                queue.append(v)
    assert all(F[j] in known for j in keep)
    for h, (a, b) in enumerate(intervals):
        sites = [k + h] + [idx[j, h] for j in range(a, b + 1)]
        row = [(A if (j + len(sites)) % 2 else B)[i] for j, i in enumerate(sites)]
        if len(sites) % 2:
            row.insert(0, F[k + h])
        determine(row)
        determine(private[h])
    assert set(A.values()) | set(B.values()) | {F[i] for i in keep} == known


def main():
    rng = Random(315)
    for k in range(1, 20):
        check(k, [(1, k)])
        if k > 1:
            check(k, [(i, i + 1) for i in range(1, k)])
        for _ in range(4):
            queries = [
                tuple(sorted(rng.choices(range(1, k + 1), k=2))) for _ in range(70)
            ]
            queries.insert(rng.randrange(70), (1, k))
            check(k, queries)
    print(
        "One fixed bridge determines the path letters, all face letters, and both private lists."
    )


if __name__ == "__main__":
    main()
