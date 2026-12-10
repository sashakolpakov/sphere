"""Exact signed-word certificates for batching vertex-rotation face banks.

The graph is loopless; parallel edges are allowed.  Halfedge h crosses edge
h//2 to h^1.  The row omega permutes ports within each vertex, and its oriented
faces are cycles of theta=omega^-1 lambda.  A switch at ports a,b of one vertex
right-multiplies omega and therefore left-multiplies theta by (a b).

Each planar gap is certified by an explicit band graph, actual free-word
identities, and a dual-tree elimination of its final boundary words.  This is
a combinatorial normal-generation certificate, not a mesh or sphere test.

Run: python3 -B worklogs/verify_batched_rotation_faces.py
"""

import argparse
from functools import lru_cache
from itertools import combinations, permutations, product
from random import Random


def inverse(p):
    out = [0] * len(p)
    for i, j in enumerate(p):
        out[j] = i
    return out


def cycles(p):
    seen, out = set(), []
    for x in range(len(p)):
        if x in seen:
            continue
        c = []
        while x not in seen:
            seen.add(x)
            c.append(x)
            x = p[x]
        out.append(tuple(c))
    return out


def invert_word(word):
    return tuple(-x for x in reversed(word))


def reduce_word(word):
    out = []
    for x in word:
        if out and out[-1] == -x:
            out.pop()
        else:
            out.append(x)
    return tuple(out)


def cyclic_reduce(word):
    word = reduce_word(word)
    while len(word) > 1 and word[0] == -word[-1]:
        word = word[1:-1]
    return word


def rotate(c, x):
    i = c.index(x)
    return c[i:] + c[:i]


class UnionFind:
    def __init__(self, n):
        self.parent = list(range(n))

    def root(self, x):
        while self.parent[x] != x:
            self.parent[x] = self.parent[self.parent[x]]
            x = self.parent[x]
        return x

    def join(self, a, b):
        a, b = self.root(a), self.root(b)
        if a == b:
            return False
        self.parent[b] = a
        return True


def letter(h):
    return (h // 2 + 1) * (1 if h % 2 == 0 else -1)


def graph_ports(vertices, edges):
    ports = [[] for _ in range(vertices)]
    for i, (u, v) in enumerate(edges):
        assert u != v
        ports[u].append(2 * i)
        ports[v].append(2 * i + 1)
    return ports


def theta_of(omega):
    oi = inverse(omega)
    return [oi[h ^ 1] for h in range(len(omega))]


def face_words(theta):
    return [tuple(map(letter, c)) for c in cycles(theta)]


def eliminate_single_occurrences(relators, generators):
    """Use a relator with exactly one occurrence of a generator to remove it."""
    alive = set(generators)
    while alive:
        choice = None
        for j, word in enumerate(relators):
            counts = {}
            for x in word:
                counts[abs(x)] = counts.get(abs(x), 0) + 1
            for i, x in enumerate(word):
                if abs(x) in alive and counts[abs(x)] == 1:
                    choice = j, i, x
                    break
            if choice is not None:
                break
        if choice is None:
            return False
        j, i, x = choice
        word = relators.pop(j)
        rest = word[i + 1:] + word[:i]
        positive = invert_word(rest) if x > 0 else rest
        negative = invert_word(positive)
        new_relators = []
        for word in relators:
            expanded = []
            for letter_value in word:
                if letter_value == abs(x):
                    expanded.extend(positive)
                elif letter_value == -abs(x):
                    expanded.extend(negative)
                else:
                    expanded.append(letter_value)
            new_relators.append(cyclic_reduce(expanded))
        relators = new_relators
        alive.remove(abs(x))
    return not any(relators)


class PlanarGap:
    def __init__(self, theta, vertex):
        self.theta = list(theta)
        self.vertex = vertex
        initial = cycles(theta)
        self.owner = {}
        self.prefix = {}
        self.wrap = {}
        self.initial_words = []
        for i, c in enumerate(initial):
            prefix = ()
            for h in c:
                self.owner[h] = i
                self.prefix[h] = prefix
                prefix += (letter(h),)
            self.wrap[c[-1]] = i
            self.initial_words.append(prefix)
        self.uf = UnionFind(len(initial))
        self.bands = []
        self.feet = []
        self.images = []
        self.paths = {h: () for h in range(len(theta))}
        self.history = []
        self.word_checks = 0
        self.check_words()

    def raising(self, a, b):
        cc = {h: i for i, c in enumerate(cycles(self.theta)) for h in c}
        return (cc[a] != cc[b]
                and self.uf.root(self.owner[a]) == self.uf.root(self.owner[b]))

    def map_band_word(self, word):
        out = []
        for x in word:
            image = self.images[abs(x) - 1]
            out.extend(image if x > 0 else invert_word(image))
        return tuple(out)

    def check_words(self):
        band_boundaries = []
        for c in cycles(self.theta):
            lhs = self.prefix[c[0]] + tuple(map(letter, c)) + invert_word(self.prefix[c[0]])
            rhs, band_word = [], []
            for h in c:
                if h in self.wrap:
                    rhs.extend(self.initial_words[self.wrap[h]])
                rhs.extend(self.map_band_word(self.paths[h]))
                band_word.extend(self.paths[h])
            # Exact equality of free words, before imposing any relator.  Modulo
            # the initial face words, this is the image of the band-graph loop.
            assert reduce_word(lhs) == reduce_word(rhs)
            v = self.owner[c[0]]
            start = v
            for x in band_word:
                u, w = self.bands[abs(x) - 1]
                if x < 0:
                    u, w = w, u
                assert v == u
                v = w
            assert v == start
            band_boundaries.append(tuple(band_word))
            self.word_checks += 1
        self.history.append(band_boundaries)

    def step(self, a, b, allow_genus=False):
        assert a != b and self.vertex[a] == self.vertex[b]
        if not allow_genus:
            assert not self.raising(a, b)
        old_cycles = cycles(self.theta)
        ca = rotate(next(c for c in old_cycles if a in c), a)
        cb = next(c for c in old_cycles if b in c)
        same = b in ca
        ti = inverse(self.theta)
        u, v = ti[a], ti[b]
        e = len(self.bands) + 1
        self.bands.append((self.owner[a], self.owner[b]))
        self.feet.append((a, b))
        self.images.append(self.prefix[a] + invert_word(self.prefix[b]))
        self.uf.join(self.owner[a], self.owner[b])
        self.paths[u] += (e,)
        self.paths[v] += (-e,)
        self.theta[u], self.theta[v] = b, a
        new_cycles = cycles(self.theta)
        if same:
            j = ca.index(b)
            assert rotate(next(c for c in new_cycles if a in c), a) == ca[:j]
            assert rotate(next(c for c in new_cycles if b in c), b) == ca[j:]
        else:
            assert rotate(next(c for c in new_cycles if a in c), a) == ca + rotate(cb, b)
        # The local identities above are literal signed concatenation identities;
        # no cyclic reversal or commutative exponent calculation is substituted.
        components = len({self.uf.root(i) for i in range(len(self.initial_words))})
        chi = len(self.initial_words) - len(self.bands)
        twice_genus = 2 * components - len(new_cycles) - chi
        assert twice_genus >= 0 and twice_genus % 2 == 0
        if not allow_genus:
            assert twice_genus == 0
        self.check_words()

    def finish(self):
        # Contract a spanning forest of the band graph.  The remaining edge
        # letters freely generate its fundamental group.  Planarity makes the
        # dual graph a forest, so final boundary relators kill them by leaf
        # elimination.  We check that elimination on the actual signed words.
        tree = UnionFind(len(self.initial_words))
        non_tree = set()
        for e, (u, v) in enumerate(self.bands, 1):
            if not tree.join(u, v):
                non_tree.add(e)
        relators = [cyclic_reduce(tuple(x for x in w if abs(x) in non_tree))
                    for w in self.history[-1]]
        alive, eliminated = set(non_tree), []
        while alive:
            unit = next((abs(w[0]) for w in relators if len(w) == 1), None)
            assert unit is not None, (self.bands, relators, alive)
            assert unit in alive
            alive.remove(unit)
            eliminated.append(unit)
            relators = [cyclic_reduce(tuple(x for x in w if abs(x) != unit))
                        for w in relators]
        assert not any(relators)
        assert set(eliminated) == non_tree
        # Every intermediate boundary is a based loop in this same band graph;
        # hence the explicit endpoint normal-generation certificate applies to it.
        return self.word_checks, len(non_tree)


def batched(theta, vertex, switches):
    gap = PlanarGap(theta, vertex)
    kept = [(0, tuple(theta))]
    word_checks = chord_kills = raising = 0
    for index, (a, b) in enumerate(switches):
        if gap.raising(a, b):
            w, k = gap.finish()
            word_checks += w
            chord_kills += k
            kept.append((index, tuple(gap.theta)))
            gap = PlanarGap(gap.theta, vertex)
            raising += 1
            assert not gap.raising(a, b)
        gap.step(a, b)
    w, k = gap.finish()
    word_checks += w
    chord_kills += k
    if kept[-1][0] != len(switches):
        kept.append((len(switches), tuple(gap.theta)))
    assert len({i for i, _ in kept}) == len(kept)
    assert len(kept) == raising + (2 if switches else 1)
    return kept, word_checks, chord_kills


def walk_tests(depth, random_cases):
    # Exhaustive switch words on the three-edge dipole, including repeated cuts
    # and switches that split, rejoin, and revisit previously created boundaries.
    ports = graph_ports(2, [(0, 1)] * 3)
    vertex = [h % 2 for h in range(6)]
    choices = [ab for pp in ports for ab in combinations(pp, 2)]
    initial = theta_of(list(range(6)))
    cases = checks = kills = 0
    for length in range(depth + 1):
        for switches in product(choices, repeat=length):
            _, w, k = batched(initial, vertex, switches)
            cases += 1
            checks += w
            kills += k
    rng = Random(8129)
    graphs = [(4, [(i, j) for i in range(4) for j in range(i + 1, 4)]),
              (6, [(i, j) for i in range(3) for j in range(3, 6)]),
              (5, [(0, i) for i in range(1, 5)]),
              (3, [(0, 1), (0, 1), (1, 2), (1, 2), (2, 0)])]
    for i in range(random_cases):
        n, edges = graphs[i % len(graphs)]
        pp = graph_ports(n, edges)
        vertex = [v for edge in edges for v in edge]
        omega = list(range(2 * len(edges)))
        for p in pp:
            targets = list(p)
            rng.shuffle(targets)
            for a, b in zip(p, targets):
                omega[a] = b
        choices = [ab for p in pp for ab in combinations(p, 2)]
        switches = [rng.choice(choices) for _ in range(rng.randrange(1, 41))]
        _, w, k = batched(theta_of(omega), vertex, switches)
        cases += 1
        checks += w
        kills += k
    return cases, checks, kills


def dipole_tests(max_d):
    """All indexed registrations; no claim of an unmarked sphere count."""
    tested, bank_profile = 0, {}
    for d in range(1, max_d + 1):
        counts = set()
        for pi in permutations(range(d)):
            pii = inverse(pi)
            omega = list(range(2 * d))
            for i in range(d):
                omega[2 * i] = 2 * ((i + 1) % d)
            initial = theta_of(omega)
            vertex = [h % 2 for h in range(2 * d)]
            switches, probes = [], []
            for j in range(d - 1):
                pair = (2 * pii[j] + 1, 2 * pii[j + 1] + 1)
                if probes:
                    switches.append(probes[-1])
                switches.append(pair)
                probes.append(pair)
                row = list(omega)
                row[pair[0]], row[pair[1]] = row[pair[1]], row[pair[0]]
                nonempty = [cyclic_reduce(w) for w in face_words(theta_of(row))
                            if cyclic_reduce(w)]
                expected = (pii[j] + 1, -(pii[j + 1] + 1))
                assert len(nonempty) == 2
                canon = lambda w: min(w[i:] + w[:i] for i in range(len(w)))
                assert sorted(map(canon, nonempty)) == sorted((canon(expected), canon(invert_word(expected))))
            kept, _, _ = batched(initial, vertex, switches)
            assert len(kept) == d
            counts.add(len(kept))
            # Each retained nontrivial bank supplies one equality; these are the
            # edges of the fixed B-path pulled back by pi, hence leave F_1.
            relations = UnionFind(d)
            for _, theta in kept:
                for word in face_words(theta):
                    word = cyclic_reduce(word)
                    if word:
                        assert len(word) == 2 and word[0] * word[1] < 0
                        relations.join(abs(word[0]) - 1, abs(word[1]) - 1)
            assert len({relations.root(i) for i in range(d)}) == 1
            # The rooted B-path and rooted A-cycle recover the indexed pi.
            recovered = [pii[0]]
            for pair in probes:
                ends = [h // 2 for h in pair]
                assert recovered[-1] in ends
                recovered.append(next(v for v in ends if v != recovered[-1]))
            assert inverse(recovered) == list(pi)
            tested += 1
        bank_profile[d] = sorted(counts)
    return tested, bank_profile


def matchings(items):
    if not items:
        yield ()
        return
    a, *rest = items
    for j, b in enumerate(rest):
        for tail in matchings(rest[:j] + rest[j + 1:]):
            yield ((a, b),) + tail


def complementary_scheme(pairs):
    """Formal one-rim certificate, with both orders of each interleaved pair."""
    s = len(pairs)
    if not s:
        return 0, 1, 0
    theta = list(range(1, 2 * s)) + [0]
    # All feet lie on one abstract vertex disk.  This fixture certifies the
    # ribbon/word argument; it does not claim a separate loopless graph host.
    left, right = PlanarGap(theta, [0] * (2 * s)), PlanarGap(theta, [0] * (2 * s))
    names = {tuple(sorted(pair)): i + 1 for i, pair in enumerate(pairs)}
    remaining, killed, retained, handles = list(pairs), set(), [], 0

    def global_words(gap):
        rename = {i + 1: names[tuple(sorted(feet))] for i, feet in enumerate(gap.feet)}
        return [tuple(rename[abs(x)] * (1 if x > 0 else -1) for x in w)
                for w in gap.history[-1]]

    def interleaved(a, b):
        rim = cycles(left.theta)
        assert len(rim) == 1
        pos = {x: i for i, x in enumerate(rim[0])}
        lo, hi = sorted((pos[a[0]], pos[a[1]]))
        return (lo < pos[b[0]] < hi) != (lo < pos[b[1]] < hi)

    # Boundary classes form the radical of the mod-two intersection form.
    # On the original rim this form is exactly the alternation matrix.
    pivots = {}
    for a in pairs:
        mask = sum(1 << i for i, b in enumerate(pairs) if interleaved(a, b))
        while mask and mask.bit_length() in pivots:
            mask ^= pivots[mask.bit_length()]
        if mask:
            pivots[mask.bit_length()] = mask

    while True:
        crossing = next(((a, b) for i, a in enumerate(remaining)
                         for b in remaining[i + 1:] if interleaved(a, b)), None)
        if crossing is None:
            break
        a, b = crossing
        assert not left.raising(*a) and not right.raising(*b)
        left.step(*a, allow_genus=True)
        right.step(*b, allow_genus=True)
        for gap, pair in ((left, a), (right, b)):
            words = global_words(gap)
            retained.append(words)
            reduced = [cyclic_reduce(tuple(x for x in w if abs(x) not in killed))
                       for w in words]
            name = names[tuple(sorted(pair))]
            assert {w for w in reduced if w} == {(name,), (-name,)}
        assert left.raising(*b) and right.raising(*a)
        left.step(*b, allow_genus=True)
        right.step(*a, allow_genus=True)
        assert left.theta == right.theta and len(cycles(left.theta)) == 1
        killed.update((names[tuple(sorted(a))], names[tuple(sorted(b))]))
        remaining.remove(a)
        remaining.remove(b)
        handles += 1
    for pair in remaining:
        assert not left.raising(*pair) and not right.raising(*pair)
        left.step(*pair, allow_genus=True)
        right.step(*pair, allow_genus=True)
    assert left.theta == right.theta
    final = global_words(left)
    retained.append(final)
    assert len(retained) == 2 * handles + 1
    assert len(pivots) == 2 * handles == 1 + s - len(cycles(left.theta))
    # The remaining bands are noncrossing on the common rim.  Their final
    # boundary words kill them by the same literal dual-tree leaf elimination.
    alive = set(range(1, s + 1)) - killed
    relators = [cyclic_reduce(tuple(x for x in w if abs(x) in alive)) for w in final]
    while alive:
        unit = next((abs(w[0]) for w in relators if len(w) == 1), None)
        assert unit is not None and unit in alive
        alive.remove(unit)
        relators = [cyclic_reduce(tuple(x for x in w if abs(x) != unit)) for w in relators]
    assert not any(relators)
    return handles, len(retained), left.word_checks + right.word_checks


def complementary_tests():
    cases = words = 0
    profiles = {}
    for s in range(6):
        by_genus = {}
        for pairs in matchings(list(range(2 * s))):
            genus, banks, w = complementary_scheme(pairs)
            assert banks == 2 * genus + 1
            by_genus[genus] = by_genus.get(genus, 0) + 1
            cases += 1
            words += w
        profiles[s] = by_genus
    assert profiles[2] == {0: 2, 1: 1}
    rng = Random(7301)
    for s in range(6, 13):
        for _ in range(12):
            feet = list(range(2 * s))
            rng.shuffle(feet)
            pairs = tuple(tuple(sorted(feet[i:i + 2])) for i in range(0, 2 * s, 2))
            _, _, w = complementary_scheme(pairs)
            cases += 1
            words += w
    return cases, words, profiles


def verify_registered_dipoles(maximum):
    """Compile two physical row schedules on every pair of rooted lists tested."""
    profiles = {}
    for size in range(1, maximum + 1):
        by_genus = {}
        for registration in permutations(range(size)):
            # Edges have permanent names. Shore 0 indexes their order directly,
            # while registration[i] is edge i's index at shore 1.
            rotations = (tuple(2 * i for i in range(size)),
                         tuple(2 * i + 1 for i in inverse(registration)))
            arcs = {h for rotation in rotations for h in rotation[1:]}

            def row(cut):
                perm = list(range(2 * size))
                for rotation in rotations:
                    remaining = [h for h in rotation if h not in cut]
                    for a, b in zip(remaining, remaining[1:] + remaining[:1]):
                        perm[a] = b
                return perm

            @lru_cache(maxsize=None)
            def cached_rims(cut):
                return len(cycles(theta_of(row(cut))))

            def rims(cut):
                return cached_rims(frozenset(cut))

            cut = set()
            genus = (size - rims(cut)) // 2
            assert 2 * genus == size - rims(cut)
            while rims(cut) > 1:
                bridge = next(a for a in sorted(arcs - cut)
                              if rims(cut | {a}) == rims(cut) - 1)
                cut.add(bridge)
            left, right = [], []
            installed_handles = 0
            while True:
                group_p, group_q = set(), set()
                while True:
                    unused = sorted(arcs - cut - group_p - group_q)
                    # Grow a simultaneous batch by one handle when its two
                    # halves separately stay planar and their union has one rim.
                    extension = next((
                        (a, b) for a, b in permutations(unused, 2)
                        if rims(cut | group_p | {a}) == len(group_p) + 2
                        and rims(cut | group_q | {b}) == len(group_q) + 2
                        and rims(cut | group_p | group_q | {a, b}) == 1
                    ), None)
                    if extension is None:
                        break
                    a, b = extension
                    group_p.add(a)
                    group_q.add(b)
                if not group_p:
                    break
                left.append(row(cut | group_p))
                right.append(row(cut | group_q))
                cut.update(group_p, group_q)
                installed_handles += len(group_p)
            assert installed_handles == genus
            assert len(left) == len(right) <= genus
            assert rims(arcs) == 1 + len(arcs - cut)
            full = row(set())
            schedule = list(reversed(left)) + [full] + right
            identity = row(arcs)

            for ports in rotations:
                variation = 0
                previous = identity
                for current in schedule + [identity]:
                    prev_inverse = inverse(previous)
                    local_index = {h: i for i, h in enumerate(ports)}
                    relative = [local_index[prev_inverse[current[h]]] for h in ports]
                    variation += size - len(cycles(relative))
                    previous = current
                assert variation == 2 * (size - 1)

            # Collapse the first dipole edge and eliminate rows containing an
            # edge just once. The remaining group is computed by exact free
            # substitutions, independently of the surface/band bookkeeping.
            relators = [cyclic_reduce(tuple(x for x in w if abs(x) != 1))
                        for bank in schedule for w in face_words(theta_of(bank))]
            assert eliminate_single_occurrences(relators, range(2, size + 1)), registration
            # The marked middle row plus the edge involution decodes both list
            # orders from their starting darts, independently of the cut sets.
            shore_order = {}
            h = rotations[1][0]
            for index in range(size):
                shore_order[h ^ 1] = index
                h = full[h]
            h, decoded = rotations[0][0], []
            for _ in range(size):
                decoded.append(shore_order[h])
                h = full[h]
            assert decoded == list(registration)
            key = (genus, len(left))
            by_genus[key] = by_genus.get(key, 0) + 1
            cached_rims.cache_clear()
        profiles[size] = by_genus
    return profiles


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--depth", type=int, default=4, choices=range(6))
    parser.add_argument("--random-cases", type=int, default=120)
    parser.add_argument("--dipole-max", type=int, default=5, choices=range(1, 7))
    args = parser.parse_args()
    cases, words, kills = walk_tests(args.depth, args.random_cases)
    dipoles, profile = dipole_tests(args.dipole_max)
    complementary, complementary_words, genus_profile = complementary_tests()
    compiled = verify_registered_dipoles(args.dipole_max)
    print(f"PASS switch histories={cases}; exact face-word identities={words}; "
          f"band generators eliminated={kills}")
    print(f"Indexed factorial dipoles={dipoles}; retained-bank counts={profile}")
    print(f"Complementary one-rim schemes={complementary}; "
          f"exact word identities={complementary_words}; genus profiles={genus_profile}")
    print(f"Compiled dipole charts and signed Tietze reductions by size, (genus, batches)={compiled}")
    print("Planar-gap normal generation certified by signed band words and dual-tree peeling. "
          "No tetrahedron, sphere-recognition, or unmarked counting claim.")


if __name__ == "__main__":
    main()
