"""Check event synchronization from three independently named local histories."""

from collections import defaultdict, deque
from random import Random

from verify_independent_comparison_branch import extension
from verify_positive_tree_branch_extension import cycles, dual, inverse, product


def active(chart, mode):
    return dual(*chart) if mode else chart


def apply(chart, mode, source, t, u):
    expanded = extension(*active(chart, mode), source, t, u)
    return dual(*expanded) if mode else expanded


def choose(chart, rng):
    for _ in range(500):
        mode = rng.randrange(2)
        n, rotation, _ = active(chart, mode)
        split = product(rotation, n)
        rotation_rows = [row for row in cycles(rotation) if len(row) > 1]
        if not rotation_rows:
            continue
        a, b = rng.sample(rng.choice(rotation_rows), 2)
        ninv = inverse(n)
        source, t = ninv[a], ninv[b]
        row = next(row for row in cycles(split) if t in row)
        candidates = list(set(row) - {t, source})
        if not candidates:
            continue
        u = rng.choice(candidates)
        new = apply(chart, mode, source, t, u)
        if len(cycles(product(new[2], new[1]))) == 1:
            return (mode, source, t, u), new
    return None


def tiles(chart, move):
    mode, source, t, u = move
    n, _, _ = active(chart, mode)
    a, b, c = n[source], n[t], n[u]
    s, sinv = chart[1], inverse(chart[1])

    def halo(sites):
        return {j for i in sites for j in (i, s[i], sinv[i])}

    ab, cs = halo((a, b)), halo((c,))
    full = ab | cs | {source, t, u}
    e, f = len(n), len(n) + 1
    table = [[], [], []]
    table[1-mode].append(("split", (t, u), {t, u}, {"e": e, "f": f}))
    table[mode].append(("spike", (source,), {source}, {"e": e, "f": f}))
    if ab & cs:
        table[2].append(("both", (a, b, c), ab | cs, {"e": e, "f": f}))
    else:
        table[2].append(("black", (a, b), ab, {"f": f}))
        table[2].append(("end", (c,), cs, {"e": e}))
    for layer in table:
        used = set().union(*(tile[2] for tile in layer))
        layer.extend(("pass", (i,), {i}, {}) for i in full - used)
    return table


def shuffled_history(moves, seed, n, rng):
    chart = seed
    queues = [defaultdict(deque) for _ in range(3)]
    labels = []
    for _ in range(3):
        names = list(range(n))
        rng.shuffle(names)
        labels.append(names)
    for j, move in enumerate(moves):
        mode = move[0]
        for layer, table in enumerate(tiles(chart, move)):
            names = labels[layer]
            for kind, ports, reads, births in table:
                # j is a held-out truth tag, used only after alignment.
                record = (j, mode, kind, tuple(names[i] for i in ports),
                          tuple(names[i] for i in reads),
                          {k: names[i] for k, i in births.items()})
                for i in reads:
                    queues[layer][names[i]].append(record)
        chart = apply(chart, *move)
    return queues, labels


def candidate_moves(chart, queues, names):
    # names maps common decoder names to the local names of each layer.
    candidates = []
    length = len(chart[0])
    for mode in (0, 1):
        target, other = 1-mode, mode
        n = active(chart, mode)[0]
        ninv = inverse(n)
        black_inv = {local: i for i, local in enumerate(names[2])}
        target_inv = {local: i for i, local in enumerate(names[target])}
        for t in range(length):
            items = queues[target][names[target][t]]
            if not items:
                continue
            split = items[0]
            if split[1:3] != (mode, "split") or split[3][0] != names[target][t]:
                continue
            u = target_inv.get(split[3][1])
            if u is None:
                continue
            b = n[t]
            black = queues[2][names[2][b]]
            if not black or black[0][2] not in ("black", "both"):
                continue
            a = black_inv.get(black[0][3][0])
            if a is None:
                continue
            source = ninv[a]
            if len({source, t, u}) != 3:
                continue
            move = (mode, source, t, u)
            local_tiles = []
            valid = True
            for layer, table in enumerate(tiles(chart, move)):
                for kind, ports, reads, _ in table:
                    slots = [queues[layer][names[layer][i]] for i in sorted(reads)]
                    rec = slots[0][0] if slots[0] else None
                    if (rec is None or rec[1:3] != (mode, kind)
                            or rec[3] != tuple(names[layer][i] for i in ports)
                            or set(rec[4]) != {names[layer][i] for i in reads}
                            or any(not slot or slot[0] is not rec for slot in slots)):
                        valid = False
                        break
                    local_tiles.append((layer, rec))
                if not valid:
                    break
            if valid:
                candidates.append((move, local_tiles))
    return candidates


def check(seed, moves, true_final, rng):
    queues, original_names = shuffled_history(moves, seed, len(true_final[0]), rng)
    names = [row[:len(seed[0])] for row in original_names]
    chart, reordered = seed, False
    for position in range(len(moves)):
        options = candidate_moves(chart, queues, names)
        assert options
        move, chosen = rng.choice(options)
        tags = {rec[0] for _, rec in chosen}
        assert len(tags) == 1, "An incorrect alignment passed the local decoder"
        reordered |= tags != {position}
        fresh = [dict() for _ in range(3)]
        for layer, rec in chosen:
            for key in rec[4]:
                queues[layer][key].popleft()
            fresh[layer].update(rec[5])
        for layer in range(3):
            names[layer].extend((fresh[layer]["e"], fresh[layer]["f"]))
        chart = apply(chart, *move)
    orders = [tuple(inverse(original)[i] for i in actual)
              for actual, original in zip(names, original_names)]
    assert orders[0] == orders[1] == orders[2]
    change = orders[0]
    assert tuple(product(change, product(q, inverse(change))) for q in chart) == true_final
    return reordered


if __name__ == "__main__":
    rng = Random(473182)
    n = 21
    s = tuple(range(1, n)) + (0,)
    identity = tuple(range(n))
    seed = (identity, s, identity)
    total = changed = modes = 0
    for _ in range(48):
        chart = seed
        moves = []
        for j in range(30):
            choice = choose(chart, rng)
            if not choice:
                break
            move, chart = choice
            moves.append(move)
        total += len(moves)
        modes += len({m[0] for m in moves}) == 2
        changed += check(seed, moves, chart, rng)
    print(f"{total} reconstructed events; {modes} mixed histories; {changed} reordered histories")
