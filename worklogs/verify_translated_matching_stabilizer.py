"""Compare all surviving orbit words, including the native words, with the three-family presentation."""

from collections import Counter

from verify_independent_six_port_registration import (
    add_tracks, check_action, cyclic_reduce, cycles, make_table, reduction_away_from_the_six_ports,
    then, track_records, word_class,
)


def check(p):
    k = len(p)
    assert all(p[i] != i and p[p[i]] == i for i in range(k))
    q = [(p[(i+1) % k]-1) % k for i in range(k)]
    sigma = [p[q[i]] for i in range(k)]
    table, old_t, plus, minus = make_table(p, sigma)
    rename = reduction_away_from_the_six_ports(p, table, plus, minus)
    final = add_tracks(table, track_records(p, sigma, table, old_t), p, sigma)
    check_action(final)
    e, r, t, labels = final
    expected = Counter()
    for perm, parts in (
        (p, [[3*i+2, -3*i-1, 3*i+2] for i in range(k)]),
        (q, [[-3*i-3, -3*i-2, 3*i+1] for i in range(k)]),
        (sigma, [[3*i+1, 3*i+3] for i in range(k)])
    ):
        for orbit in cycles(perm):
            expected[word_class(tuple(x for i in orbit for x in parts[i]))] += 2

    actual = Counter()
    exceptional = []
    for orbit in cycles(then(t, e)):
        word = cyclic_reduce(rename[labels[d]] for d in orbit)
        if any(abs(x) == 3*k+1 for x in word):
            assert sum(abs(x) == 3*k+1 for x in word) == 1
            exceptional.append(word_class(tuple(word)))
        elif word:
            actual[word_class(tuple(word))] += 1
    assert len(exceptional) == 2 and exceptional[0] == exceptional[1]
    assert actual == expected


if __name__ == "__main__":
    for matching in ([1, 0], [2, 3, 0, 1], [1, 0, 5, 4, 3, 2],
                     [1, 0, 7, 6, 9, 8, 3, 2, 5, 4]):
        check(matching)
    print("Verified each surviving relator on the expanded coset tables.")
