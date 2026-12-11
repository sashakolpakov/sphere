"""Compare corner interval bases to independently traced portal boundary cycles."""

from collections import defaultdict
from itertools import combinations, permutations

from verify_common_band_gap_spines import face_paths
from verify_mixed_band_cut_spines import corner_cycles
from verify_multiband_green_paths import ordered_slots
from verify_two_face_portal_word_certificates import dynamic_certificate, fill_faces


def insert(pivots, vector):
    while vector:
        key = vector.bit_length()
        if key not in pivots:
            pivots[key] = vector
            return True
        vector ^= pivots[key]
    return False


def interval_edges(order, rows, chords):
    """Read each band only through its terminal incidence in the chord diagram."""
    band = {p: b for b in order for p in rows[b]}
    cuts = defaultdict(int)
    for j, (p, q) in enumerate(chords):
        cuts[band[p]] ^= 1 << j
        cuts[band[q]] ^= 1 << j
    total = sum(1 << b for b in order)
    seen_bands = separating = 0
    corners = []
    for b in order:
        seen_bands ^= 1 << b
        separating ^= cuts[b]
        corners.append((b, min(seen_bands, total ^ seen_bands), separating))
    assert separating == 0
    for (b, x, p), (c, y, q) in combinations(corners, 2):
        yield (p ^ q).bit_count(), x ^ y, b, c


def minimum_basis(orders, rows, chords):
    pivots, prices = {}, []
    options = [
        (w, v)
        for f, order in enumerate(orders)
        for w, v, _, _ in interval_edges(order, rows, chords[f])
    ]
    for w, v in sorted(options):
        if insert(pivots, v):
            prices.append(w)
    assert len(prices) == len(rows) - 1
    return prices


def audit(orders, rows, chords):
    # Closing a face arc using the physical boundary of the whole handle surface
    # gives a vector in the even band-chain space of the two-vertex ribbon graph.
    (rim,) = corner_cycles(orders)
    boundary_prefix = {}
    state = 0
    for j, corner in enumerate(rim):
        boundary_prefix[corner] = state
        state ^= 1 << rim[(j + 1) % len(rim)][1]
    assert state == 0
    paths = face_paths(orders, rows, chords)
    independent = [{}, {}]
    options = []
    for f, order in enumerate(orders):
        for cost, dual, b, c in interval_edges(order, rows, chords[f]):
            kb, kc = (0, 0) if f else (len(rows[b]), len(rows[c]))
            assert cost == (paths[f][b][kb] ^ paths[f][c][kc]).bit_count()
            direct = boundary_prefix[f, b] ^ boundary_prefix[f, c]
            assert direct.bit_count() % 2 == 0
            options.append((cost, dual, direct))
    prices = []
    for cost, dual, direct in sorted(options):
        yes = insert(independent[0], dual)
        assert yes == insert(independent[1], direct)
        if yes:
            prices.append(cost)
    assert prices == minimum_basis(orders, rows, chords)
    return prices


if __name__ == "__main__":
    checked = 0
    for h in range(1, 7):
        for outer in permutations(range(1, h + 1)):
            orders = ordered_slots(tuple(range(1, h + 1)), outer)
            rows, chords = fill_faces(orders, dynamic_certificate(outer))
            audit(orders, rows, chords)
            checked += 1
    print(f"{checked} full two-face interval bases match traced boundary cycles")
