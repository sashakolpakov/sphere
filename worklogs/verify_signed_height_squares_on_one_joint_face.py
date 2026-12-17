"""Formal private-triple address trace for two exceptional slots and two raw heights."""

from collections import Counter, defaultdict
from itertools import product

from verify_private_height_meridian_tracks import TABLE, OCCURRENCES, append_index, move
from verify_private_state_reference_turns import named_chart


def inverse(w):
    return w[::-1].swapcase()


def apply(p, x):
    base, word = x
    image, suffix = p[base]
    return image, append_index(word, suffix)


def reverse(p):
    return {image: (x, inverse(w)) for x, (image, w) in p.items()}


def cycles(p):
    seen = set()
    for start in sorted(p):
        if start in seen:
            continue
        result = []
        x = start
        while x not in seen:
            seen.add(x)
            result.append(x)
            x = p[x][0]
        yield result


def tables():
    successor = {}
    heights = {}
    for (sq, slot), (kind, phase) in TABLE.items():
        for bank, f in product("AQR", range(3)):
            base = sq, slot, bank, f
            addr = move((bank, f, ""), phase)
            if kind is None:
                successor[base] = base, ""
                continue
            occ = OCCURRENCES[kind]
            newslot, newsq = occ[(occ.index((slot, sq)) + 1) % len(occ)]
            b, g, word = move(addr, TABLE[newsq, newslot][1], False)
            successor[base] = (newsq, newslot, b, g), word
            if kind in (0, 4, 10, 11, 13):
                b, g, word = move(addr, "A") if kind in (4, 10, 11) else addr
                if b in "AQR":
                    # Lift the raw corner so that Q has subscript i, R has sigma(i).
                    prefix = "" if b != "R" else "s"
                    heights[base] = (
                        b,
                        1 if kind != 11 else -1,
                        append_index(prefix, inverse(word)),
                    )
    return successor, heights


def flip(x, t):
    a, b, c, d = x
    return a, b ^ t, c, d


def cut_table(c, t, ports):
    f = {x: c[flip(x, t)] for x in c}
    prev = reverse(f)
    ret = {}
    for p in ports:
        at = f[p]
        while at[0] not in ports:
            at = apply(f, at)
        ret[p] = at
    anchor = {}
    for face in cycles(f):
        if not any(d in ports for d in face):
            continue
        for raw in face:
            at = raw, ""
            while at[0] not in ports:
                at = apply(prev, at)
            anchor[flip(raw, t)] = at
    return ret, anchor


def main():
    c, heights = tables()
    ports = {x for x, v in c.items() if v == (x, "")}
    for t in (1, 3):
        # A port is exposed on every old connected cut component on the base.
        seen = set(ports)
        todo = list(ports)
        for i in todo:
            for j in (c[i][0], flip(i, t)):
                if j not in seen:
                    seen.add(j)
                    todo.append(j)
        assert len(seen) == len(c)
    u, du = cut_table(c, 1, ports)
    v, dv = cut_table(c, 3, ports)
    vi = reverse(v)
    f = {p: apply(vi, u[p]) for p in ports}
    # Mark each corner with the chart from an origin on that base face.
    coord = [{}, {}]
    monodromy = {}
    for face in cycles(f):
        at = (face[0], "")
        for j in range(len(face)):
            coord[0][at[0]] = (face[0], 2 * j, at[1])
            at = apply(f, at)
            coord[1][at[0]] = (face[0], 2 * j + 1, at[1])
        monodromy[face[0]] = at[1]
    raw = defaultdict(list)
    for d, (bank, sign, prefix) in heights.items():
        if d not in du or d not in dv:
            continue
        record = []
        for by_side, refs in zip((du, dv), coord):
            port, w = apply(by_side, (d, prefix))
            face, j, path = refs[port]
            record.append((face, j, append_index(w, inverse(path))))
        raw[bank, sign].append((d, *record))
    # All doubly exposed raw aliases lie in the same joint component upstairs.
    giant = next(face for face, w in monodromy.items() if w in ("TT", "tt"))
    print(
        "giant",
        giant,
        monodromy[giant],
        sum(face == giant for face, _, _ in coord[0].values()),
    )
    reached = {giant}
    todo = [giant]
    for p in todo:
        for q in (u[p][0], v[p][0]):
            if q not in reached:
                reached.add(q)
                todo.append(q)
    assert all(
        a[0] in reached and b[0] in reached for rs in raw.values() for d, a, b in rs
    )
    expected = {
        ("A", 1): "",
        ("A", -1): "",
        ("Q", 1): "",
        ("Q", -1): "s",
        ("R", 1): "s",
        ("R", -1): "",
    }
    # Direct verification of the marked register coordinate for every alias on
    # both sides. At the first pole the edge orientation has changed.
    for side in (1, 3):
        readings = defaultdict(set)
        for bank, phase in product("AQR", range(3)):
            chart = named_chart((bank, phase, ""), side)
            for flag, address in chart.items():
                kind, sheet = TABLE[divmod(flag, 4)]
                if kind not in (0, 4, 10, 11, 13):
                    continue
                addr = move(address, sheet)
                bank1, _, w = move(addr, "A") if kind in (4, 10, 11) else addr
                sg = 1 if kind != 11 else -1
                # Reference layout has sigma=id. Match a raw corner to its
                # reference slot following the same based chart path.
                ref = w.replace("S", "").replace("s", "")
                source = "s" if bank1 == "R" else ""
                readings[bank1, sg].add(
                    append_index(append_index(source, inverse(w)), ref)
                )
        for (bank, sg), values in readings.items():
            assert values == {expected[bank, sg if side == 3 else -sg]}
        assert len(readings) == 6

    total = Counter()
    direct = Counter()
    for left, right, sg, rg in product("AQR", "AQR", (-1, 1), (-1, 1)):
        for (d, a, b), (e, h, l) in product(raw[left, sg], raw[right, rg]):
            if a[0] != l[0] or b[0] != h[0]:
                continue
            total["cofacial"] += 1
            if a[0] != giant or b[0] != giant:
                # A face with trivial base monodromy has one lift for every
                # index. Equal origin words force those actual indices equal.
                assert left == right and sg == -rg
                assert any(
                    monodromy[x[0]] == "" and x[2] == y[2] for x, y in ((a, l), (b, h))
                )
                total["tautology"] += 1
                continue
            for bank, sign, x, y in ((left, sg, a, b), (right, rg, h, l)):
                for relative, corner in ((-sign, x), (sign, y)):
                    w = expected[bank, relative]
                    assert corner[2] == w + "tt" or (bank == "A" and corner[2] == w)
            total["giant"] += 1
            if (left, right) == ("Q", "R"):
                direct[sg, rg] += 1
    assert direct == {(-1, -1): 1, (-1, 1): 4, (1, -1): 4, (1, 1): 16}
    print("All bank/sign pairs:", dict(total))
    print("Cofacial Q/R roles by raw signs:", sorted(direct.items()))


if __name__ == "__main__":
    main()
