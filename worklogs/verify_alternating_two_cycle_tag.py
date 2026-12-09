"""Check tagged Schreier pairs and recover the input using only their actions."""

from itertools import permutations

from verify_ternary_branch_orders import compose, cycle_map, cycles, inverse


def tagged_pair(pi):
    g = len(pi)
    a, c, b = list(range(g)), list(range(g, 2*g)), list(range(2*g, 3*g))
    u = list(range(3*g, 3*g + 6 + int(g % 2 == 0)))
    q = [a[0], *u, c[0]]
    q.extend(x for i in range(1, g) for x in (a[i], c[i]))
    q.extend(b)
    r = [a[0], *(u[i] for i in (0, 2, 4, 1, 3)), *u[5:], *a[1:]]
    r.extend(x for j, i in enumerate(inverse(pi)) for x in (b[j], c[i]))
    return cycle_map(q), cycle_map(r)


def trace(p, start):
    out = [start]
    point = p[start]
    while point != start:
        out.append(point)
        point = p[point]
    return out


def recover(q, r):
    d = len(q)
    sigma = compose(inverse(q), r)
    g = sum(len(orbit) == 3 for orbit in cycles(sigma))
    nu = list(range(d))
    for _ in range(6):
        nu = compose(nu, sigma)
    tag = {i for i in range(d) if nu[i] != i}
    assert len(tag) == 5
    back = inverse(q)
    u1, = [i for i in tag if back[i] not in tag]
    q_order = trace(q, back[u1])
    r_order = trace(r, back[u1])
    assert len(q_order) == len(r_order) == d
    u = set(q_order[1:1+d-3*g])
    eta = compose(compose(q, nu), back)
    witness = compose(nu, inverse(eta))
    triple = trace(witness, u1)
    assert triple == [u1, q[u1], q_order[6]]
    assert all(witness[i] == i for i in range(d) if i not in triple)
    q_old = [i for i in q_order if i not in u]
    r_old = [i for i in r_order if i not in u]
    c, b = q_old[1:2*g:2], q_old[2*g:]
    assert r_old[:g] == q_old[:2*g:2] and r_old[g::2] == b
    source = {v:i for i,v in enumerate(c)}
    return inverse([source[v] for v in r_old[g+1::2]])


if __name__ == '__main__':
    for g in range(1, 8):
        count = 0
        for pi in permutations(range(g)):
            q, r = tagged_pair(pi)
            rename = list(reversed(range(len(q))))
            pair = [compose(compose(rename, p), inverse(rename)) for p in (q, r)]
            assert tuple(recover(*pair)) == pi
            count += 1
        print(f'{g} strands: recovered all {count} inputs after sheet renaming')
