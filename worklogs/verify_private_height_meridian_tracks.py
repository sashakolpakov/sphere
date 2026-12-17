"""Trace the private bypass slots and their oriented meridian tracks at a formal index."""

from collections import defaultdict

from verify_private_triple_height_ribbon import entries


TABLE = entries()
OCCURRENCES = defaultdict(list)
for (square, slot), (edge, _) in TABLE.items():
    if edge is not None:
        OCCURRENCES[edge].append((slot, square))
for occurrences in OCCURRENCES.values():
    occurrences.sort()


def append_index(index, word):
    """s is sigma and t is addition of (k+1)/2. Capitals act inversely."""
    result = list(index)
    for letter in word:
        if result and result[-1] == letter.swapcase():
            result.pop()
        else:
            result.append(letter)
    return "".join(result)


def pi(address, forward):
    bank, phase, index = address
    if forward:
        if bank == "A":
            return "Q", phase, index
        if bank == "Q":
            return "R", phase, append_index(index, "s")
        return "A", phase, append_index(index, "S")
    if bank == "A":
        return "R", phase, append_index(index, "s")
    if bank == "Q":
        return "A", phase, index
    return "Q", phase, append_index(index, "S")


def state_root(address, forward):
    bank, phase, index = address
    if phase:
        return pi(address, not forward)
    place = "ARQ".index(bank)
    if bank == "Q":
        index = append_index(index, "s")
    # In the exterior triples D shifts by 3(k-1)/2+2, its inverse by 3(k-1)/2+1.
    step = 2 if forward else 1
    index = append_index(index, "T" if place+step < 3 else "t")
    bank = "ARQ"[(place+step) % 3]
    if bank == "Q":
        index = append_index(index, "S")
    return bank, 0, index


def move(address, phase, forward=True):
    if not phase:
        return address
    if phase == "K":
        bank, f, index = address
        return bank, (f + (1 if forward else -1)) % 3, index
    if phase == "D":
        return state_root(address, forward)
    assert phase == "A"
    if forward:
        return pi(state_root(address, True), False)
    return state_root(pi(address, True), False)


def skip_to_band(dart):
    """The two original corner-disk rotations, suppressing ports and unary bands."""
    side, square, slot, address = dart
    while True:
        if side:
            slot ^= 3
        edge, phase = TABLE[square, slot]
        if edge is not None:
            occurrences = OCCURRENCES[edge]
            pos = occurrences.index((slot, square)) + (1 if side else -1)
            slot, square = occurrences[pos % len(occurrences)]
            address = move(move(address, phase), TABLE[square, slot][1], False)
        if not side:
            slot ^= 1
        if TABLE[square, slot][0] not in (None, 3, 7):
            return side, square, slot, address
        side = 1-side


def other_end(dart):
    return 1-dart[0], *dart[1:]


def trace(first, count):
    walk = [first]
    for _ in range(count):
        walk.append(skip_to_band(walk[-1]))
    return walk


def check_frontier():
    entry = 0, 0, 2, ("A", 0, "")
    big = trace(entry, 51)
    assert big[-1] == (0, 0, 2, ("A", 0, "TT"))
    assert big[17] == (0, 0, 2, ("R", 0, "s"))
    assert big[34] == (0, 0, 2, ("Q", 0, "TTS"))
    assert all(d[1:3] != (2, 1) for d in big)
    first = trace(other_end(entry), 31)
    second = trace(other_end(first[26]), 31)
    third = trace(other_end(first[3]), 31)
    assert all(c[0] == c[-1] for c in (first, second, third))
    assert [i for i, d in enumerate(first[:-1]) if d[1:3] == (2, 1)] == [3, 26]
    assert [i for i, d in enumerate(second[:-1]) if d[1:3] == (2, 1)] == [0, 23]
    assert [i for i, d in enumerate(third[:-1]) if d[1:3] == (2, 1)] == [0, 8]
    assert other_end(second[23]) == third[8]
    assert third[5] == other_end(big[17])
    assert second[28] == (1, 0, 2, ("Q", 0, ""))
    assert move(first[26][3], "A") == ("A", 0, "")
    assert move(second[23][3], "A") == ("Q", 0, "")


def inverse_word(word):
    return tuple((kind, index, -sign if kind == "x" else 1)
                 for kind, index, sign in reversed(word))


def reduce_words(*words):
    result = []
    for word in words:
        for value in word:
            if result and inverse_word((value,))[0] == result[-1]:
                result.pop()
            else:
                result.append(value)
    return tuple(result)


def height(address):
    bank, _, index = address
    if bank == "A":
        return ()
    if bank == "Q":
        return (("x", index, 1),)
    return (("x", append_index(index, "S"), -1),)


def raw_word(edge, address):
    bank, phase, index = address
    h = height(address)
    shifted = height(move(address, "A"))
    if phase:
        j = append_index(index, "S") if bank == "R" else index
        y = ((str(phase), j, 1),)
        x = (("x", j, 1),)
        state = {"A": reduce_words(y, x), "Q": reduce_words(inverse_word(x), y), "R": y}[bank]
    else:
        def prefix(site):
            return height(site) if site[0] == "R" else ()
        state = reduce_words(inverse_word(prefix(address)), (("t", "", 1),),
                             prefix(state_root(address, False)))
    return (h, state, reduce_words(shifted, inverse_word(state)), (), shifted, state,
            reduce_words(h, state), (), state, inverse_word(state), shifted,
            inverse_word(shifted), state, h)[edge]


def paired_height_corners(edges, signs):
    pending = []
    pairs = []
    for slot, edge in enumerate(edges):
        if edge is None:
            continue
        letters = list(enumerate(raw_word(*edge)))
        if signs[slot] < 0:
            letters.reverse()
        for position, value in letters:
            if signs[slot] < 0:
                value = inverse_word((value,))[0]
            corner = slot, position
            if pending and inverse_word((value,))[0] == pending[-1][1]:
                partner, _ = pending.pop()
                if value[0] == "x":
                    pairs.append((partner, corner))
            else:
                pending.append((corner, value))
    assert not pending
    return pairs


def check_tracks():
    nodes = {}
    for edge in range(14):
        for bank in "AQR":
            for phase in range(3):
                pattern = raw_word(edge, (bank, phase, ""))
                for i, (kind, name, sign) in enumerate(pattern):
                    if kind == "x":
                        address = bank, phase, name[::-1].swapcase()
                        assert raw_word(edge, address)[i] == ("x", "", sign)
                        nodes[edge, address, i] = sign
                # Identifying formal indices cannot alter these reduced positions.
                for a, b in zip(pattern, pattern[1:]):
                    assert a[0] != "x" or b[0] != "x" or a[2] == b[2]

    incidences = defaultdict(list)
    darts, sectors = [], []

    def add_strip(edges, match, sector):
        (t, i), (u, j) = match
        first = (*edges[t], i)
        if first not in nodes:
            return
        second = (*edges[u], j)
        assert second in nodes
        for node, slot in ((first, t), (second, u)):
            mark = sector(slot)
            incidences[node].append((mark, len(darts)))
            sectors.append(mark)
            darts.append(node)

    faces = set()
    for edge, address, _ in nodes:
        for slot, square in OCCURRENCES[edge]:
            faces.add((square, move(address, TABLE[square, slot][1], False)))
    for square, address in faces:
        edges = []
        for slot in range(4):
            edge, phase = TABLE[square, slot]
            edges.append(None if edge is None else (edge, move(address, phase)))
        for match in paired_height_corners(edges, (1, -1, 1, -1)):
            add_strip(edges, match, lambda slot: (slot, square, address, 0))
    for phase in (0, 1):
        edges = [(10, move((bank, phase, "s" if bank == "R" else ""), "A", False))
                 for bank in "AQR"]
        for match in paired_height_corners(edges, (1, 1, 1)):
            # The ordinary band of a marked flag precedes that square in c-order.
            add_strip(edges, match, lambda slot: (1, 2, edges[slot][1], -1))

    rotation = {}
    for node, ends in incidences.items():
        sequence = [d for _, d in sorted(ends, reverse=nodes[node] < 0)]
        for i, d in enumerate(sequence):
            rotation[d] = sequence[(i+1) % len(sequence)]
    seen = set()
    stack = [0]
    while stack:
        d = stack.pop()
        if d not in seen:
            seen.add(d)
            stack.extend((rotation[d], d ^ 1))
    assert len(nodes) == 74 and len(seen) == len(darts) == 170

    touched = []
    lengths = []
    seen.clear()
    for start in range(len(darts)):
        if start in seen:
            continue
        hits = []
        d = start
        length = 0
        while d not in seen:
            seen.add(d)
            length += 1
            across = d ^ 1
            d = rotation[across]
            boundary = sectors[d if nodes[darts[across]] > 0 else across]
            if boundary == (2, 0, ("Q", 0, ""), 0):
                hits.append("selected")
            if boundary == (2, 0, ("R", 0, "s"), 0):
                hits.append("bypass-R")
            if boundary == (1, 2, move(("Q", 0, ""), "A", False), 0):
                hits.append("bypass-Q")
        lengths.append(length)
        if hits:
            touched.append((length, sorted(hits)))
    assert sorted(lengths) == [2, 2, 2, 2, 6, 6, 9, 17, 17, 24, 24, 28, 31]
    assert touched == [(28, ["bypass-Q", "bypass-R", "selected"])]


if __name__ == "__main__":
    check_frontier()
    check_tracks()
    print("Verified the formal 51-slot return, three private sectors, and the planar 13-cuff track.")
