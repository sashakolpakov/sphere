"""The two full returns of the 91-site cubic action and its growing lifts."""

from random import Random

from verify_imprimitive_quartic_factors import cycles, lift
from verify_many_cubic_cycles import B, D, F, H, Q, WORD
from verify_opposite_quartic_conjugations import chain
from verify_thirteen_site_cubic_transport import B_BASE, PAIRS, U_BASE, inverse as inv


SUPPORT = {0, 1, 3, 6, 11}
FIRST_SEGMENT = "ArsACscaCscACscrsCscACscAsr"
SECOND_SEGMENT = "aCscsrcscsrsCsCscsrsCrsCscAsrA"
RETURN = "j" + FIRST_SEGMENT + "lj" + SECOND_SEGMENT + "jLajal"


def set_cycle(perm, sites):
    for x, y in zip(sites, sites[1:] + sites[:1]):
        perm[x] = y


def evaluate(word, input_perms):
    moves = dict(input_perms)
    moves.update({c.upper(): inv(p) for c, p in input_perms.items()})
    return chain(*(moves[c] for c in word))


def make(copies, mixed=False):
    assert copies % 4 == 1
    size = 91 * copies
    old = list(range(91))
    b, u = old.copy(), old.copy()
    b[:13], u[:13] = B_BASE, U_BASE
    s = old.copy()
    for pair in PAIRS:
        set_cycle(s, list(pair))
    r = chain(s, inv(b), s, b, s)
    d = chain(r, s)
    w = chain(inv(d), b, d)
    active = [i for i in range(13) if w[i] != i]
    assert len(active) == 12 and w[7] == 7
    slots = {i: [i] + list(range(19 + 6 * k, 25 + 6 * k)) for k, i in enumerate(active)}
    z = old.copy()
    set_cycle(z, [7, 13, 16, 18, 14, 15, 17])
    set_cycle(b, [16, 17, 18])
    for row in slots.values():
        set_cycle(z, row)
    ell = chain(d, z)
    idle = list(range(copies))
    alpha, beta = idle.copy(), idle.copy()
    for i in range(0, copies - 1, 4):
        set_cycle(alpha, [i, i + 1, i + 2])
        set_cycle(beta, [i + 2, i + 3, i + 4])

    def lifted(perm, transports=None):
        transports = transports or {}
        return lift(perm, [transports.get(i, idle) for i in old])

    b = lifted(b, {13: alpha, 14: beta})
    d, s, u = map(lifted, (d, s, u))
    ell = lifted(ell, {13: inv(alpha), 14: inv(beta)})
    j = list(range(size))
    all_active = [i + 91 * t for t in idle for i in active]
    selected = {i + 91 * t for t in idle for i in SUPPORT}
    physical_slots = {i: [x + i // 91 * 91 for x in slots[i % 91]] for i in all_active}
    e = j.copy()
    orbit = next(cycles(ell))
    set_cycle(e, [d[i] for i in orbit if d[i] in selected])
    w = chain(inv(d), b, d)
    v = j.copy()
    if mixed:
        others = sorted(set(all_active) - selected)
        Random(199 + copies).shuffle(others)
        for x, y in zip(others[::2], others[1::2]):
            set_cycle(v, [x, y])
    moves = (w, inv(e), v, chain(e, inv(w)), chain(v, e), inv(e), w)
    coordinate_change = list(range(size))
    for i, row in physical_slots.items():
        for h in range(1, 7):
            b[row[h]] = physical_slots[moves[h][i]][2 * h % 7]
        for h in range(7):
            if h in (0, 6) and w[i] in selected:
                continue
            j[row[h]] = row[6 - h]
        for h in (2, 4):
            coordinate_change[row[h]] = physical_slots[v[i]][h]
    for t in idle:
        set_cycle(j, [91 * t + 17, 91 * t + 18])

    a = chain(inv(d), b)
    c = chain(inv(u), b)
    r = chain(d, s)
    i_coeff = chain(inv(a), j, a)
    y = chain(a, ell)
    identity = list(range(size))
    assert tuple(chain(s, u, s)) == inv(u)
    assert all(chain(g, g, g) == identity for g in (a, b, c, u, y))
    assert any(y[x] == x for x in identity)
    def length(g):
        return size - sum(1 for _ in cycles(g))

    assert length(ell) == size - 1
    assert length(r) + length(s) + length(j) + length(chain(j, inv(d), ell)) == size - 1
    assert length(i_coeff) + length(chain(i_coeff, ell)) == size - 1
    assert length(j) == 32 * copies
    return dict(zip("acrsjl", [a, c, r, s, j, ell])), physical_slots, coordinate_change


def check_detours(data, slots):
    a, ell = data["a"], data["l"]
    d = chain(data["r"], data["s"])
    z = chain(inv(d), ell)
    physical_order = next(cycles(ell))
    all_sites = {x for row in slots.values() for x in row}
    core = set(range(len(ell))) - all_sites
    four = {row[h] for row in slots.values() for h in (1, 2, 4, 5)}
    for sites, expected in [(all_sites, 1), (core, 1), (four, len(slots) + 1)]:
        numbered = sorted(sites)
        index = {x: i for i, x in enumerate(numbered)}
        source = list(range(len(sites)))
        for row in cycles(z):
            selected = [index[i] for i in row if i in sites]
            set_cycle(source, selected)
        pulled = list(range(len(sites)))
        targets = {a[x]: index[x] for x in numbered}
        set_cycle(pulled, [targets[x] for x in physical_order if x in targets])
        assert len(list(cycles(chain(source, pulled)))) == expected


def inverse_word(word):
    return word.swapcase()[::-1]


def reduce_cubic(word, involutions=""):
    out = []
    for c in word:
        if c.lower() in involutions:
            c = c.lower()
        if out and (c == out[-1].swapcase() or c in involutions and c == out[-1]):
            out.pop()
        elif out and c.lower() in "abc" and c == out[-1]:
            out[-1] = c.swapcase()
        else:
            out.append(c)
    return "".join(out)


def cyclic(word, involutions=""):
    word = reduce_cubic(word, involutions)
    while len(word) > 1 and word[0].lower() == word[-1].lower():
        shorter = reduce_cubic(word[1:] + word[0], involutions)
        if len(shorter) >= len(word):
            break
        word = shorter
    return word


def symbolic_return():
    def record(perm, changes):
        return perm, [changes.get(i, "") for i in range(7)]

    def product(*args):
        p, words = list(range(7)), [""] * 7
        for q, labels in args:
            words = [reduce_cubic(words[i] + labels[p[i]], "rsj") for i in range(7)]
            p = chain(p, q)
        return p, words

    def back(value):
        p, words = value
        q = inv(p)
        return q, [inverse_word(words[x]) for x in q]

    b = record(B, {3: "s", 5: "s", 6: "r"})
    f = record(F, {})
    d = record(D, {0: "s", 6: "sj"})
    h = record(H, {2: "Aja"})
    ell = record([1, 2, 3, 4, 5, 6, 0], {6: "l"})
    t = product(back(b), f, b, back(f), ell)
    lower_s, g, e = "sa", "csr", "ACs"
    shifts = ["a", "A" + inverse_word(lower_s), e, inverse_word(g) + inverse_word(e),
              "c", g, lower_s]
    q = Q, shifts
    values = dict(zip("bfqphd", (b, f, q, product(q, t), h, d)))
    values.update({x.upper(): back(v) for x, v in list(values.items())})
    one = product(*(values[x] for x in WORD))
    assert len(next(cycles(one[0]))) == 7
    assert cyclic(product(*([one] * 7))[1][0], "rsj") == RETURN


def turn_on_copies(data, slots):
    # Begin immediately after the second branched dummy.
    p = data["l"][14]
    d = chain(data["r"], data["s"])
    order = []
    for _ in range(91):
        if d[p] in SUPPORT:
            order.append(d[p])
        p = data["l"][p]
    first, last = order[0], order[-1]
    voltage = {13: "a", 14: "b", slots[first][1]: "ba", slots[first][5]: "ba",
               slots[last][3]: "AB", slots[last][4]: "AB"}
    labels = {"a": voltage, "c": voltage, "l": {13: "A", 14: "B"}}
    moves = dict(data)
    moves.update({x.upper(): inv(v) for x, v in data.items()})
    site, letters = 0, []
    for _ in range(91):
        for x in RETURN:
            target = moves[x][site]
            if x.islower():
                letters.append(labels.get(x, {}).get(site, ""))
            else:
                letters.append(inverse_word(labels.get(x.lower(), {}).get(target, "")))
            site = target
    assert site == 0 and cyclic("".join(letters)) == "AB"


if __name__ == "__main__":
    symbolic_return()
    base, slots, _ = make(1)
    turn_on_copies(base, slots)
    for copies in (1, 5, 9, 21, 41):
        base, _, _ = make(copies)
        changed, phase_sites, rename = make(copies, mixed=True)
        check_detours(changed, phase_sites)
        first = evaluate(RETURN, base)
        assert len(next(cycles(first))) == 91 * copies
        assert evaluate(RETURN, changed) == chain(rename, first, rename)
    print("Symbolic second return, both prefixes and conjugation verified through 3731 sites.")
