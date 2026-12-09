"""Direct face-pairing enumeration of oriented one-vertex closed 3-manifolds."""
from collections import Counter
from itertools import permutations, product
import sys


def parity(p):
    return sum(x > y for i, x in enumerate(p) for y in p[i + 1:]) % 2


perms = list(permutations(range(4)))
even = [p for p in perms if not parity(p)]
odd = [p for p in perms if parity(p)]


def all_pairings(slots):
    if not slots:
        yield ()
        return
    first, *others = slots
    for i, other in enumerate(others):
        for tail in all_pairings(others[:i] + others[i + 1:]):
            yield ((first, other),) + tail


def conjugate(pairing, p):
    return tuple(sorted(tuple(sorted((p[x], p[y]))) for x, y in pairing))


def dual_pairing_reps(n):
    # Move only the face slots, before a single face map is assigned.
    generators = []
    for t in range(n):
        for cyc in [(1, 2, 0, 3), (0, 2, 3, 1)]:
            gen = list(range(4 * n))
            gen[4*t:4*t+4] = [4*t+c for c in cyc]
            generators.append(gen)
        if t:
            gen = list(range(4 * n))
            gen[4*t-4:4*t+4] = gen[4*t:4*t+4] + gen[4*t-4:4*t]
            generators.append(gen)
    seen = set()
    for pairs in all_pairings(list(range(4*n))):
        if pairs in seen:
            continue
        orbit = [pairs]
        seen.add(pairs)
        for state in orbit:
            for p in generators:
                moved = conjugate(state, p)
                if moved not in seen:
                    seen.add(moved)
                    orbit.append(moved)
        reached = {0}
        for _ in range(n):
            for a, b in pairs:
                if a//4 in reached or b//4 in reached:
                    reached.update([a//4, b//4])
        if len(reached) == n:
            yield pairs


def gluings(n, pairs, vertex_maps=odd):
    options = [[p for p in vertex_maps if p[a%4] == b%4] for a,b in pairs]
    for assignment in product(*options):
        g = [None] * (4*n)
        for (a,b), p in zip(pairs, assignment):
            g[a] = b//4, p
            g[b] = a//4, tuple(p.index(i) for i in range(4))
        yield g


def triangulation_code(g, allow_reflection):
    """Root on a fully ordered tetrahedron and propagate a frame across the dual graph."""
    codes = []
    for t0 in range(len(g)//4):
        for f0 in (perms if allow_reflection else even):
            frames = {t0: f0}
            ids = {t0: 0}
            tets = [t0]
            code = []
            for t in tets:
                frame = frames[t]
                for face in frame:
                    u, p = g[4*t + face]
                    across = tuple(p[v] for v in frame)
                    if u not in frames:
                        # This fixed transposition preserves local positive frames
                        # when the input gluings are oriented.
                        frames[u] = (across[1], across[0], across[2], across[3])
                        ids[u] = len(tets)
                        tets.append(u)
                    code.append((ids[u], tuple(frames[u].index(v) for v in across)))
            codes.append(tuple(code))
    return min(codes)


def link_perms(g):
    n = len(g)//4
    darts = [(t,v,f) for t in range(n) for v in range(4) for f in range(4) if f != v]
    index = {d:i for i,d in enumerate(darts)}
    rot, flip = [], []
    for t,v,f in darts:
        cycle = [x for x in range(4) if x != v]
        if v%2:
            cycle.reverse()
        rot.append(index[t,v,cycle[(cycle.index(f)+1)%3]])
        u,p = g[4*t+f]
        flip.append(index[u,p[v],p[f]])
    return rot, flip


def count_cycles(p):
    done = set()
    cycles = 0
    for i in range(len(p)):
        if i not in done:
            cycles += 1
            while i not in done:
                done.add(i)
                i = p[i]
    return cycles


def canonical_link(rot, flip):
    """Canonical rooted BFS tables for the two distinguished dessin generators."""
    codes = []
    for root in range(len(rot)):
        order = [root]
        number = {root:0}
        code = []
        for d in order:
            for j in (rot[d], flip[d]):
                if j not in number:
                    number[j] = len(order)
                    order.append(j)
                code.append(number[j])
        if len(order) != len(rot):
            return None
        codes.append(tuple(code))
    return min(codes)


def enumerate_size(n):
    oriented = {}
    unoriented = {}
    pairs_checked = gluings_checked = 0
    for pairs in dual_pairing_reps(n):
        pairs_checked += 1
        for g in gluings(n, pairs):
            gluings_checked += 1
            rot, flip = link_perms(g)
            # 4n triangular faces and 6n edges in all vertex links together.
            if count_cycles([rot[j] for j in flip]) != 2 + 2*n:
                continue
            lk = canonical_link(rot, flip)
            if lk is None:
                continue
            code = triangulation_code(g, False)
            if code in oriented:
                continue
            oriented[code] = lk
            mirror = canonical_link([rot[rot[i]] for i in range(len(rot))], flip)
            unoriented[triangulation_code(g, True)] = min(lk, mirror)
    print(f'n={n}, connected face-pairing representatives {pairs_checked}, '
          f'face maps visited {gluings_checked}')
    for convention, result in [('oriented', oriented), ('unoriented', unoriented)]:
        counts = Counter(result.values())
        hist = Counter(counts.values())
        print(f'{convention}: {len(result)} triangulations, {len(counts)} links, '
              f'multiplicity -> number of links {dict(sorted(hist.items()))}')
    return Counter(oriented.values())


if __name__ == '__main__':
    for n in map(int, sys.argv[1:] or ['1', '2', '3']):
        enumerate_size(n)
