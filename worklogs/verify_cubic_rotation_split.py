"""Exact port checks for cubic replacements on one fixed rotation.

Run python3 -B worklogs/verify_cubic_rotation_split.py. No packages.
"""

from collections import Counter, defaultdict
from random import Random


def components(*perms):
    unseen = set(perms[0])
    count = 0
    while unseen:
        count += 1
        orbit = [unseen.pop()]
        for i in orbit:
            for a in perms:
                j = a[i]
                if j in unseen:
                    orbit.append(j)
                    unseen.remove(j)
    return count


def chart(words, cycles):
    """A turn records its letter, its local role and its exit shore."""
    t, v, rot, heads = {}, {}, {}, set()
    for word in words:
        assert len(word) == 3
        exits, entries = [], []
        for name, role, exit_side in word:
            x, y = (name, exit_side, role), (name, 1 - exit_side, role)
            assert x not in t and y not in t
            t[x], t[y] = y, x
            exits.append(x)
            entries.append(y)
            heads.add(y)
        for x, y in zip(exits, entries[1:] + entries[:1]):
            v[x], v[y] = y, x
    for name, order in cycles.items():
        for i, role in enumerate(order):
            rot[name, 1, role] = (name, 1, order[(i + 1) % len(order)])
            rot[name, 0, role] = (name, 0, order[i - 1])
    assert rot.keys() == v.keys() == t.keys()
    for x in rot:
        assert t[rot[t[rot[x]]]] == x
        assert (x in heads) != (t[x] in heads)
        assert (x in heads) != (v[x] in heads)
        assert t[v[x]] != x and t[v[t[v[t[v[x]]]]]] == x
    o = components(rot, v)
    faces = components({x: rot[v[x]] for x in v})
    twice = 2 * o + len(v) // 2 - components(rot) - faces
    assert twice >= 0 and twice % 2 == 0
    return v, t, (o, twice // 2)


def transmissions(v, prune):
    """Each arc is indexed by its outgoing port. Its destination is v[port]."""
    keep = {p for p in v if p[2] and v[p][2] == 0}
    while prune:
        graph = defaultdict(list)
        for p in sorted(keep):
            graph[p[0]].append(p)
        while any(graph.values()):
            sinks = {v[p][0] for p in keep if not graph[v[p][0]]}
            changed = False
            for x in list(graph):
                filtered = [p for p in graph[x] if v[p][0] not in sinks]
                changed |= len(filtered) != len(graph[x])
                graph[x] = filtered
            if not changed:
                break
        if not any(graph.values()):
            break
        x = next(i for i in graph if graph[i])
        row, first = [], {}
        while x not in first:
            first[x] = len(row)
            p = graph[x][0]
            row.append(p)
            x = v[p][0]
        keep.difference_update(row[first[x]:])
    return keep


def triangulate(sides, demands):
    """Return triples of oriented sides and the corner owning each diagonal."""
    n = len(sides)
    todo = set(demands)
    assert n == len(todo) + 3
    corners = list(range(n))
    triangles, owners = [], {}
    while todo:
        i = next(i for i in range(len(corners))
                 if corners[i] not in todo and corners[i - 1] in todo)
        a, b, c = corners[i - 1], corners[i], corners[(i + 1) % len(corners)]
        triangles.append((a, b, c))
        owners[frozenset((a, c))] = demands[a]
        todo.remove(a)
        corners.pop(i)
    triangles.append(tuple(corners))
    triples, left, right, boundary = [], {}, {}, {}
    for index, triple in enumerate(triangles):
        roles = []
        for a, b in zip(triple, triple[1:] + triple[:1]):
            if (a + 1) % n == b:
                role = sides[a]
                boundary[role] = index
            else:
                p = owners[frozenset((a, b))]
                role = ("split", p)
                # From the assigned corner the side starts at the left copy.
                (left if sides[a] == ("old", p[2]) else right)[p] = index
            roles.append(role)
        triples.append(roles)
    assert set(left) == set(right) == set(demands.values())
    return triples, left, right, boundary


def freely_trivial(word):
    stack = []
    for letter in word:
        if stack and stack[-1] == -letter:
            stack.pop()
        else:
            stack.append(letter)
    return not stack


def visible_links(v, edges, diagonal, keep):
    """Build the enlarged link involution without any pairings of old stars.

    edges[x,s,role] gives the copy at the marked boundary side. diagonal
    lists the two local copy ends of each marked diagonal, with its role
    and the source port. Each old star (x,s) is opaque. In particular
    this routine never looks up its partner.
    """
    new = {}

    def link(x, y):
        assert x != y and x not in new and y not in new
        new[x], new[y] = y, x

    def native(dart):
        x, s, i = dart
        return edges[x, s, ("old", i)]

    for x, y in v.items():
        if native(x) not in new:
            link(native(x), native(y))
    for (x, s, role), point in edges.items():
        if role[0] == "slot" and role[1] != s:
            loop = ("loop", x, s, role)
            link(point, loop + ("b",))
            link(loop + ("c",), loop + ("d",))
    for left, right, port in diagonal:
        if port not in keep:
            link(left, right)
            continue
        x, s, i = port
        y, h, j = v[port]
        assert j == 0
        dest = edges[y, h, ("slot", h)]
        a0, a1, b0 = ((tag, x, s, i) for tag in ("a0", "a1", "b0"))
        link(left, a0 + ("a",))
        link(a1 + ("a",), right)
        link(dest, a0 + ("b",))
        link(a0 + ("c",), b0 + ("d",))
        for role in ("b", "c"):
            link(a1 + (role,), b0 + (role,))
    return new


def split(words, prune):
    old = defaultdict(set)
    for word in words:
        assert sum(i == 0 for x, i, s in word) == 1
        for x, i, s in word:
            old[x].add(i)
    sizes = {x: len(indices) for x, indices in old.items()}
    assert len(sizes) == len(words)
    assert all(old[x] == set(range(k)) for x, k in sizes.items())
    v, t, initial = chart(words, {x: list(range(k)) for x, k in sizes.items()})
    keep = transmissions(v, prune)
    new_words, cycles, names, projected = [], {}, {}, {}
    edges, diagonal, boundary, left, right = {}, [], {}, {}, {}
    old_ordinal = {x: i + 1 for i, x in enumerate(old)}

    def copy(x, i):
        return "X", x, i

    for x, k in sizes.items():
        before, after = [], []
        for side in (0, 1):
            sender = v[x, side, 0]
            if sender in keep:
                # If sender and receiver have the same reference orientation,
                # use the gap after the selected port in the reference order.
                (after if sender[1] == side else before).append(("slot", side))
        sides = before + [("old", 0)] + after + [("old", i) for i in range(1, k)]
        demands = {sides.index(("old", p[2])): p for p in keep if p[0] == x}
        triples, local_l, local_r, boundary[x] = triangulate(sides, demands)
        left.update(local_l)
        right.update(local_r)
        for i, order in enumerate(triples):
            name = copy(x, i)
            projected[name] = old_ordinal[x]
            cycles[name] = order
            for s in (0, 1):
                names[name, s] = ("X", x, s, i)
                for role in order:
                    if role[0] != "split":
                        edges[x, s, role] = ("X", x, s, i, role)
        for p in local_l:
            for s in (0, 1):
                role = ("split", p[2])
                diagonal.append((("X", x, s, local_l[p], role),
                                 ("X", x, s, local_r[p], role), (x, s, p[2])))

    for word in words:
        new_words.append([(copy(x, boundary[x]["old", i]), ("old", i), s)
                          for x, i, s in word])
    for p in keep:
        x, side, i = p
        z, dest, _ = v[p]
        slot = ("slot", dest)
        y = copy(z, boundary[z][slot])
        a, b = ("a", p), ("b", p)
        start, end = copy(x, left[p]), copy(x, right[p])
        role = ("split", p)
        new_words.extend([
            [(start, role, side), (a, "a", 1), (end, role, 1 - side)],
            [(y, slot, dest), (a, "b", 1), (b, "b", 1)],
            [(a, "c", 1), (b, "c", 1), (b, "d", 0)],
        ])
        projected[a] = 0
        projected[b] = (1 - 2 * dest) * old_ordinal[z]
        cycles[a] = ["a", "c", "b"] if side else ["a", "b", "c"]
        cycles[b] = ["d", "c", "b"] if side else ["d", "b", "c"]
        for s in (0, 1):
            names[a, s] = ("a" + str(s), x, side, i)
        names[b, 0] = ("b0", x, side, i)
        names[b, 1] = ("loop", z, 1 - dest, slot)

    assert len(new_words) == len(cycles) == len(words) + 3 * len(keep)
    assert all(len(cycle) == 3 for cycle in cycles.values())
    for i, word in enumerate(new_words):
        image = [projected[x] * (2 * s - 1) for x, _, s in word if projected[x]]
        if i < len(words):
            assert image == [old_ordinal[x] * (2 * s - 1) for x, _, s in words[i]]
        else:
            assert freely_trivial(image)
    v2, t2, enlarged = chart(new_words, cycles)
    assert initial == enlarged, (initial, enlarged, words, keep)
    for (x, s, i), (y, h, j) in t.items():
        u = copy(x, boundary[x]["old", i])
        z = copy(y, boundary[y]["old", j])
        assert t2[u, s, ("old", i)] == (z, h, ("old", j))

    def local(port):
        u, s, role = port
        if role[0] == "split":
            role = ("split", role[1][2])
        return names[u, s] + (role,)

    decoded = visible_links(v, edges, diagonal, keep)
    assert {local(p): local(q) for p, q in v2.items()} == decoded
    return initial, len(keep)


def main():
    rng = Random(879546)
    stats = Counter()
    for n in (1, 2, 3, 6, 12, 35):
        hub = [[(x, 0, 1), (0, 2 * x + 1, 1), (0, 2 * x + 2, 0)] for x in range(n)]
        for prune in (False, True):
            assert split(hub, prune)[0] == (1, 0)
            stats["plane pin examples"] += 1
        for _ in range(80):
            words = [[(x, 0, rng.randrange(2))] for x in range(n)]
            counter = Counter()
            for row in words:
                for _ in range(2):
                    x = rng.randrange(n)
                    counter[x] += 1
                    row.append((x, counter[x], rng.randrange(2)))
                rng.shuffle(row)
            for prune in (False, True):
                (orbits, charge), size = split(words, prune)
                assert (size < 2 * n) == prune
                stats["random charts"] += 1
                stats["transitive plane random charts"] += orbits == 1 and charge == 0
    for label, count in sorted(stats.items()):
        print(label, count)


if __name__ == "__main__":
    main()
