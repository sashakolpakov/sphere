"""Check the port tree at every mask, and the polygon quotient at every quartic root."""

from collections import Counter, defaultdict
from math import gcd

from verify_pinned_three_leaf_layers import cycles_of, product, reflect
from verify_trivalent_registration_masks import commuting_involutions


def components(*orders):
    n = len(orders[0])
    names = [-1]*n
    number = 0
    for start in range(n):
        if names[start] >= 0:
            continue
        names[start] = number
        todo = [start]
        while todo:
            i = todo.pop()
            for order in orders:
                j = order[i]
                if names[j] < 0:
                    names[j] = number
                    todo.append(j)
        number += 1
    return names,number


def tree(W, eta, G, lam, gamma):
    component, size = components(W,eta)
    assert components(eta,lam,gamma) == (component,size)
    cs = list(cycles_of(W))
    where = {i:j for j,C in enumerate(cs) for i in C}
    g = [where[G[C[0]]] for C in cs]
    owners = [component[C[0]] for C in cs]
    assert len(cs) == 2*size-1
    assert sum(i == j for i,j in enumerate(g)) == 1
    return cs, where, g, owners, component


def check_root(b, data):
    cs, where, g, owners, component = data
    block = [where[b[C[0]]] for C in cs]
    U = product(g,block)
    assert product(U,U,U,U) == tuple(range(len(cs)))
    exchange = {a:component[b[i]] for i,a in enumerate(component)}
    q = sum(a < j for a,j in exchange.items())
    labels = [0 if exchange[a]==a else
              min(a,exchange[a])+1 if a<exchange[a] else -(min(a,exchange[a])+1)
              for a in owners]
    rank_rows = []
    polygons = set()
    for C in cycles_of(U):
        parity = frozenset(C)
        if any(block[i] in parity for i in C):
            assert sum(labels[i] for i in C) == 0
            continue
        marker = min(frozenset(C),frozenset(block[i] for i in C),key=min)
        if marker in polygons:
            continue
        polygons.add(marker)
        mult = Counter()
        for i in C:
            x = labels[i]
            mult[abs(x)] += (x>0)-(x<0)
        rank_rows.append({i:v for i,v in mult.items() if v})
    # All polygons are edge-disjoint nonempty trails in the quotient tree,
    # so their rank is exactly their count, including over the rationals.
    assert not any(0 in row for row in rank_rows)
    assert len(polygons) <= q
    pivots = {}
    for row in rank_rows:
        v = row.copy()
        while v:
            idx = min(v)
            if idx not in pivots:
                pivots[idx] = v
                break
            w = pivots[idx]
            v = {j:w[idx]*v.get(j,0)-v[idx]*w.get(j,0) for j in v.keys()|w.keys()}
            v = {j:a for j,a in v.items() if a}
        assert v
    return q == len(polygons),q


def main():
    counts = Counter()
    for n in (3,5,7,9,11,13,15):
        ids = tuple(range(n))
        eta,G = reflect(n,2),reflect(n,3)
        possible = defaultdict(list)
        for b in commuting_involutions(eta):
            U = product(G,b)
            possible[product(U,U,U,U)].append(b)
        for h in ids:
            if gcd(h,n) != 1:
                continue
            H = reflect(n,h)
            pairs = [(i,j) for i,j in enumerate(H) if i<j]
            for mask in range(1<<len(pairs)):
                m = list(ids)
                for bit,(i,j) in enumerate(pairs):
                    if mask>>bit&1:
                        m[i],m[j]=j,i
                W = product(G,m,reflect(n,h+1),m)
                data = tree(W,eta,G,product(H,m),product(G,m,G))
                counts["tree"] += 1
                for b in possible.get(W,()):
                    full,rank = check_root(b,data)
                    counts["root"] += 1
                    counts["full"] += full
                    counts["nonzero"] += bool(full and rank)
    print(dict(counts))


if __name__ == "__main__":
    main()
