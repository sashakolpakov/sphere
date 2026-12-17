"""Check all 60 port roles symbolically, with arbitrary cyclic shift and permutation."""

from collections import defaultdict
from itertools import product

FIELDS = [p + a + t for p in "AB" for a in "abc" for t in "01"] + ["Sa", "Sb", "Sc"]
ROOT = ["Ac1", "Bc0", "Sb", "Ab1", "Bb0", "Ab0", "Bc1",
        "Ac0", "Bb1", "Sc", "Aa1", "Ba0", "Aa0", "Ba1"]


def reduce_word(letters):
    """Lowercase c and s act by C and sigma; uppercase letters are inverses."""
    reduced = []
    for letter in letters:
        if reduced and reduced[-1] == letter.swapcase():
            reduced.pop()
        else:
            reduced.append(letter)
    return "".join(reduced)


def inv(w):
    return w[::-1].swapcase()


def gamma(a):
    return {"a": "a", "b": "c", "c": "b"}[a]


def P(site):
    f, w = site
    if f[0] == "S":
        return site
    mapping = {
        "Aa": ("Bb", "s"), "Ab": ("Bc", ""), "Ac": ("Ba", "S"),
        "Ba": ("Ac", "s"), "Bb": ("Aa", "S"), "Bc": ("Ab", ""),
    }
    target, prefix = mapping[f[:2]]
    return target + f[2], reduce_word(prefix + w)


def V(site):
    f, w = site
    if f[0] == "S":
        return "A" + f[1] + "1", w
    if f[2] == "0":
        return ("B" if f[0] == "A" else "A") + f[1:], w
    if f[0] == "A":
        return "S" + f[1], w
    return site


def W(site, reverse=False):
    f, w = site
    step = -1 if reverse else 1
    a = f[1]
    if f[0] == "S":
        j = "abc".index(a) + step
        prefix = "C" if j < 0 else "c" if j >= 3 else ""
        return "S" + "abc"[j % 3], reduce_word(prefix + w)
    left = a if f[0] == "A" else gamma(a)
    right = gamma(left)
    orbit = ["A" + left + "0", "A" + left + "1", "B" + right + "0", "B" + right + "1"]
    return orbit[(orbit.index(f) + step) % 4], w


def R(site, reverse=False):
    f, w = site
    if f == "Sa":
        return site
    j = ROOT.index(f) + (-1 if reverse else 1)
    prefix = "c" if j < 0 else "C" if j >= len(ROOT) else ""
    return ROOT[j % len(ROOT)], reduce_word(prefix + w)


def U(x):
    return W(V(x))


def Q(x):
    return P(U(P(x)))


def Qinv(x):
    return P(V(W(P(x), True)))


def weight(x):
    """The binary index of Z_x in the old F_k, or None for a zero."""
    f, w = x
    if f[0] == "S":
        return None
    if f[0] == "B":
        return weight(P(x))
    if f[2] == "1":
        return weight(("B" + gamma(f[1]) + "0", w))
    return {"a": w, "b": None, "c": reduce_word("S" + w)}[f[1]]


def face_families(permutation):
    """Express each site in the index of the first field in its orbit."""
    family = {}
    for field in FIELDS:
        if field in family:
            continue
        f, w = field, ""
        orbit = []
        while f not in {g for g, _ in orbit}:
            orbit.append((f, w))
            f, w = permutation((f, w))
        assert f == field and w in ("", "c", "C")
        for other, address in orbit:
            family[other] = ("global", None) if w else (field, inv(address))
    return family


def face(coords, site):
    f, w = site
    label, offset = coords[f]
    return (label, None) if offset is None else (label, reduce_word(offset + w))


def inventory():
    aroot = face_families(lambda x: U(R(x)))
    broot = face_families(lambda x: V(R(x)))
    amid = face_families(U)
    bleft = face_families(P)
    bins = defaultdict(list)
    for f, slot in product(FIELDS, range(4)):
        x = (f, "")
        if slot == 0:
            a, b, y, root = face(aroot, x), face(broot, x), None, x
        elif slot == 1:
            a, b, y, root = face(aroot, R(x, True)), face(bleft, x), weight(Qinv(P(x))), None
        elif slot == 2:
            a, b, y, root = face(amid, P(x)), face(broot, Qinv(x)), weight(Qinv(x)), Qinv(x)
        else:
            a, b, y, root = face(aroot, P(Q(x))), face(broot, V(x)), weight(x), V(x)
        # If both faces are indexed, retaining just one overcounts the options.
        local_index = a[1] if a[1] is not None else b[1]
        if y is not None and local_index is not None:
            y = reduce_word(y + inv(local_index))
        b_index = None
        if b[0] == "global":
            section, address = root
            assert section in ("Sa", "Aa1", "Aa0", "Ba1", "Sc")
            b_index = reduce_word(("c" if section == "Sc" else "") + address)
            if local_index is not None:
                b_index = reduce_word(b_index + inv(local_index))
        bins[slot == 2, a[0], slot == 1, b[0]].append((f + str(slot), y, b_index))
    return bins


if __name__ == "__main__":
    mixed = [items for items in inventory().values() if len({row[1] for row in items}) > 1]
    assert len(mixed) == 4
    giant, = (items for items in mixed if {p[0] for p in items} == {"Ac02", "Sa2"})
    mixed.remove(giant)
    for items in mixed:
        t, = {y for _, y, _ in items if y is not None}
        assert any(y is None for _, y, _ in items)
        i = {j for _, y, j in items if y is not None}
        j = {j for _, y, j in items if y is None}
        assert len(i) == len(j) == 1 and i | j == {t, reduce_word("cs" + t)}
        print("Private bin", items)
    print("Giant bin", giant)
