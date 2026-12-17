"""Trace the native height returns after two square-1 switches per matched pair."""

from verify_private_triple_two_arm_addresses import read_base


ENTRIES, ROTATION = read_base()
PREVIOUS = {new: old for old, new in enumerate(ROTATION)}
ROLES = "AQR"


def append(word, letter):
    if word and word[-1] == letter.swapcase():
        return word[:-1]
    return word + letter


def mate(bank, word):
    return 1 - bank, append(word, "p" if bank == 0 else "P")


def role_cycle(site, direction):
    role, bank, word, phase = site
    if role in "ST":
        return ("T" if role == "S" else "S"), bank, word, 0
    return ROLES[(ROLES.index(role) + direction) % 3], bank, word, phase


def state_root(site, direction):
    role, bank, word, phase = site
    if phase:
        return role_cycle(site, -direction)
    if role == "A":
        return site
    # S,T denote the giant spacer immediately AFTER this station in the
    # source and target banks. D cycles Q_i,R_j,T_i,S_j for j=tau(i).
    ring = "QRTS"
    role = ring[(ring.index(role) + direction) % 4]
    bank, word = mate(bank, word)
    return role, bank, word, 0


def move(site, transport, direction):
    if transport in ("", "B"):
        return site
    if transport == "D":
        return state_root(site, direction)
    if transport == "A":
        if direction == 1:
            return role_cycle(state_root(site, 1), -1)
        return state_root(role_cycle(site, 1), -1)
    assert transport == "K"
    role, bank, word, phase = site
    if role in "ST":
        return role, bank, append(word, "s" if direction == 1 else "S"), 0
    return role, bank, word, (phase + direction) % 3


def switched(flag, site):
    role, bank, _, phase = site
    affected = (role, bank) in (("R", 1), ("S", 0))
    return flag ^ 1 if flag in (6, 7) and phase == 0 and affected else flag


def entry(flag):
    value = ENTRIES[flag]
    return value if isinstance(value, tuple) else (value, "")


def first_return(end):
    role, bank, word, phase, sign = end
    # The height is the ordinary edge 10 at square 2, slot 1. Its actual
    # address is the displayed sheet followed by the table permutation A.
    site = move((role, bank, word, phase), "A", -1)
    side = int(sign == 1)
    flag = 9
    for length in range(1, 601):
        if side:
            flag ^= 3
        old = switched(flag, site)
        new = ROTATION[old] if side else PREVIOUS[old]
        site = move(move(site, entry(old)[1], 1), entry(new)[1], -1)
        flag = switched(new, site)
        if not side:
            flag ^= 1
        if entry(switched(flag, site))[0] in (None, 3, 7):
            side ^= 1
        if flag == 9:
            return (*move(site, "A", 1), 1 if side else -1), length
    raise AssertionError("Native height return exceeded the verification window")


def check():
    def active(role, bank, phase, sign):
        return role, bank, "p" if bank else "", phase, sign

    def spacer(role, bank, sign):
        # Undo the following-site convention to obtain g_i or g_(m+i).
        return role, bank, "pS" if bank else "S", 0, sign

    disks = []
    for bank in (0, 1):
        for phase in (0, 1):
            for i, role in enumerate(ROLES):
                disks.append([active(role, bank, phase, 1),
                              active(ROLES[i - 1], bank, phase, -1)])
    for bank in (0, 1):
        disks.append([
            active("Q", bank, 2, 1), active("A", bank, 2, -1),
            active("A", bank, 2, 1), active("R", bank, 2, -1),
            spacer("T" if bank else "S", 0, 1),
            spacer("S" if bank else "T", 0, -1),
        ])
        disks.append([
            active("R", bank, 2, 1), active("Q", bank, 2, -1),
            spacer("T" if bank else "S", 1, 1),
            spacer("S" if bank else "T", 1, -1),
        ])

    lengths = []
    ends = []
    for disk in disks:
        for a, b in zip(disk, disk[1:] + disk[:1]):
            result, length = first_return(a)
            assert result == b, (a, b, result)
            lengths.append(length)
            ends.append(a)
    assert len(ends) == len(set(ends)) == 44
    return max(lengths)


if __name__ == "__main__":
    length = check()
    print(f"Checked all 44 signed height ends. Longest return traverses {length} corners.")
