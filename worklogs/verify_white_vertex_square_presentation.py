"""Direct row ranks and noncommuting white-potential substitutions."""

from collections import Counter, defaultdict
from itertools import permutations

from verify_neutral_component_formula_at_fixed_sites import orbit_count, rank
from verify_positive_tree_branch_extension import cycles, cyclic_word, inverse, invert_word, product


def canonical(word):
    return min(cyclic_word(word), cyclic_word(invert_word(word)))


def check(p, s, r, check_words):
    n = len(p)
    f = product(s,p)
    op, of = orbit_count(r,p), orbit_count(r,f)
    for q, count in ((p,op),(f,of)):
        if len(cycles(q))+len(cycles(product(r,q)))+len(cycles(r)) != n+2*count:
            return None
    vertices = cycles(r)
    vcount = len(vertices)
    node = {i: j for j,row in enumerate(vertices) for i in row}
    pinv = inverse(p)
    neighbours = defaultdict(list)
    squares = []
    short = True
    for edge in cycles(s):
        k = edge[0]
        v, u = node[k], node[pinv[k]]
        if len(edge) == 1:
            squares.append((-v-1,u+1))
            continue
        l = edge[1]
        w, z = node[l], node[pinv[l]]
        neighbours[v].append((w,u))
        neighbours[w].append((v,z))
        squares.append((-v-1,z+1,-w-1,u+1))
        short &= bool({v,w} & {u,z})
    raw = [sum(1<<i for i in row) for q in (p,f,product(r,p),product(r,f))
           for row in cycles(q)]
    white = []
    for row in squares:
        mask = 0
        for letter in row:
            mask ^= 1 << (abs(letter)-1)
        white.append(mask)
    bg, bh = n-rank(raw), vcount-rank(white)
    assert bg+op+of == 1+bh

    if check_words:
        g = {0: ()}
        stack = [0]
        while stack:
            v = stack.pop()
            for w, u in neighbours[v]:
                if w in g:
                    continue
                g[w] = (-w-1,u+1)+g[v]
                stack.append(w)
        h = {v:(v+1,)+gv for v,gv in g.items()}
        words = []
        for i in range(n):
            words.append(invert_word(g[node[i]])+g[node[p[i]]]
                         +invert_word(h[node[f[i]]])+h[node[i]])
        before = Counter(filter(None,(canonical(w) for w in words)))
        after = Counter(filter(None,(canonical(w) for w in squares)))
        assert before == after
    return short,bg


if __name__ == "__main__":
    counts = Counter()
    nonabelian = 0
    for n in (3,5,7):
        clock = tuple(range(1,n))+(0,)
        perms = list(permutations(range(n)))
        for s in perms:
            if s[0] != 0 or any(len(row)!=2 for row in cycles(s) if row!=(0,)):
                continue
            r = product(clock,s)
            if len(cycles(r))+len(cycles(s))!=n+1 or max(map(len,cycles(r)))>4:
                continue
            for index,p in enumerate(perms):
                sample = index%19==0
                result = check(p,s,r,sample)
                if result is not None:
                    counts[result]+=1
                    nonabelian += sample
    print("Marginally planar charts:", sum(counts.values()))
    print("Direct noncommuting substitutions:", nonabelian)
    print("Zero binary rank with every square shortened:", counts[True,0])
