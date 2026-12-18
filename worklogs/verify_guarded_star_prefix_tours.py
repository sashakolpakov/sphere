"""Trace the two signed circuit families in an alternating guard/live register."""

from verify_offset_prefix_registers import (
    binary_rank, canonical, check_native, circuits, compose, inverse,
    macro_rows, matching, native_words, oriented_packet_letters,
)


def verify(u, live):
    n = len(u)
    shift = tuple((j+1) % n for j in range(n))
    t = compose(u, shift)
    assert sum(1 for _ in circuits(t)) == n//2+1
    names = oriented_packet_letters(live)
    packet = tuple(2*(live[j//2] if j % 2 else u[j//2]) + j % 2 for j in range(2*n))
    k = tuple(j if j % 2 else 2*shift[j//2] for j in range(2*n))
    pshift = tuple((j+1) % (2*n) for j in range(2*n))
    boundary = compose(k, inverse(pshift))
    f = pshift + tuple(2*n+j for j in boundary)
    g = matching(4*n, ((2*n+packet[j], packet[pshift[j]]) for j in range(2*n)))
    labels = [names[j//2] if j % 2 else 0 for j in range(2*n)]
    actual = native_words(f, g, 2*labels)

    d = compose(t, compose(live, compose(inverse(t), live)))
    a = compose(live, t)
    e = compose(live, compose(inverse(t), compose(u, compose(t, live))))
    words = []
    back_d = inverse(d)
    back_a = inverse(a)
    for cycle in circuits(back_d):
        row = []
        for j in cycle:
            i = back_a[back_d[j]]
            row.extend((-names[i], names[t[i]]))
        words.append(row)
    for cycle in circuits(compose(e, inverse(t))):
        row = []
        for x in cycle:
            row.extend((names[e[x]], -names[x]))
        words.append(row)
    assert {canonical(row) for row in words} - {()} == actual
    seam_nullity = len(packet) - binary_rank(macro_rows(packet, k))
    assert abs((n//2-binary_rank(words))-seam_nullity) <= 4
    assert check_native(packet, k, width=2) == seam_nullity


if __name__ == '__main__':
    adjacent = matching(8, ((j, j+1) for j in range(0, 8, 2)))
    nested = matching(8, ((0, 7), (1, 6), (2, 3), (4, 5)))
    live = matching(8, ((0, 3), (1, 6), (2, 5), (4, 7)))
    for guard in (adjacent, nested):
        for matching_on_leaves in (adjacent, nested, live):
            verify(guard, matching_on_leaves)
    print('Signed uncut face words, seam rank estimate and dense native returns verified.')
