"""Check short literal paths and host-wise binary losses in the quadrilateral sector."""

from collections import Counter
from itertools import product

from regina import engine as regina

from verify_growing_common_power_roots import compose, cycles, inverse, orbit_names
from verify_odd_central_pairing_certificate import binary_rank, quartet_rows
from verify_page_block_decoder import barycentric_rows
from verify_transversal_conjugate_neighbourhoods import direct_sum
from verify_zero_cost_page_joins import join_sites, swap_outputs


def odd_names(word):
    return [x for x, n in Counter(map(abs, word)).items() if n % 2]


def two_paths(word, start, end, other_start, other_end):
    edges = [(-x, y) for x, y in zip(word, word[1:] + word[:1])]

    def follow(current, goal, remaining, next_pair):
        if current == goal:
            if next_pair:
                return follow(*next_pair, remaining, ())
            return True
        for i, (u, v) in enumerate(edges):
            if i in remaining and current in (u, v):
                target = v if current == u else u
                if follow(target, goal, remaining - {i}, next_pair):
                    return True
        return False

    return follow(start, end, set(range(len(edges))), (other_start, other_end))


def check_short_words():
    tested = 0
    for length in (2, 4):
        for word in product((1, -1, 2, -2, 3, -3), repeat=length):
            marked = odd_names(word)
            if len(marked) == 2:
                u, v = marked
                assert (two_paths(word, u, v, -u, -v)
                        or two_paths(word, u, -v, -u, v)
                        or two_paths(word, u, -u, v, -v))
                tested += 1
    return tested


def flag_pairing(tri, seed):
    rows, _ = barycentric_rows(tri, seed)
    for page in (2, 3):
        while options := join_sites(rows, page):
            i = min(options)
            j = rows[page].index(rows[5 - page][i])
            rows = tuple(swap_outputs(row, i, j) if p == page else row
                         for p, row in enumerate(rows))
    _, edge, left, right = rows
    n = len(edge)
    h = tuple((i + n) % (2 * n) for i in range(2 * n))
    splice = list(range(2 * n))
    splice[0], splice[n] = n, 0
    a = compose(direct_sum(inverse(left), inverse(right)), splice)
    return a, direct_sum(edge, edge), h


def check_hosts(a, c, h):
    host = orbit_names(a, h)
    orbits = cycles(compose(h, compose(a, compose(h, inverse(a)))))
    seen = set()
    hosts = []
    for row in orbits:
        if row[0] not in seen:
            seen.update(h[i] for i in row)
            hosts.append(host[row[0]])
    vectors, pairs = [], []
    parity = Counter()
    four = Counter()
    for block, word in zip(hosts, quartet_rows(a, c, h), strict=True):
        assert len(word) in (2, 4)
        names = odd_names(word)
        vector = sum(1 << (i - 1) for i in names)
        vectors.append(vector)
        parity[block] ^= vector
        if len(names) == 2:
            pairs.append(vector)
        elif len(names) == 4:
            four[block] += 1
    assert not any(parity.values())
    gain = binary_rank(vectors) - binary_rank(pairs)
    surplus = sum(n - 1 for n in four.values())
    assert gain <= surplus
    return sum(four.values()), gain, surplus


if __name__ == '__main__':
    print(f'{check_short_words()} raw two-odd words have disjoint local paths')
    examples = [regina.Triangulation3.fromIsoSig(s) for s in ('bkaagj', 'dLQbcbchxcb', 'dLQabccbcsw')]
    examples += [regina.Example3.simplicialSphere(), regina.Example3.lens(5, 2), regina.Example3.threeTorus()]
    for tri in examples:
        values = sorted({check_hosts(*flag_pairing(tri, seed)) for seed in (0, 17, 52, 103, 419)})
        print(f'N={tri.size()} H1={tri.homology()} (four-name rows, rank gain, surplus)={values}')
