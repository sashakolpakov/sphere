"""Check each certified subset of chords on small clocks, including fixed sites."""

from itertools import combinations

from verify_complementary_matching_forests import number
from verify_cyclic_involution_word import circuit_words, independent
from verify_open_alternating_face_forests import involutions
from verify_seven_block_lifts import cycles, inverse, mul


def first_return(perm, sites):
    result = {}
    for i in sites:
        j = perm[i]
        while j not in sites:
            j = perm[j]
        result[i] = j
    return result


def cyclic_successors(sequence):
    return dict(zip(sequence, sequence[1:] + sequence[:1]))


def verify(d, j, edges, chosen, circuits):
    n = len(d)
    r = len(chosen)
    f = list(range(n))
    for i in chosen:
        u, v = edges[i]
        f[u], f[v] = v, u
    temporary = mul(d, f)
    if len(cycles(temporary)) != 1:
        return False
    mask = sum(1 << i for i in chosen)
    if len(independent([row & mask for _, row in circuits])) != r:
        return False
    sites = {i for i in range(n) if i != f[i]}
    d_squared = mul(d, d)
    b = first_return(d_squared, sites)
    d_active = first_return(d, sites)
    e_active = first_return(temporary, sites)
    assert all(d_active[i] == e_active[f[i]] for i in sites)
    exits = {i for i in sites if d_squared[i] not in sites}
    exceptions = {k for k in chosen if exits.intersection(edges[k])}
    rank = {x: i for i, x in enumerate(sorted(sites))}
    bs = tuple(rank[b[x]] for x in sorted(sites))
    fs = tuple(rank[f[x]] for x in sorted(sites))
    ideal = number(fs, mul(bs, fs, inverse(bs)))
    assert ideal >= r - len(exits)
    assert len(exceptions) <= len(exits)
    cuts = {i for i in sites if f[b[i]] != b[f[i]]}
    assert len(cuts) <= 4 * len(exits) and bool(exits)
    assert {f[i] for i in cuts} == cuts
    prev = {b[i]: i for i in sites}
    decoded = {i: f[i] for i in cuts}
    for circuit in cycles(bs):
        actual = [sorted(sites)[i] for i in circuit]
        starts = set(actual) & cuts
        if not starts:
            starts = {actual[0]}
            decoded[actual[0]] = f[actual[0]]
        for i in starts:
            while prev[i] not in decoded:
                j = prev[i]
                decoded[j] = prev[decoded[i]]
                i = j
    assert decoded == {i: f[i] for i in sites}
    # The even and odd subsequences of the active order recover the B clocks.
    even = sorted(i for i in sites if i % 2 == 0)
    odd = sorted(i for i in sites if i % 2 == 1)
    traversed = (
        cyclic_successors(even + odd)
        if n % 2
        else cyclic_successors(even) | cyclic_successors(odd)
    )
    assert traversed == b
    widths = []
    for i in sites:
        pos = temporary[i]
        width = 1
        while pos not in sites:
            pos = temporary[pos]
            width += 1
        widths.append(width)
    assert len(exits) <= min(
        sum(v != 2 for v in widths), 2 * sum(v != 1 for v in widths)
    )
    return True


def main():
    count = 0
    for n in range(1, 11):
        d = tuple(range(1, n)) + (0,)
        for raw in involutions(n):
            j = tuple(raw)
            edges = [(i, x) for i, x in enumerate(j) if i < x]
            r = len(edges) + 1 - len(cycles(mul(d, j)))
            if not r:
                continue
            circuits = list(circuit_words(d, j, edges))
            for chosen in combinations(range(len(edges)), r):
                count += verify(d, j, edges, chosen, circuits)
    assert count
    print(f"Checked {count} nonempty certified chord subsets through degree ten.")


if __name__ == "__main__":
    main()
