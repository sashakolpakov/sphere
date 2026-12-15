"""Verify a short free-group edge map on the native partially filled clock."""

from itertools import combinations

import regina

from verify_bulk_permutation_edge_registers import at, between
from verify_material_cap_clock import PERMUTATION, STEPS, write_clock
from verify_two_active_rails_with_named_stations import angular_faces


def inverse(word):
    return tuple(-letter for letter in reversed(word))


def join(left, right):
    letters = list(left)
    for symbol in right:
        if letters and letters[-1] == -symbol:
            letters.pop()
        else:
            letters.append(symbol)
    return tuple(letters)


def edge_key(cell, a, b):
    local_edge = regina.Edge3.edgeNumber[a][b]
    return cell.edge(local_edge).index(), cell.edgeMapping(local_edge)[0] == a


def check_rebasing(tri, q, d, h, target_tips, read):
    """Follow the old edge masks through a nontrivial private-vertex exchange."""
    qd, = between(tri, q, d)

    def panel_word(panel, tip):
        triangle, _ = panel
        emb = triangle.embedding(0)
        cell, p = emb.simplex(), emb.vertices()
        corners = {cell.vertex(p[j]).index(): p[j] for j in range(3)}
        return read(cell, corners[tip], corners[d])

    for tip in sorted(target_tips - {h}):
        for private in angular_faces(qd, tip):
            for main in angular_faces(qd, h):
                path = join(panel_word(private, tip), inverse(panel_word(main, h)))
                if len(path) != 2:
                    continue
                trial = regina.Triangulation3(tri)
                old_size = tri.size()
                assert trial.zeroTwoMove(trial.triangle(private[0].index()), private[1],
                                         trial.triangle(main[0].index()), main[1])
                new = trial.tetrahedron(old_size)
                ends = [j for j in range(4) if new.vertex(j).index() in {h, tip}]
                bridge = new.edge(*ends)
                if not trial.collapseEdge(bridge):
                    continue
                assert trial.size() == old_size and trial.isValid()
                new_q, new_d = at(trial, (0, 0)), at(trial, (0, 3))
                assert len(between(trial, new_q, new_d)) == 2
                assert trial.vertex(new_q).linkEulerChar() == tri.vertex(q).linkEulerChar()
                rebased = {}
                for cell in tri.tetrahedra():
                    final = trial.tetrahedron(cell.index())
                    regular = [j for j in range(4) if cell.vertex(j).index() != q]
                    for a, b in combinations(regular, 2):
                        word = read(cell, a, b)
                        if cell.vertex(a).index() == tip:
                            word = join(inverse(path), word)
                        if cell.vertex(b).index() == tip:
                            word = join(word, path)
                        edge, forward = edge_key(final, a, b)
                        directed = word if forward else inverse(word)
                        assert rebased.setdefault(edge, directed) == directed
                return len(path), max(map(len, rebased.values()))
    raise AssertionError("no nontrivial admissible exchange")


def verify(permutation, steps):
    n = len(permutation)
    assert n == 2 * len(steps)
    tri, centres = write_clock(permutation, steps)
    q, d = at(tri, (0, 0)), at(tri, (0, 3))
    old_size = 8 * n
    inverse_order = {target: source for source, target in enumerate(permutation)}
    new_blocks = {}
    for i, (start, _) in enumerate(centres):
        end = centres[i + 1][0] if i + 1 < len(centres) else tri.size()
        new_blocks.update(dict.fromkeys(range(start, end), i))

    def letter(group):
        return (group,) if group else ()

    words = {}
    for t in range(tri.size()):
        cell = tri.tetrahedron(t)
        if t < old_size:
            station = t % n
            other = (station + 1) % n
            if t < 4 * n:
                paths = [(), letter(other // 2), (), letter(station // 2)]
            else:
                paths = [(), inverse(letter(inverse_order[other] // 2)),
                         (), inverse(letter(inverse_order[station] // 2))]
        else:
            group = new_blocks[t]
            paths = [letter(group) if cell.vertex(i).index() == d else () for i in range(4)]
        regular = [j for j in range(4) if cell.vertex(j).index() != q]
        assert len(regular) >= 3
        for a, b in combinations(regular, 2):
            edge, forward = edge_key(cell, a, b)
            word = join(inverse(paths[a]), paths[b])
            directed = word if forward else inverse(word)
            assert words.setdefault(edge, directed) == directed

    def read(cell, a, b):
        edge, forward = edge_key(cell, a, b)
        return words[edge] if forward else inverse(words[edge])

    h = at(tri, (n + 1, 0))
    for i in range(n // 2):
        data = tri.tetrahedron(n + 2 * i + 1)
        assert data.vertex(0).index() == h and data.vertex(3).index() == d
        assert read(data, 0, 3) == letter(i)

    total = 0
    for t in range(tri.size()):
        cell = tri.tetrahedron(t)
        for a, b, c in combinations(range(4), 3):
            if any(cell.vertex(i).index() == q for i in (a, b, c)):
                continue
            assert join(join(read(cell, a, b), read(cell, b, c)), read(cell, c, a)) == ()
        polar = [j for j in range(4) if cell.vertex(j).index() == q]
        if polar:
            regular = [j for j in range(4) if j != polar[0]]
            total += sum(len(read(cell, a, b)) for a, b in combinations(regular, 2))
    assert max(map(len, words.values())) <= 2
    assert total % 2 == 0
    target_tips = {at(tri, (4 * n + j, 3)) for j in range(n)}
    exchange = check_rebasing(tri, q, d, h, target_tips, read)
    return tri.size(), len(centres) - 1, total // 2, exchange


if __name__ == "__main__":
    size, rank, length, (gauge, longest) = verify(PERMUTATION, STEPS)
    print(f"{size} tetrahedra, rank {rank}, total boundary word length {length}")
    print(f"private-vertex exchange, gauge length {gauge}, maximum edge length {longest}")
