"""Compare connected counts of complete link lists against face-pairing enumeration."""
from collections import Counter
import sys

from dessin_census import cusp_cycles, rooted_maps
from face_pairing_census import (
    canonical_link,
    count_cycles,
    dual_pairing_reps,
    gluings,
    link_perms,
    triangulation_code,
)
from link_completion_sat import count
from marked_cosets import orbit_list


def planar_profile(b, t):
    codes = []
    for component in orbit_list(b, t):
        label = {x: i for i, x in enumerate(component)}
        rot = [label[b[x]] for x in component]
        side = [label[t[x]] for x in component]
        if 6 * count_cycles([rot[j] for j in side]) - len(component) != 12:
            return None
        codes.append(canonical_link(rot, side))
    return tuple(sorted(codes))


def encode(b, t):
    order = [x for i in range(len(t)) if i == min(i, b[i], b[b[i]])
             for x in (i, b[i], b[b[i]])]
    label = {x: i for i, x in enumerate(order)}
    return tuple(label[t[x]] for x in order)


def verify(n):
    seen = set()
    examples = {}
    expected = Counter()
    for pairs in dual_pairing_reps(n):
        for gluing in gluings(n, pairs):
            b, t = link_perms(gluing)
            profile = planar_profile(b, t)
            if profile is None:
                continue
            code = triangulation_code(gluing, allow_reflection=False)
            if code in seen:
                continue
            seen.add(code)
            expected[profile] += 1
            if profile not in examples:
                examples[profile] = encode(b, t)
    for profile, t in examples.items():
        assert count(t)[1] == expected[profile]
    several = sum(len(profile) > 1 for profile in examples)
    print(f"N={n}: {len(examples)} complete lists, {several} with several links, "
          f"{len(seen)} oriented triangulations.")


def verify_disconnected_case():
    wanted = {(1, 1, 5, 5), (2, 2, 4, 4)}
    links = {}
    for t in rooted_maps(1):
        sizes = tuple(sorted(map(len, cusp_cycles(t))))
        if sizes in wanted:
            links.setdefault(sizes, t)
    first, second = (links[key] for key in sorted(wanted))
    assert count(first)[0] and count(second)[0]
    combined = first + tuple(y + len(first) for y in second)
    assert count(combined) == (0, 0)
    print("Verified a link list that extends only to disconnected triangulations.")


if __name__ == "__main__":
    for n in map(int, sys.argv[1:] or [1, 2, 3]):
        verify(n)
    verify_disconnected_case()
