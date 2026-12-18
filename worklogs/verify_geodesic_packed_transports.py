"""Check packed native ports and both junction transports on the repaired action."""

from verify_detached_sextuple_returns import add_returns, check_action, cycles, detached, site, then
from verify_independent_six_port_registration import reduce_word
from verify_phase_port_cyclic_repair import cyclic_reduce, eliminate_short_rows
from verify_registered_permutation_returns import add_boundaries, subgraph


def change_packed_pairing(pi, nu, source):
    e, r, old_t, labels = source
    t, new_labels = old_t[:], labels[:]
    for i, target in enumerate(nu):
        for colour in range(3):
            d = 3*site(2, i, pi) + colour
            other = old_t[3*site(2, target, pi) + colour]
            t[d], t[other] = other, d
            new_labels[other] = -labels[d]
    return e, r, t, new_labels


def check(pi, lam):
    k = len(pi)
    inv = {j: i for i, j in enumerate(pi)}
    nu = [inv[lam[j]] for j in pi]
    original = detached(pi)
    source = add_returns(original, pi)
    table = change_packed_pairing(pi, nu, source)
    check_action(table)
    e, r, t, labels = table
    ends = {}
    for i in range(k):
        for c in range(3):
            d = 3*site(2, i, pi) + c
            ends[d] = i, c, 1
            ends[source[2][d]] = i, c, -1
    local = [[labels[d] for d in o] for o in cycles(then(t, e)) if ends.keys().isdisjoint(o)]
    im, extra = eliminate_short_rows(max(labels), local)
    assert not extra
    a = [im[site(0, i, pi)+1] for i in range(k)]
    y = [im[site(2, i, pi)+1] for i in range(k)]
    mark = im[-1]
    assert len(set(map(abs, a+y+[mark, 0]))) == 2*k+2
    assert set(map(abs, im)) == set(map(abs, a+y+[mark, 0]))

    def signed(letter):
        return im[abs(letter)] * (1 if letter > 0 else -1)

    for d, (i, c, sign) in ends.items():
        if sign > 0:
            continue
        n = e[d]
        segment = []
        while n not in ends:
            segment.append(signed(labels[n]))
            n = e[t[n]]
        next_packed = (pi[i]+1) % k
        expected = [mark, -a[0]] if c == 2 and next_packed == 0 else []
        assert reduce_word(segment) == expected
        assert ends[n] == (inv[next_packed] if c == 2 else i, c, 1)

    shift_lam = [(j+1) % k for j in lam]
    if len(cycles(lam))+len(cycles(shift_lam)) == k+1:
        native = [cyclic_reduce(labels[d] for d in o) for o in cycles(then(t, e))]
        images, rest = eliminate_short_rows(max(labels), native)
        assert not rest and len(set(map(abs, images))) == k+1
        assert all(images[site(2, i, pi)+1] == 0 for i in range(k))

    rotation = subgraph(pi, original, table)
    check_action(add_boundaries(table, rotation))
    j, old_j = then(r, t), then(original[1], original[2])
    faces = cycles(then(r, e))
    at = {d: i for i, o in enumerate(faces) for d in o}
    hub = next(o for o in cycles(then(original[1], original[0])) if 1 in o)
    start = hub.index(1)
    hub = hub[start:] + hub[:start]
    junctions = [at[hub[0]]] + [at[hub[12*i+6]] for i in range(k)]
    ports, private = {}, []
    for i, target in enumerate(nu):
        def dart(owner, role, col):
            return 3*site(role, owner, pi)+col
        ports[old_j[dart(i, 17, 0)]] = 'S'
        ports[j[old_j[dart(i, 7, 2)]]] = 'N'
        ports[j[dart(i, 13, 2)]] = 'X'
        for c, role in ((1, 16), (2, 23)):
            a0, a1 = dart(i, 2, c), dart(target, role, c)
            assert at[a0] == junctions[pi[i]+1]
            assert at[j[a0]] == at[a1]
            assert at[j[a1]] == junctions[pi[target]+1]
            assert signed(labels[a0]) == y[i] and signed(labels[a1]) == 0
            private.append(at[a1])
            ports[a0], ports[j[a1]] = f'a{c}', f'b{c}'
    assert len(set(junctions + private)) == 3*k+1
    for h, v in enumerate(junctions):
        order = tuple(ports[d] for d in faces[v] if d in ports)
        expected = ('a1', 'S', 'a2', 'b2', 'X', 'N', 'b1')
        if h == 0:
            expected = ('N',)
        elif h == k:
            expected = tuple(z for z in expected if z != 'N')
        assert len(order) == len(expected) and any(order[i:]+order[:i] == expected for i in range(len(order)))


if __name__ == '__main__':
    for pi, lam in [([0],[0]), ([2,0,1],[2,1,0]), ([2,0,3,1],[3,2,1,0]),
                    ([2,4,0,1,3],[4,0,1,2,3]), ([2,4,0,1,3],[1,2,3,4,0]),
                    ([1,0,5,4,3,2],[2,0,1,5,3,4])]:
        check(pi, lam)
    print('Verified the native first-return words and both packed transports.')
