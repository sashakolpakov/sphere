"""Compare the based names of the same native neutral sector at the two poles."""

from itertools import product

from verify_private_height_meridian_tracks import TABLE, append_index, move
from verify_private_state_reference_turns import named_chart


def sector_labels(side):
    labels = {}
    for bank, phase in product("AQR", range(3)):
        start = bank, phase, ""
        for flag, address in named_chart(start, side).items():
            label, transport = TABLE[divmod(flag, 4)]
            if label not in (3, 7, 0, 4, 10, 11, 13):
                continue
            physical_bank, physical_phase, word = move(address, transport)
            height_address = move(address, transport)
            if label in (4, 10, 11):
                height_address = move(height_address, "A")
            if label not in (3, 7) and height_address[0] != "A":
                continue
            # Set the physical edge index to an arbitrary i. The inverse of its
            # displacement gives the chart's starting index. The reference
            # displacement for the same path then supplies the sector name.
            ref = word.replace("s", "").replace("S", "")
            key = flag, label, physical_bank, physical_phase
            value = append_index(word[::-1].swapcase(), ref)
            assert key not in labels
            labels[key] = value
    return labels


if __name__ == "__main__":
    first, second = (sector_labels(side) for side in (1, 3))
    assert first == second
    literal = [key for key in first if key[1] in (3, 7)]
    assert len(literal) == 36
    print(
        f"Both based views agree on all {len(literal)} original neutral sector types "
        f"and all {len(first) - len(literal)} ordinary sectors giving an A-height."
    )
