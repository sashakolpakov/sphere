"""Trace the literal three-bank returns with common transpositions at arbitrary times."""

from verify_shortened_schreier_cycles import make_table, return_dimension


def check(n, left, right):
    pi = list(range(n))
    sigma = list(range(n))
    rows = []
    neighbours = [set() for _ in range(n)]
    for first, second in zip(left, right, strict=True):
        row = list(range(3*n))
        for i in range(n):
            m = n + pi[i]
            r = 2*n + sigma[i]
            row[i], row[m], row[r] = m, r, i
        rows.append(row)
        if first is not None:
            a, b = first
            pi[a], pi[b] = pi[b], pi[a]
        if second is not None:
            a, b = second
            sigma[a], sigma[b] = sigma[b], sigma[a]
        if first is not None and first == second:
            a, b = first
            neighbours[a].add(b)
            neighbours[b].add(a)
    assert pi == sigma == list(range(n))
    unseen = set(range(n))
    components = 0
    while unseen:
        components += 1
        todo = [unseen.pop()]
        while todo:
            for v in neighbours[todo.pop()] & unseen:
                unseen.remove(v)
                todo.append(v)
    for compressed in (False, True):
        p, q = make_table(rows, compressed)
        assert return_dimension(p, q) == components - 1
        assert not compressed or len(p) <= 3*n + 24*(n-1)
    return components - 1


if __name__ == "__main__":
    for n in (4, 7, 10):
        evens = [(i, i+1) for i in range(0, n-1, 2)]
        odds = [(i, i+1) for i in range(1, n-1, 2)]
        forward = evens + odds
        reverse = list(reversed(forward))
        assert check(n, forward + reverse, forward + odds + evens) == 0
        assert check(n, forward + reverse, list(reversed(forward)) + forward) > 0
        assert check(n, forward + reverse + [None], [None] + forward + reverse) > 0
    print("Dense and shortened native ranks agree with the common-transposition graph.")
