"""Trace the two independent four-band comparison curves in the signed wheel."""

from collections import Counter, deque

from verify_adaptive_ribbon_cap_voltages import euler, sew, verify_flat
from verify_removed_exceptional_cycle import orbit_sets
from verify_rose_fibre_wheel import ordinary_weights, pairings, reduced
from verify_split_ternary_return_folds import split
from verify_ternary_square_triangle_test import compose, inverse, presentation


def opposite(word):
    return tuple(-x for x in reversed(word))


def owner(parts):
    return {x: i for i, cc in enumerate(parts) for x in cc}


def prepare(even, odd, *, return_material=False):
    g = len(even)
    sigma = tuple(2 * (even[i // 2] if i % 2 == 0 else odd[i // 2]) + i % 2 for i in range(2*g))
    c, _, _, _ = split(sigma)
    weights = ordinary_weights(sigma)
    shades = [0 if w == 0 else (-1)**((abs(w)-1) % 2) * (1 if w > 0 else -1) for w in weights]
    # Every nonempty edge word consists entirely of inverse g letters.
    lengths = [1-v for v in shades]
    addresses = [(b, i) for i in range(2*g) for b in range(3)]
    fields = [(s, a, j) for s in "AB" for a in addresses for j in (0, 1)]
    fields.extend(("S", a, 1) for a in addresses)
    positive_last = {("A", 1, 0), ("A", 2, 1), ("B", 1, 0), ("S", 1, 1), ("S", 2, 1)}
    negative_last = {("B", 0, 0)}
    across, corner, rows = {}, {}, []
    for i, (s, (b, j), role) in enumerate(fields):
        wall = []
        cuts = []
        positions = {}
        for a in range(4):
            h = 4*i + a
            sign = (-1)**a
            indexes = list(range(lengths[h]+1))
            if sign < 0:
                indexes.reverse()
            for v in indexes:
                wall.append((h, v, sign))
                if v == indexes[-1]:
                    continue
                flag = h, (v if sign > 0 else v-1)
                positions[flag] = len(wall)
                wall.append(flag)
                cuts.append((flag, -sign))
        use_last = (s, b, role) in (positive_last if j % 2 == 0 else negative_last)
        for u, v in pairings(cuts)[-1 if use_last else 0]:
            across[u] = v
            across[v] = u
        seen = set()
        for start in range(len(wall)):
            if start in seen:
                continue
            p = start
            row = []
            while p not in seen:
                seen.add(p)
                entry = wall[p]
                if len(entry) == 2:
                    p = (positions[across[entry]]+1) % len(wall)
                else:
                    row.append(entry)
                    p = (p+1) % len(wall)
            assert p == start
            if row:
                rows.append(row)
            for (h1, z1, s1), (h2, z2, s2) in zip(row, row[1:]+row[:1]):
                x, y = (h1, z1, int(s1 > 0)), (h2, z2, int(s2 < 0))
                corner[x], corner[y] = y, x

    cuts = sorted(across)
    ix = {x: j for j, x in enumerate(cuts)}
    ci = inverse(c)
    rot = tuple(ix[ci[h], v] for h, v in cuts)
    bands = tuple(ix[across[x]] for x in cuts)
    assert len(orbit_sets([rot, bands])) == 1
    count = lambda p: len(orbit_sets([p]))
    assert count(rot)-count(bands)+count(compose(rot,bands)) == 2
    assert count(compose(rot,bands)) == 28*g+1

    if return_material:
        return c, weights, lengths, corner, rows

    # Each segment is oriented from the original B-pole towards the A-pole.
    # The cut fibre has two caps with distinct edge endpoints.
    edge_id = owner(orbit_sets([c]))
    edges = {}
    for h, size in enumerate(lengths):
        for v in range(size+1):
            edges[edge_id[h], v] = (0 if v == 0 else 2, 1 if v == size else 3)
    forest = list(range(4))
    def root(x):
        while x != forest[x]:
            x = forest[x]
        return x
    generators = {}
    for e, (u, v) in edges.items():
        a, b = root(u), root(v)
        if a == b:
            generators[e] = len(generators)
        else:
            forest[a] = b
    group = presentation(len(generators), [
        [(generators[edge_id[h],v], sign) for h,v,sign in row if (edge_id[h],v) in generators]
        for row in rows
    ])
    hom = group.simplify()
    assert group.countGenerators() == 2*g-1 and group.countRelations() == 0
    voltages = {}
    for e, letter in generators.items():
        voltages[e] = tuple((u.generator+1)*(1 if u.exponent > 0 else -1)
                            for u in hom.evaluate(letter).terms() for _ in range(abs(u.exponent)))

    flags = sorted(corner)
    index = {x: j for j,x in enumerate(flags)}
    partner = tuple(index[h,v,1-t] for h,v,t in flags)
    facewalk = []
    words = []
    names = {}
    for h,v,t in flags:
        j,z,s = corner[h,v,t]
        facewalk.append(index[c[j],z,s])
        w = voltages.get((edge_id[h],v), ())
        words.append(opposite(w) if t else w)
        if not lengths[h] and not t:
            names[w] = abs(weights[h])-1
    undo = inverse(facewalk)
    # The disks on opposite ends of an oriented edge have opposite boundary orientations.
    rotation = tuple(undo[i] if x[-1] else facewalk[i] for i,x in enumerate(flags))
    verify_flat(rotation,partner,words)
    assert len(names) == 2*g
    return rotation,partner,tuple(words),names


def short_curves(rotation, partner, words, names, even, odd):
    """Use only four-edge simple loops whose three intermediate disks are private."""
    g = len(even)
    disks = orbit_sets([rotation])
    where = owner(disks)
    # Enumerate the true cyclic sequence in every disk.
    position = {}
    for disk in disks:
        j = min(disk)
        for a in range(len(disk)):
            position[j] = a
            j = rotation[j]
    large = {i for i,d in enumerate(disks) if len(d) >= 6*g}
    target = {27*g, 30*g}
    choices = {}
    for hub in large:
        if len(disks[hub]) not in target:
            continue
        def search(first, at, used, path, voltage):
            for x in disks[at]:
                end = partner[x]
                nxt = where[end]
                new = path+(x,)
                w = reduced(voltage+words[x])
                if nxt == hub and len(new) == 4 and w:
                    pair = next(((a,b) for u,a in names.items() for v,b in names.items()
                                 if a % 2 == 0 and b % 2 and
                                 (reduced(u+opposite(v)) in (w,opposite(w))
                                  or reduced(opposite(u)+v) in (w,opposite(w)))), None)
                    if pair is None:
                        continue
                    a,b = position[first],position[end]
                    n = len(disks[hub])
                    width = min((a-b) % n,(b-a) % n)
                    key = (n,pair)
                    score = width, new
                    if key not in choices or score < choices[key]:
                        choices[key] = score
                elif len(new) < 4 and nxt not in used and nxt not in large:
                    search(first,nxt,used|{nxt},new,w)
        for x in disks[hub]:
            nxt = where[partner[x]]
            if nxt not in large:
                search(x,nxt,{hub,nxt},(x,),words[x])
    for n in target:
        found = {a:b for (s,(a,b)) in choices if s == n}
        odd_inv = inverse(odd)
        expected = {2*i:2*(even[i] if n == 30*g else odd_inv[(i-1) % g])+1 for i in range(g)}
        assert found == expected, (n,found,expected)
    return choices


def boundary_genera(rotation, partner):
    maps = [owner(orbit_sets([p])) for p in (rotation,partner,compose(rotation,partner))]
    out = Counter()
    for cc in orbit_sets([rotation,partner]):
        v,e,f = [len({part[x] for x in cc}) for part in maps]
        out[1-(v-e+f)//2] += 1
    return out


def check(p):
    g = len(p)
    q = tuple((p.index(i)-1) % g for i in range(g))
    rotation,partner,words,names = prepare(p,q)
    choices = short_curves(rotation,partner,words,names,p,q)
    assert all(width == 4 for width,_ in choices.values())
    curves = [curve for _,(_,curve) in sorted(choices.items())]
    for i in range(len(curves)):
        curve = curves[i]
        word = reduced(x for dart in curve for x in words[dart])
        assert bool(word) == (i < g)
        replacement = {}
        if word:
            assert len(word) <= 2 and len({abs(x) for x in word}) == len(word)
            replacement = {word[0]:opposite(word[1:]), -word[0]:word[1:]}
        rotation,partner,new_words,source = sew(rotation,partner,words,curve)
        words = tuple(reduced(z for x in w for z in replacement.get(x,(x,))) for w in new_words)
        renumber = {old:new for new,old in enumerate(source)}
        for j in range(i+1,len(curves)):
            curves[j] = tuple(renumber[x] for x in curves[j])
        if i == g-1:
            assert boundary_genera(rotation,partner) == Counter({0:28*g,g-1:1})
    verify_flat(rotation,partner,words)
    assert boundary_genera(rotation,partner) == Counter({0:28*g+2})
    print(f"{g} blocks: {2*g} disjoint four-band caps, residual free rank {g-1}")


if __name__ == "__main__":
    for order in ((2,0,3,1), (2,5,4,0,1,3), (2,5,4,0,1,6,3)):
        check(order)
