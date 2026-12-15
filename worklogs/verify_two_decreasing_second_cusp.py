"""Verify the two-subsequence construction by exact uncancelled prefix words."""

from itertools import permutations
from math import comb

from verify_fixed_boundary_guarded_fillings import filling_data
from verify_second_guarded_filling import presentation


def two_subsequences(pi):
    """Put a token on the page given by the increasing length ending there."""
    lengths = []
    for i, x in enumerate(pi):
        length = 1 + max((lengths[j] for j in range(i) if pi[j] < x), default=0)
        if length > 2:
            return None
        lengths.append(length)
    return lengths


def local_phase(pi, pages):
    rows, _, ref = filling_data(pi)
    p = len(ref)//2
    a = rows[2][:p]
    phase = list(range(2*p))
    for i, page in enumerate(pages):
        u, v, w = 2*i, 2*i+1, 2*len(pi)+pi[i]
        for side in range(2):
            sites = [4*position+2+side for position in (u, v, w)]
            for site in sites:
                output = a[site]
                if side == 2-page:
                    if output == sites[0]:
                        output = sites[2]
                    elif output == sites[2]:
                        output = sites[0]
                phase[p+site] = p+output
    return tuple(phase)


if __name__ == "__main__":
    for g in range(1, 7):
        count = 0
        for pi in permutations(range(g)):
            pages = two_subsequences(pi)
            if pages is None:
                continue
            phase = local_phase(pi, pages)
            group, *_ = presentation(pi, lambda *_: phase, pivot=0)
            assert group.countGenerators() == 0
            count += 1
        assert count == comb(2*g, g)//(g+1)
        print("genus parameter", g, "verified partner orders", count, flush=True)
