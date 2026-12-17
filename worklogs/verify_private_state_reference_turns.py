"""Trace all six marked old sectors through the two based reference links."""

from verify_private_height_meridian_tracks import OCCURRENCES, TABLE, append_index, move


def entry(flag):
    return TABLE[divmod(flag, 4)]


PORTS = {flag for flag in range(60) if entry(flag)[0] is None}
SITES = {label: [4*square+slot for slot, square in values]
         for label, values in OCCURRENCES.items()}


def rotate(flag, address, orientation):
    label, phase = entry(flag)
    if label is None:
        return flag, address
    group = SITES[label]
    target = group[(group.index(flag)+orientation) % len(group)]
    return target, move(move(address, phase), entry(target)[1], False)


def port_step(flag, address, flip, orientation):
    while True:
        if orientation == 1:
            flag, address = rotate(flag ^ flip, address, 1)
        else:
            flag, address = rotate(flag, address, -1)
            flag ^= flip
        if flag in PORTS:
            return flag, address


def named_chart(start, side):
    reached = {0: start}
    queue = [0]
    for flag in queue:
        for flip in (1, 3):
            for direction in (1, -1):
                nxt, address = port_step(flag, reached[flag], flip, direction)
                if nxt not in reached:
                    queue.append(nxt)
                    reached[nxt] = address
    queue = list(reached)
    for flag in queue:
        address = reached[flag]
        for nxt, dest in (rotate(flag, address, 1), rotate(flag, address, -1),
                          (flag ^ side, address)):
            if nxt not in reached:
                queue.append(nxt)
                reached[nxt] = dest
    return reached


def check():
    slots = [(0, 3, 'Q'), (6, 2, 'Q'), (12, 2, 'Q'),
             (7, 3, 'A'), (11, 3, 'A'), (7, 1, 'A')]
    for side, expected in ((1, ['s', '', '', '', '', 's']),
                           (3, ['', '', 's', 's', '', ''])):
        charts = [named_chart((bank, phase, ''), side)
                  for bank in 'AQR' for phase in range(3)]
        result = []
        for square, slot, bank in slots:
            flag = 4*square+slot
            word, = [c[flag][2] for c in charts if c[flag][:2] == (bank, 1)]
            reference_word = word.replace('s', '').replace('S', '')
            result.append(append_index(word[::-1].swapcase(), reference_word))
        assert result == expected

    # h_Q = c^-1 b^-1. Xor-3 at the first turn means the first slot
    # has negative sign. The six-slot word freely reduces to the identity.
    raw = [(-3,-2), (-3,), (2,), (2,3), (), (-3,-2)]
    stack = []
    for i, word in enumerate(raw):
        signed = [-s for s in reversed(word)] if i % 2 == 0 else word
        for s in signed:
            if stack and stack[-1] == -s:
                stack.pop()
            else:
                stack.append(s)
    assert not stack
    print('Both symbolic numerical registers and the physical six-term word agree.')


if __name__ == '__main__':
    check()
