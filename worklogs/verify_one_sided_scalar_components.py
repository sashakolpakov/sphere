"""Check the one-sided planar face inverse for arbitrary prescribed squares."""

from collections import defaultdict
from random import Random

from verify_masked_successor_inverse import binary_rank, cycles, inverse, mul


def parts(perm, edges):
    label = list(range(len(perm)))
    for x, y in list(enumerate(perm)) + list(edges):
        a, b = label[x], label[y]
        if a != b:
            label = [a if c == b else c for c in label]
    return label


def rotation(blocks, n):
    out = list(range(n))
    for row in blocks:
        for i, j in zip(row, row[1:] + row[:1], strict=True):
            out[i] = j
    return tuple(out)


def decode(psi, transport, fixed, source, dest, defect):
    m = len(transport)
    n = 4 * m
    move = [(4 * i + source, 4 * transport[i] + dest) for i in range(m)]
    q = parts(psi, fixed)
    marked = {q[4 * i + dest] for i in range(m)}
    forest = {}
    comp = {j: j for j in set(q)}
    for k, (x, y) in enumerate(move):
        a, b = comp[q[x]], comp[q[y]]
        if a != b:
            forest[k] = (q[x], q[y])
            comp = {v: a if w == b else w for v, w in comp.items()}
    while True:
        out = [v for v in set(q) - marked if sum(v in e for e in forest.values()) == 1]
        if not out:
            break
        forest = {k: e for k, e in forest.items() if not set(e).intersection(out)}
    assert len(forest) <= 2 * len(marked)
    core_edges = fixed + [move[k] for k in forest]
    core = parts(psi, core_edges)
    special = {core[4 * i + dest] for i in range(m)}
    anchor = {i for i in range(m) if core[4 * i + source] in special}
    inside = rotation([list(e) for e in core_edges], n)
    faces = cycles(mul(psi, inside))
    face_index = {x: j for j, f in enumerate(faces) for x in f}
    r = list(range(m))
    v = list(range(m))
    partition = defaultdict(list)
    for k in set(core) - special:
        sources = {i for i in range(m) if core[4 * i + source] == k}
        if not sources:
            continue
        targets = {transport[i] for i in sources}
        vv = {face_index[4 * j + dest] for j in targets}
        rr = {face_index[4 * i + source] for i in sources}
        assert len(rr) == len(vv) == 1
        row = [x // 4 for x in faces[rr.pop()] if x % 4 == source and x // 4 in sources]
        face = vv.pop()
        ans = [x // 4 for x in faces[face] if x % 4 == dest and x // 4 in targets]
        for z in range(len(row)):
            r[row[z - 1]] = row[z]
            v[ans[z]] = ans[z - 1]
        partition[face].append({4 * j + dest for j in ans})
    for k in anchor - set(forest):
        x, y = move[k]
        assert face_index[x] == face_index[y]
        partition[face_index[x]].append({x, y})
    for face, blocks in partition.items():
        f = faces[face]
        for j, a in enumerate(blocks):
            for b in blocks[:j]:
                bits = [x in a for x in f if x in a or x in b]
                assert sum(x != y for x, y in zip(bits, bits[1:] + bits[:1])) <= 2
    assert mul(transport, r, inverse(transport)) == tuple(v)
    target = {i: transport[i] for i in anchor}
    todo = list(target)
    square = mul(transport, transport)
    while todo:
        i = todo.pop()
        j = target[i]
        for x, y in ((r[i], v[j]), (j, square[i])):
            if x not in target:
                target[x] = y
                todo.append(x)
    assert all(transport[i] == j for i, j in target.items())
    missed = parts(r, enumerate(transport))
    assert len({missed[i] for i in range(m) if i not in target}) <= defect
    return len(anchor) < m


def check(psi, t):
    m = len(t)
    n = 4 * m
    sq = mul(t, t)
    fixed = [(4 * i, 4 * sq[i] + 2) for i in range(m)]
    move = [(4 * i + 3, 4 * t[i] + 1) for i in range(m)]
    be = rotation([list(e) for e in fixed + move], n)
    full = parts(psi, fixed + move)
    if len(cycles(psi)) + len(cycles(mul(psi, be))) != 2 * m + 2 * len(set(full)):
        return (0, 0, 0)
    vs = parts(psi, [])
    hubs = {node: k for k, node in enumerate(sorted(set(vs)))}
    rows = []
    for i in range(m):
        row = 0
        for name in (
            4 * i,
            4 * sq[i] + 2,
            4 * i + 3,
            4 * sq[i] + 1,
            4 * t[i] + 1,
            4 * t[i] + 3,
        ):
            row ^= 1 << hubs[vs[name]]
        rows.append(row)
    defect = len(hubs) - len(set(full)) - binary_rank(rows)
    outside = decode(psi, t, fixed, 3, 1, defect)
    outside |= decode(psi, inverse(t), fixed, 1, 3, defect)
    return (1, int(defect == 0), outside)


def main():
    rng = Random(203271)
    totals = [0, 0, 0]
    for m in (2, 4, 6, 10, 24):
        for _ in range(60):
            t = tuple(rng.sample(range(m), m))
            n = 4 * m
            sq = mul(t, t)
            # Give the remaining outside vertices their own cyclic orders.
            known = {row[0] for row in cycles(t)}
            fan = [[4 * i, 4 * sq[i] + 2] for i in range(m)]
            fan += [[4 * i + 3, 4 * t[i] + 1] for i in known]
            remaining = sorted(set(range(m)) - known)
            rng.shuffle(remaining)
            blocks = []
            while remaining:
                length = rng.randint(1, 5)
                group, remaining = remaining[:length], remaining[length:]
                blocks.append([4 * i + 3 for i in group])
                fan.append([4 * t[i] + 1 for i in reversed(group)])
            rng.shuffle(fan)
            blocks.append([site for piece in fan for site in piece])
            trials = [rotation(blocks, n), tuple(rng.sample(range(n), n))]
            for psi in trials:
                totals = [a + b for a, b in zip(totals, check(psi, t), strict=True)]
    assert totals[1] >= 300 and totals[2] >= 200
    print(
        f"Checked {totals[0]} planar rotations on both banks, including "
        f"{totals[1]} with full binary rank and {totals[2]} with outside components."
    )


if __name__ == "__main__":
    main()
