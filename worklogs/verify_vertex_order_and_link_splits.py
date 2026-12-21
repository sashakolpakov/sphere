"""Check both lower-link sweeps and reverse cycle tests on flag actions.

PYTHONPATH=/tmp/tetra-regina-runtime python3 -B worklogs/verify_vertex_order_and_link_splits.py
"""

from collections import Counter, defaultdict
from itertools import combinations
from random import Random

from verify_residue_complements import cycles, mul
from verify_split_vertex_angles import components, count, flag_matchings, rank, regina
from verify_three_active_roles import ids


def forest(vertices, links):
    remaining = []
    for i, j in links:
        part = components(vertices, remaining)
        if part[i] != part[j]:
            remaining.append((i, j))
    return remaining


class Action:
    def __init__(self, tri):
        p0, p1, p2 = flag_matchings(tri)
        sigma, B = mul(p1, p2), mul(p2, p0)
        x, e, t, f = ids(sigma, B), ids(p1, p2), ids(p0, p1), ids(p0, p2)
        self.vertices, self.edges, self.packets, self.faces = map(set, (x, e, t, f))
        self.n = len(self.packets)
        self.ends = set(zip(x, e, strict=True))
        self.angles = {}
        self.across = {}
        self.at = defaultdict(dict)
        self.local = defaultdict(list)
        self.side = defaultdict(set)
        for i, j in cycles(B):
            assert x[i] == x[j] and f[i] == f[j] and e[i] != e[j]
            self.angles[i] = x[i], e[i], e[j]
            self.across[i] = t[i], t[j]
            self.at[f[i]][x[i]] = i
            for u in (t[i], t[j]):
                self.local[u].append(i)
                self.side[u].add(f[i])
        self.edge_ends = {
            a: tuple(z for z, b in self.ends if a == b) for a in self.edges
        }
        assert all(len(ab) == 2 for ab in self.edge_ends.values())
        self.simple = len(set(map(frozenset, self.edge_ends.values()))) == len(
            self.edges
        )
        self.fedge = {
            g: {a for i in self.at[g].values() for a in self.angles[i][1:]}
            for g in self.faces
        }
        self.incident = {
            g: self.across[next(iter(self.at[g].values()))] for g in self.faces
        }
        self.face_of = {i: g for g, at in self.at.items() for i in at.values()}
        self.local_edges = {
            u: sorted({a for g in self.side[u] for a in self.fedge[g]})
            for u in self.packets
        }
        self.bit = {a: 1 << j for j, a in enumerate(sorted(self.edges))}
        self.boundary = {
            g: sum(self.bit[a] for a in es) for g, es in self.fedge.items()
        }
        assert rank(self.boundary.values()) == self.n + 1
        assert len(self.edges) == len(self.vertices) + self.n
        assert all(len(es) == 6 for es in self.local_edges.values())
        assert all(len(gs) == 4 for gs in self.side.values())

    def germs(self, i):
        x, a, b = self.angles[i]
        return (x, a), (x, b)

    def closure(self, seeds):
        known = set(seeds)
        while True:
            classes = components(self.ends, [self.germs(i) for i in known])
            local = {
                u: components(
                    self.local_edges[u],
                    [self.angles[i][1:] for i in self.local[u] if i in known],
                )
                for u in self.packets
            }
            new = set()
            for i, (x, a, b) in self.angles.items():
                if classes[x, a] == classes[x, b] or any(
                    local[u][a] == local[u][b] for u in self.across[i]
                ):
                    new.add(i)
            assert known <= new
            if known == new:
                break
            known = new
        assert len(known) == len(self.angles)

    def sweep(self, order, stats):
        pos = {x: i for i, x in enumerate(order)}
        maxima = defaultdict(dict)
        lower = defaultdict(set)
        for g, at in self.at.items():
            x = max(at, key=pos.get)
            maxima[x][g] = at[x]
        for a, ends in self.edge_ends.items():
            lower[max(ends, key=pos.get)].add(a)
        old = []
        earlier = set()
        seed = set()
        first = set()
        second = set()
        mixed = set()
        basic = refined = charge = 1 - len(order)
        total_c = total_h = 0
        for x in order:
            at = maxima[x]
            old_part = components(earlier, old)
            ends = earlier | {(y, a) for a in lower[x] for y in self.edge_ends[a]}
            pairs = {g: self.angles[i][1:] for g, i in at.items()}
            touched = {a for ab in pairs.values() for a in ab}
            isolated = len(lower[x] - touched)
            cx = count(components(lower[x], pairs.values()))
            for ab in forest(lower[x], pairs.values()):
                g = next(g for g, pair in pairs.items() if pair == ab)
                seed.add(at[g])
            split = {}
            for g, ab in pairs.items():
                (c,) = self.fedge[g] - set(ab)
                parts = []
                for a in ab:
                    (y,) = set(self.edge_ends[a]) - {x}
                    parts.append((a, old_part[y, c]))
                split[g] = tuple(parts)
            nodes = {u for uv in split.values() for u in uv}
            piece = components(nodes, split.values())
            choice = {}
            for g, (u, _) in split.items():
                y = next(y for y in self.at[g] if y != x)
                choice[piece[u]] = self.at[g][y]
            hx = len(choice)
            first.update(choice.values())

            # Sweep the unsplit components independently of the first construction.
            active = old + [self.germs(i) for i in at.values()]
            cost = set()
            unused = set(at)
            while unused:
                reached = set()
                while True:
                    g = next(
                        (
                            g
                            for g in unused
                            if not reached or reached.intersection(pairs[g])
                        ),
                        None,
                    )
                    if g is None:
                        break
                    unused.remove(g)
                    u = (
                        next(iter(reached.intersection(pairs[g])))
                        if reached
                        else pairs[g][0]
                    )
                    (y,) = set(self.edge_ends[u]) - {x}
                    j = self.at[g][y]
                    v, w = self.germs(j)
                    current = components(ends, active)
                    if current[v] != current[w]:
                        cost.add(j)
                    active.extend(self.germs(i) for i in self.at[g].values())
                    reached.update(pairs[g])
            second.update(cost)
            mx = len(nodes) - len(touched)
            actual = count(old_part) + cx + isolated - count(components(ends, active))
            assert 0 <= actual <= mx
            assert not self.simple or actual == mx
            assert len(cost) <= cx - isolated + actual
            if hx <= cx - isolated + actual:
                mixed.update(choice.values())
            else:
                mixed.update(cost)
            basic += cx
            saving = cx - isolated + mx - hx
            assert saving >= 0
            refined += cx - saving
            charge += cx - max(0, saving - mx + actual)
            total_c += cx
            total_h += hx
            old = active
            earlier = ends
        assert len(seed) == len(self.edges) - total_c
        assert len(seed | first) - len(self.edges) + 1 == 1 + total_h - total_c
        assert not self.simple or refined == charge == 1 + total_h - total_c
        for extra, bound in (
            (first, 1 + total_h - total_c),
            (second, basic),
            (mixed, charge),
        ):
            assert 0 <= len(seed | extra) - len(self.edges) + 1 <= bound
            self.closure(seed | extra)
        assert charge <= basic
        stats["orders"] += 1
        stats["strict savings"] += int(charge < basic)

    def spaces(self, state, stats):
        spans = {}
        live = set()
        end_at = {}
        for t, es in self.local_edges.items():
            rows = []
            for size in (3, 4):
                for subset in combinations(es, size):
                    odd = set()
                    for e in subset:
                        for x in self.edge_ends[e]:
                            odd.symmetric_difference_update({state[x, e]})
                    if not odd:
                        rows.append(sum(self.bit[e] for e in subset))
            spans[t] = rows
            side = self.side[t]
            live.update(g for g in side if self.boundary[g] in rows)
            if len(rows) == 1 and rows[0].bit_count() == 4:
                stats["square smoothings"] += 1
                a, b = next(
                    (a, b)
                    for a, b in combinations(side, 2)
                    if self.boundary[a] ^ self.boundary[b] == rows[0]
                )
                for g in side:
                    end_at[t, g] = t, int(g in (a, b))
            else:
                assert rank(rows) == rank(self.boundary[g] for g in side if g in live)
                for g in side:
                    end_at[t, g] = t, 0
        for g, (s, t) in self.incident.items():
            assert (
                (g in live)
                == (self.boundary[g] in spans[s])
                == (self.boundary[g] in spans[t])
            )
        q_nodes = set(end_at.values())
        q_edges = [
            (end_at[s, g], end_at[t, g])
            for g, (s, t) in self.incident.items()
            if g not in live
        ]
        dual = len(q_edges) - len(q_nodes) + count(components(q_nodes, q_edges))
        dim = rank(r for rows in spans.values() for r in rows)
        assert dim + dual == self.n + 1
        return spans, live, dim

    def staged(self, requests):
        marks = set()
        done = set()
        scores = []
        for t, edges in requests:
            prior = components(self.ends, [self.germs(i) for i in done])
            angles = [
                i for i in self.local[t] if all(e in edges for e in self.angles[i][1:])
            ]
            arc = {i: self.angles[i][1:] for i in angles}
            current = [
                arc[i] for i in angles if len({prior[g] for g in self.germs(i)}) == 1
            ]
            vertices = {x for e in edges for x in self.edge_ends[e]}
            parts = {prior[x, e] for e in edges for x in self.edge_ends[e]}
            k = count(components(edges, current))
            scores.append(len(parts) - len(vertices) - k + 1)
            for i in angles:
                a, b = arc[i]
                comp = components(edges, current)
                if comp[a] != comp[b]:
                    current.append((a, b))
                    marks.add(i)
                done.add(i)
            assert count(components(edges, current)) == 1
        for i in self.angles:
            if i not in done:
                done.add(i)
                state = components(self.ends, [self.germs(j) for j in done if j != i])
                a, b = self.germs(i)
                if state[a] != state[b]:
                    marks.add(i)
        assert len(self.ends) - count(
            components(self.ends, [self.germs(i) for i in marks])
        ) == len(marks)
        assert len(marks) - len(self.edges) + 1 == self.n + 1 - sum(scores)
        self.closure(marks)
        return scores

    def face_order(self, rng, stats):
        faces = sorted(self.faces)
        rng.shuffle(faces)
        steps = [(self.incident[g][0], self.fedge[g]) for g in faces]
        scores = self.staged(steps)
        later = defaultdict(list)
        seeds = []
        for g, val in reversed(list(zip(faces, scores, strict=True))):
            a, b = self.incident[g]
            free = False
            for x in self.at[g]:
                connected = components(self.packets, later[x])
                free |= connected[a] == connected[b]
                later[x].append((a, b))
            assert free == bool(val)
            if not free:
                seeds.append(self.incident[g])
        assert count(components(self.packets, seeds)) == 1
        assert len(seeds) + 1 - self.n == self.n + 1 - sum(scores)
        steps += list(self.local_edges.items())
        rng.shuffle(steps)
        self.staged(steps)
        stats["stage orders"] += 2

    def reverse(self, rng, stats):
        state = {u: u[0] for u in self.ends}
        spans, live, dim = self.spaces(state, stats)
        witnesses = []
        while dim:
            packet = rng.choice([u for u, rows in spans.items() if rows])
            cycle = rng.choice(spans[packet])
            witnesses.append(
                (packet, {e for e in self.local_edges[packet] if self.bit[e] & cycle})
            )
            chosen = rng.choice(
                [
                    i
                    for i in self.local[packet]
                    if all(cycle & self.bit[e] for e in self.angles[i][1:])
                ]
            )
            a, b = self.germs(chosen)
            assert state[a] == state[b]
            part = {u for u in state if state[u] == state[a]}
            internal = [
                self.germs(i) for i in self.angles if set(self.germs(i)) <= part
            ]
            rng.shuffle(internal)
            tree = forest(part, [(a, b), *internal])
            assert len(tree) == len(part) - 1
            pieces = components(part, tree[1:])
            assert count(pieces) == 2
            # Fresh class names do not depend on the original vertex numbers.
            state.update({u: ("part", pieces[u]) for u in part})
            new, left, d = self.spaces(state, stats)
            broken = {t for t in spans if set(spans[t]) - set(new[t])}
            assert packet in broken and cycle not in new[packet]
            adjacency = [self.incident[g] for g in live - left]
            if count(components(broken, adjacency)) == 1:
                assert dim - d == 1
                stats["connected loss"] += 1
            assert d < dim
            stats["splits"] += 1
            spans, live, dim = new, left, d
        marks = {i for i in self.angles if len({state[g] for g in self.germs(i)}) == 1}
        assert count(components(self.ends, [self.germs(i) for i in marks])) == count(
            state
        )
        assert count(components(self.edges, [self.angles[i][1:] for i in marks])) == 1
        self.closure(marks)
        assert self.staged(reversed(witnesses)) == [1] * len(witnesses)
        stats["terminal cost positive"] += int(len(self.edges) + 1 > count(state))


def main():
    rng = Random(95220)
    stats = Counter()
    coarse = regina.Example3.threeSphere()
    coarse.subdivide()
    for tri in (regina.Example3.sphere(), regina.Example3.simplicialSphere(), coarse):
        action = Action(tri)
        for _ in range(8):
            order = sorted(action.vertices)
            rng.shuffle(order)
            action.sweep(order, stats)
        for _ in range(3):
            action.reverse(rng, stats)
            action.face_order(rng, stats)
    assert stats["square smoothings"] and stats["strict savings"]
    print(dict(stats))


if __name__ == "__main__":
    main()
