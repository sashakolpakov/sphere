"""Read four numerical slots at each selected attachment in the retired shaved chart."""

from argparse import ArgumentParser
from collections import defaultdict

import verify_four_letter_guard_resets as reset
import verify_retiring_shaved_guard_sites as retirement
import verify_shaved_epoch_disks as shaved
from verify_green_gap_limb_linking import linking_cochain
from verify_mirrored_ear_unlink import q, true_edges
from verify_on_demand_numerical_clock import red_rank
from verify_repeated_radial_splices import bisect_map


def remove_frontier_point(tri, roles, old, frontier, point, held):
    pos = frontier.index(point)
    left, right = frontier[pos - 1], frontier[(pos + 1) % len(frontier)]
    retirement.retire(tri, roles, old, left, point, right, tip_on_frontier=held)
    frontier.remove(point)


def construct(width, seed, paired=False, shave_omitted=False):
    original_sites, jobs = reset.independent_orders(width, seed)
    jobs = [(3 * (j // 2), y) if j % 2 else (x, y) for j, (x, y) in enumerate(jobs)]
    sites = original_sites + 2
    guards = [q(3 * i + d) for i in range(sites) for d in (0, 2)]
    frontier = guards.copy()
    tri, names, _ = reset.ears.chart(sites)
    roles = {key: {v} for key, v in names.items()}
    records = []
    held = None
    for j, (source, target) in enumerate(jobs):
        i = j // 2
        hub = f"archived{j-1}" if j else "H"
        tri, names, record = reset.write(tri, roles, source, target, hub, j)
        records.append(record)
        old = f"archived{j}"
        if j % 2:
            _, _, flank, printed = record
            other_guard = q(target if printed == q(target + 2) else target + 2)
            tip = q(source + 1)
            retirement.flip_face(tri, roles, ("t", "k", tip), (other_guard, printed))
            retirement.flip_face(tri, roles, ("t", "k", printed), (tip, flank))
            if paired and i % 2 and shave_omitted:
                retirement.flip_face(tri, roles, ("t", "k", tip), (q(source), q(source + 2)))
            else:
                frontier.insert(frontier.index(q(source)) + 1, tip)
                held = tip
        else:
            reset.normalise(tri, roles, names, record, hub, j)
            shaved.shave(tri, roles, guards, record)
        shaved.archive(tri, roles, guards, records, j, frontier=frontier, tip_on_frontier=held)

        if j % 2 == 0 and held is not None:
            remove_frontier_point(tri, roles, old, frontier, held, held)
            held = None
        remove_frontier_point(tri, roles, old, frontier, q(source), held)
        if j % 2 and held is not None and not (paired and i % 2 == 0 and i + 1 < width):
            remove_frontier_point(tri, roles, old, frontier, held, held)
            held = None
        for point in (q(source + 2), q(target), q(target + 2)):
            remove_frontier_point(tri, roles, old, frontier, point, held)
    assert held is None and len(frontier) == 4
    anchors = list(range(0, width, 2 if paired else 1))
    degrees = []
    for i in anchors:
        a, b = shaved.guard_materials(tri, roles, [guards[-1], q(3 * i)])
        edge, = true_edges(tri, a, b)
        degrees.append(edge.degree())
        tri, carried, midpoint = bisect_map(tri, edge)
        roles = {key: {carried[v] for v in vs} for key, vs in roles.items()}
        roles[f"anchor{i}"] = {midpoint}
    assert tri.isClosed() and tri.isValid()
    return tri, roles, guards, records, anchors, degrees


def numerical_slots(tri, roles, sites, records):
    axis, = true_edges(tri, reset.one(roles, "v"), reset.one(roles, "u"))
    actual = [em.simplex().vertex(em.vertices()[2]).index() for em in axis.embeddings()]
    # The first midpoint bisects the original numerical wraparound edge.
    word = [q(i) for i in range(3 * sites)] + ["anchor0"]
    for source, _, flank, printed in records:
        word.insert(word.index(flank) + (flank == q(source)), printed)
    assert len(actual) == len(word)
    start, direction = next(
        (s, d) for s in range(len(actual)) for d in (1, -1)
        if all(actual[(s + d * i) % len(word)] in roles[tag] for i, tag in enumerate(word))
    )
    return [actual[(start + direction * word.index(q(3 * i + 1))) % len(word)] for i in range(sites)]


def linking_rank(tri, red, walks):
    """Evaluate the marked blue cycles on the fundamental cycles of the red graph."""
    graph = defaultdict(list)
    red_edges = []
    for edge in tri.edges():
        a, b = shaved.vertices(edge, 1)
        if a in red and b in red:
            red_edges.append((a, b, edge.index()))
            graph[a].append((b, edge.index()))
            graph[b].append((a, edge.index()))
    root = next(iter(red))
    tree_paths, todo = {root: set()}, [root]
    while todo:
        a = todo.pop()
        for b, edge in graph[a]:
            if b not in tree_paths:
                tree_paths[b] = tree_paths[a] ^ {edge}
                todo.append(b)
    assert set(tree_paths) == red
    cycles = [tree_paths[a] ^ tree_paths[b] ^ {edge} for a, b, edge in red_edges]
    pivots = {}
    for walk in walks:
        dual = linking_cochain(tri, walk)
        odd = {e for e, coefficient in dual.items() if int(coefficient) % 2}
        row = sum((len(cycle & odd) % 2) << i for i, cycle in enumerate(cycles))
        while row and row.bit_length() in pivots:
            row ^= pivots[row.bit_length()]
        if row:
            pivots[row.bit_length()] = row
    return len(pivots)


def read(tri, roles, guards, records, anchors, paired, measure_linking=False):
    width = len(records) // 2
    slots = numerical_slots(tri, roles, len(guards) // 2, records)
    tips = {z for z in slots[:4 * width]}
    red = set(shaved.guard_materials(tri, roles, guards)) | roles["H"]
    for j in range(1, len(records), 2):
        red |= roles[f"archived{j}"] | roles[f"centre{j}"]
    assert not tips & red

    # Mark the actual selected blue edges with four fixed colours. The decoder
    # receives their incidence, the flagged axis and its four numerical banks.
    cones, marks, poles = {}, {}, set()
    odd_terminals = set(slots[:width])
    next_pole = {}
    for i in range(width):
        pole = reset.one(roles, f"archived{2*i}")
        poles.add(pole)
        receipts = roles[f"receipt{2*i}"]
        assert len(receipts) == 2
        cones[pole] = set()
        for cone in receipts:
            assert true_edges(tri, pole, cone) and cone not in red and pole not in red
            endpoint, = (v for v in tips if true_edges(tri, cone, v))
            cones[pole].add(endpoint)
        assert len(cones[pole]) == 2
    for i in anchors:
        midpoint = reset.one(roles, f"anchor{i}")
        pole = reset.one(roles, f"archived{2*i}")
        tip = slots[i]
        assert true_edges(tri, pole, midpoint) and true_edges(tri, midpoint, tip)
        assert midpoint not in red
        marks[tip] = pole
        if paired and i + 1 < width:
            following = reset.one(roles, f"archived{2*(i+1)}")
            assert true_edges(tri, tip, following)
            next_pole[tip] = following

    # Following equal materials and the marked edges uses no input row labels.
    def positions(bank, values):
        return [j for j in range(bank * width, (bank + 1) * width) if slots[j] in values]

    assert len(odd_terminals) == width and len(poles) == width
    decoded = []
    for i in range(width):
        odd_target, = positions(2, {slots[i]})
        tip, second = (slots[i-1], True) if paired and i % 2 else (slots[i], False)
        pole = next_pole[tip] if second else marks[tip]
        even_source, = positions(1, cones[pole])
        even_target, = positions(3, cones[pole])
        decoded.append(((3 * even_source, 3 * even_target), (3 * i, 3 * odd_target)))
    assert [job for block in decoded for job in block] == [r[:2] for r in records]
    rank = red_rank(tri, red)
    if measure_linking:
        v = reset.one(roles, "v")

        def step(a, b, edge=None):
            if edge is None:
                edge, = true_edges(tri, a, b)
            return (edge.index(), 1 if edge.vertex(0).index() == a else -1)

        def difference(first, second):
            return first + [(e, -s) for e, s in reversed(second)]

        walks = []
        for i in range(width):
            odd = slots[i]
            s, t = true_edges(tri, v, odd)
            walks.append(difference([step(v, odd, s)], [step(v, odd, t)]))
            second = paired and i % 2
            anchor_index = i - 1 if second else i
            anchor_tip = slots[anchor_index]
            pole = reset.one(roles, f"archived{2*i}")
            reference = [step(v, anchor_tip, true_edges(tri, v, anchor_tip)[0])]
            if second:
                reference.append(step(anchor_tip, pole))
            else:
                midpoint = reset.one(roles, f"anchor{anchor_index}")
                reference.extend([step(anchor_tip, midpoint), step(midpoint, pole)])
            for cone in roles[f"receipt{2*i}"]:
                tip, = (z for z in cones[pole] if true_edges(tri, z, cone))
                arm = [step(v, tip), step(tip, cone), step(cone, pole)]
                walks.append(difference(arm, reference))
        image = linking_rank(tri, red, walks)
        print(f"The {len(walks)} marked cycles have mod-2 linking image of rank {image}.")
    return rank, decoded


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--width", type=int, default=2)
    parser.add_argument("--seed", type=int, default=1)
    parser.add_argument("--paired", action="store_true")
    parser.add_argument("--shave-omitted", action="store_true",
                        help="also remove the source occurrence before resetting at unmarked odd jobs")
    parser.add_argument("--recognise", action="store_true")
    parser.add_argument("--linking", action="store_true", help="measure linking against the full red graph")
    args = parser.parse_args()
    if args.shave_omitted and not args.paired:
        parser.error("--shave-omitted requires --paired")
    tri, roles, guards, records, anchors, degrees = construct(args.width, args.seed, args.paired, args.shave_omitted)
    rank, decoded = read(tri, roles, guards, records, anchors, args.paired, args.linking)
    if args.recognise:
        assert tri.isSphere()
    print(f"Decoded {len(decoded)} four-slot blocks, {len(anchors)} midpoints of degrees {degrees}, "
          f"red mod-2 rank {rank}, {tri.size()} tetrahedra.")
