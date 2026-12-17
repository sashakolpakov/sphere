"""Compute the first returns with the exterior root left as a formal letter."""

from unittest.mock import patch

import verify_private_height_meridian_tracks as private


def append(word, letter):
    if word and word[-1] == letter.swapcase():
        return word[:-1]
    if letter in "pP" and word and word[-1] == letter:
        return word[:-1] + letter.swapcase()
    return word + letter


def move(address, role, forward=True):
    phase, word = address
    if not role:
        return address
    if role == "K":
        return (phase + (1 if forward else -1)) % 3, word
    if role == "D":
        letter = "d" if phase == 0 else "P"
        return phase, append(word, letter if forward else letter.swapcase())
    assert role == "A"
    if forward:
        phase, word = move(address, "D")
        return phase, append(word, "P")
    return move((phase, append(word, "p")), "D", False)


def check():
    # p means pi with p^3=1; d is the unspecified exterior state root.
    initial = (0, 0, 2, (0, ""))
    with patch.object(private, "move", move):
        big = private.trace(initial, 17)
        assert big[-1] == (0, 0, 2, (0, "pDD"))
        first = private.trace(private.other_end(initial), 31)
        second = private.trace(private.other_end(first[26]), 31)
        third = private.trace(private.other_end(first[3]), 31)
        assert all(c[0] == c[-1] for c in (first, second, third))
        assert second[28] == (1, 0, 2, (0, "p"))
        assert third[5] == (1, 0, 2, (0, "P"))
        assert private.other_end(second[23]) == third[8]
        assert move(first[26][-1], "A") == (0, "")
        assert move(second[23][-1], "A") == (0, "p")


if __name__ == "__main__":
    check()
    print("Verified the numerical return and the three symbolic private sectors.")
