"""Check the even presentation, local Petrie Euler counts, and literal fixed vertices."""

from collections import Counter

from regina import engine as regina

from verify_growing_common_power_roots import compose, cycles, inverse, relative
from verify_plane_edge_pairing_commutator_transfer import edge_pairings, orbit, small_plane_maps
from verify_tree_shore_positive_cycles import native_table


def parity_homology(a, c, h):
    n = len(a)
    index = {}
    for i in range(n):
        if i not in index:
            j = len(index)//4 + 1
            index[i] = index[c[i]] = j
            index[h[i]] = index[c[h[i]]] = -j
    ai = inverse(a)
    krow = compose(h, compose(a, compose(h, ai)))
    raw = []
    seen = set()
    for word in cycles(krow):
        if word[0] in seen:
            continue
        seen.update(h[i] for i in word)
        raw.append([z for i in word for z in (-index[i], index[ai[i]])])
    cover = regina.MatrixInt(2*len(raw), n//2-1)
    for j, word in enumerate(raw):
        for base in (0, 1):
            sheet = base
            for letter in word:
                tail = sheet if letter > 0 else 1-sheet
                key = 2*(abs(letter)-1) + tail
                if key:  # Delete the one lifted edge in a spanning tree.
                    cover.set(2*j+base, key-1, cover.entry(2*j+base, key-1)+(1 if letter > 0 else -1))
                sheet = 1-sheet
            assert sheet == base
    return regina.AbelianGroup(cover)


def local_characteristics(a, h, x):
    unseen = set(range(len(a)))
    fixed = spheres = 0
    ac = cycles(a)
    xc = cycles(x)
    while unseen:
        root = min(unseen)
        host = orbit(root, (a, h))
        unseen.difference_update(host)
        colour_orbit = orbit(root, (a, x))
        is_fixed = h[root] in colour_orbit
        chi = sum(z[0] in host for z in ac) - len(host)//2 + sum(z[0] in host for z in xc)//2
        assert chi == (1 if is_fixed else 2)
        fixed += is_fixed
        spheres += not is_fixed
    return fixed, spheres


def test(a, c, h):
    n = len(a)
    b = compose(a, c)
    u = compose(a, compose(h, inverse(a)))
    x = compose(u, h)
    table = native_table(a, relative(x, b), x)
    assert parity_homology(a, c, h) == table.homology()
    if not table.isClosed() or not table.isValid():
        return None

    p, _ = local_characteristics(a, h, x)
    d, _ = local_characteristics(b, h, x)
    fixed = set()
    # The native constructor orders the colours as A, B, I, X.
    for i in range(2*n):
        target = h[i] if i < n else n+u[i-n]
        s = table.tetrahedron(i)
        t = table.tetrahedron(target)
        for k, mapped in enumerate((0, 1, 3, 2)):
            if s.vertex(k).index() == t.vertex(mapped).index():
                fixed.add(s.vertex(k).index())
    assert len(fixed) == p+d
    if table.homology().rank() == 0:
        assert p+d == 2
        return p, d
    return None


if __name__ == '__main__':
    for n, shapes in small_plane_maps(4):
        c = tuple(i^1 for i in range(n))
        total = 0
        profiles = Counter()
        for a in shapes:
            for h in edge_pairings(c):
                t = test(a, c, h)
                total += 1
                if t is not None:
                    profiles[t] += 1
        print(f'darts={n} integral even-subgroup checks={total} rational-homology-sphere profiles={dict(sorted(profiles.items()))}')
