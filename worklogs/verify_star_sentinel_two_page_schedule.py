"""Exact words and optional native checks of the two residual pages."""

import argparse
from itertools import permutations, product
from random import Random
from verify_paired_block_separator import (
    inverse, cycles, interval, first_return, split, insert_after,
    reduce_word, invert_word, regina_check,
)


def source(tau):
    m = len(tau)
    active = [i for i in range(m) if tau[i] != i]
    rank = {i: k for k, i in enumerate(active)}
    x, y = lambda i: m+2*rank[i], lambda i: m+2*rank[i]+1
    U, V = [list(range(m+2*len(active))) for _ in range(2)]
    for i in range(m):
        if i not in rank:
            U[i] = (i+1) % m
            continue
        U[i], U[x(i)], U[y(i)] = x(i), y(i), (i+1) % m
        j = tau[i]
        V[i], V[y(j)], V[x(j)] = y(j), x(j), i
    return U, V


class State:
    def __init__(self, tau):
        self.m = len(tau)
        self.active = [i for i in range(self.m) if tau[i] != i]
        rank = {i: k for k, i in enumerate(self.active)}
        self.x = lambda i: self.m+2*rank[i]
        self.y = lambda i: self.m+2*rank[i]+1
        self.u, self.v = source(tau)
        self.words = [()] * self.m + [w for i in self.active
                                      for w in ((i+1,), (-i-1,))]
        self.history = []

    def cut(self, triple, expected, substitutions):
        a, b, d = triple
        ui = inverse(self.u)
        q = [self.v[ui[i]] for i in range(len(ui))]
        interval(q, a, b)
        U = reduce_word(t for i in interval(self.u, a, d) for t in self.words[i])
        V = reduce_word(t for i in interval(self.v, b, d) for t in self.words[i])
        relation = reduce_word(U + invert_word(V))
        assert relation == expected, (triple, relation, expected)
        z = len(self.u)
        words = self.words + [U]
        words[d] = reduce_word(self.words[d] + invert_word(U))

        def sub(word):
            result = []
            for t in word:
                replacement = substitutions.get(abs(t), (abs(t),))
                result.extend(replacement if t > 0 else invert_word(replacement))
            return reduce_word(result)

        self.words = [sub(w) for w in words]
        self.u, self.v = split(self.u, a, d), split(self.v, b, d)
        self.history.append((triple, expected, substitutions))
        return z


def crossing(e, f):
    a, b = sorted(e)
    c, d = sorted(f)
    return a < c < b < d or c < a < d < b


def matchings(vertices):
    if not vertices:
        yield []
    else:
        for k in range(1, len(vertices)):
            for rest in matchings(vertices[1:k] + vertices[k+1:]):
                yield [(vertices[0], vertices[k])] + rest


def replay(pairs, distinguished, pages, order, m=None):
    if m is None:
        m = 2*len(pairs)
    tau = list(range(m))
    for i, j in pairs:
        tau[i], tau[j] = j, i
    state = State(tau)
    x, y = state.x, state.y
    for i in distinguished:
        j = tau[i]
        state.cut((y(i), x(j), i), (-i-1, -j-1), {j+1: (-i-1,)})
    for k in order:
        i, page = distinguished[k], pages[k]
        j = tau[i]
        move = (x(i), j, x(i)) if page == "F" else (i, i, x(j))
        state.cut(move, (i+1,) if page == "F" else (-i-1,), {i+1: ()})
    assert all(not w for w in state.words)
    assert len(state.history) == 2*len(pairs)
    return tau, state


def native(tau, certificate):
    U, V = source(tau)
    m, n = len(tau), len(U)
    u, v = inverse(U), inverse(V)
    ui = inverse(u)
    delta = [v[ui[i]] for i in range(n)]
    assert len(cycles(delta)) == 1
    di = inverse(delta)
    A, B, D = [list(range(2*n)) for _ in range(3)]
    for i in range(n):
        A[i], A[n+i] = n+i, i
        B[n+i], B[i] = delta[i], n+di[i]
        D[i], D[n+u[i]] = n+u[i], i
    original = [row.copy() for row in (A, B, D)]

    def apply(a, b, d):
        nonlocal A, B, D
        ai, bi = inverse(A), inverse(B)
        cu = [ai[D[i]] for i in range(len(A))]
        cv = [bi[D[i]] for i in range(len(A))]
        cq = [bi[A[i]] for i in range(len(A))]
        interval(cu, a, d)
        interval(cv, b, d)
        interval(cq, a, b)
        A, B, D = insert_after(A, a), insert_after(B, b), insert_after(D, d)

    initial = State(tau)
    for i in initial.active:
        apply(initial.y(i), initial.y(i), initial.x(i))
    names = {i: n+u[i] for i in range(n)}
    reference = State(tau)
    for triple, expected, subst in certificate.history:
        native_z = len(A)
        apply(*(names[i] for i in triple))
        z = reference.cut(triple, expected, subst)
        names[z] = native_z
        ai, bi = inverse(A), inverse(B)
        assert all(ai[D[names[i]]] == names[reference.u[i]] for i in names)
        assert all(bi[D[names[i]]] == names[reference.v[i]] for i in names)
    for row, old in zip((A, B, D), original):
        assert first_return(row, range(2*n)) == dict(enumerate(old))
    assert 2*len(A) == 4*m+12*len(initial.active)
    return regina_check((A, B, D))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--regina", action="store_true")
    args = parser.parse_args()
    count = 0
    for s in range(1, 4):
        for pairs in matchings(list(range(2*s))):
            for pages in product("FU", repeat=s):
                if any(pages[a] == pages[b] and crossing(pairs[a], pairs[b])
                       for a in range(s) for b in range(a)):
                    continue
                for orientation in product((0, 1), repeat=s):
                    distinguished = [e[o] for e, o in zip(pairs, orientation)]
                    for order in permutations(range(s)):
                        replay(pairs, distinguished, pages, order)
                        count += 1
    print(f"PASS: {count} exhaustive small certificates, all endpoint choices and residual orders")
    fixtures = [
        ([(0,2),(1,3)], [0,1], ["F","U"], [0,1]),
        ([(0,2),(1,3)], [2,3], ["F","U"], [1,0]),
        ([(0,4),(1,3),(2,6),(5,7)], [4,1,6,5], ["U","U","F","U"], [1,2,0,3]),
    ]
    rng = Random(20261209)
    pairs = fixtures[-1][0]
    for _ in range(200):
        distinguished = [edge[rng.randrange(2)] for edge in pairs]
        pages = ["U","U","F","U"]
        if rng.randrange(2):
            pages = ["F" if p == "U" else "U" for p in pages]
        order = list(range(4))
        rng.shuffle(order)
        replay(pairs, distinguished, pages, order)
    print("PASS: 200 further mixed-order certificates on the crossing-star fixture")
    subset = ([(1,5),(3,7)], [5,3], ["F","U"], [1,0])
    subset_tau, subset_certificate = replay(*subset, m=10)
    print("PASS: matching subset with six unused sentinel sockets")
    if args.regina:
        for pairs, distinguished, pages, order in fixtures:
            tau, certificate = replay(pairs, distinguished, pages, order)
            before, after = native(tau, certificate)
            print(f"PASS native pairs={pairs}, pages={pages}, order={order}: S^3 {before}->{after}")
        before, after = native(subset_tau, subset_certificate)
        print(f"PASS native sparse matching on ten sentinels: S^3 {before}->{after}")


if __name__ == "__main__":
    main()
