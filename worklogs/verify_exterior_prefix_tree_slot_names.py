"""Read the tested-address part of every based ordinary name for the I/J trees."""

from collections import defaultdict
from unittest.mock import patch

import verify_private_state_reference_turns as chart


def reduce_moves(word):
    # p has order three. d is an unrestricted exterior state root.
    stack = []
    for item in word:
        if stack and stack[-1] == item.swapcase():
            stack.pop()
        elif item in "pP" and stack and item == stack[-1]:
            stack[-1] = item.swapcase()
        else:
            stack.append(item)
    return "".join(stack)


def move(address, phase, forward=True):
    f, w = address
    if not phase:
        return address
    if phase == "K":
        return (f + (1 if forward else -1)) % 3, w
    root = "d" if f == 0 else "P"
    suffix = root if phase == "D" else root + "P"
    assert phase in ("D", "A")
    if not forward:
        suffix = suffix[::-1].swapcase()
    return f, reduce_moves(w + suffix)


def names(side, phase):
    by_type = defaultdict(set)
    for f in range(3):
        for flag, start in chart.named_chart((f, ""), side).items():
            e, offset = chart.entry(flag)
            if e is None:
                continue
            g, w = move(start, offset)
            if g == phase:
                by_type[e].add(w[::-1].swapcase())
    result = []
    for e in range(14):
        (word,) = by_type[e]
        result.append(word or "1")
    return result


def invert(word):
    return tuple(-s if abs(s) == 1 else s for s in reversed(word))


def reduce_height(word):
    result = []
    for s in word:
        if result and invert((s,))[0] == result[-1]:
            result.pop()
        else:
            result.append(s)
    return tuple(result)


def private_marks():
    result = defaultdict(set)
    heights = ((), (1,), (-1,))
    states = ((2, 1), (-1, 2), (2,))
    for side in (1, 3):
        loc = names(side, 1)
        for j in range(3):
            h, z, u = heights[j], states[j], heights[(j + 1) % 3]
            words = (
                h,
                z,
                reduce_height(u + invert(z)),
                (),
                u,
                z,
                reduce_height(h + z),
                (),
                z,
                invert(z),
                u,
                invert(u),
                z,
                h,
            )
            for e, word in enumerate(words):
                if not word:
                    continue
                true_name = (j + loc[e].count("p") - loc[e].count("P")) % 3
                value = word if side == 3 else invert(word)
                result[value].add("AQR"[true_name])
    return dict(result)


if __name__ == "__main__":
    with patch.object(chart, "move", move):
        assert names(1, 0) == "p d dd d d d d dP d p d dP d p".split()
        assert names(3, 0) == "1 p dP d dP p 1 dP dd d dP d p 1".split()
        for side in (1, 3):
            assert names(side, 1) == names(side, 2)
        labels = private_marks()
        assert {w for w, marks in labels.items() if marks == set("AQ")} == {
            (1,),
            (2, 1),
            (2,),
        }
        assert {w for w, marks in labels.items() if marks == set("R")} == {
            (-1,),
            (-1, 2),
            (-1, 2, 1),
        }
        assert len(labels) == 6
    print("Checked all fourteen ordinary types on each pole and each phase.")
