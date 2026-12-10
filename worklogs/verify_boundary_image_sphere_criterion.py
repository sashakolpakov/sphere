"""Exact free-group checks for the two boundary-image sphere criteria.

Run with standard Python and assertions enabled:
    python3 -B worklogs/verify_boundary_image_sphere_criterion.py

Words use signed integers 1,...,rank. ``boundary_words`` must be the
ACTUAL images of generators of the connected complementary surface F.
The caller must supply the geometric prerequisites: an ACTUAL connected
nonorientable rank-r handlebody W, pi_1(W)=F_rank in the given
basis, disjoint one-sided seam bands, their actual core words, and the
literal oriented-mirror construction. Arbitrary words do not certify
embedded curves, a boundary surface, or a triangulation.

The fold checks are exact Stallings subgroup computations. The geometric
theorems give normal generation automatically when the boundary image is
P with k=r seams, or P+ with k=r+1 seams, respectively. For orientable F, the independent
integer presentation computes the order of the central cyclic quotient;
the signed-sum formula is then checked against it. No native 3D or sphere
recognition is performed here.

The geometric fixture families are boundary sums of twisted solid tori
and twisted interval bundles over planar surfaces with an even number of
cuffs and odd interval monodromy at every cuff. Nielsen changes only
change their free-group coordinates. Other fixtures test algebra only.
"""

from collections import Counter, deque
from itertools import combinations, product
from math import comb, gcd

from verify_order_two_product_tree_fillings import determinant


def reduce_word(word):
    out = []
    for letter in word:
        if out and out[-1] == -letter:
            out.pop()
        else:
            out.append(letter)
    return tuple(out)


def inverse_word(word):
    return tuple(-letter for letter in reversed(word))


def substitute(word, images):
    return reduce_word(
        letter
        for old in word
        for letter in (images[old - 1] if old > 0 else inverse_word(images[-old - 1]))
    )


def check_words(rank, words):
    if rank < 1:
        raise ValueError("A nonorientable free half has positive rank")
    if any(not isinstance(x, int) or x == 0 or abs(x) > rank for w in words for x in w):
        raise ValueError(
            "Word letters must be nonzero integers of absolute value <= rank"
        )


def character(word, orientation):
    return sum(orientation[abs(x) - 1] for x in word) % 2


def exponent_vector(word, rank):
    answer = [0] * rank
    for x in word:
        answer[abs(x) - 1] += 1 if x > 0 else -1
    return tuple(answer)


def stallings(rank, words):
    """Return the canonical rooted folded inverse graph as adjacency rows.

    Columns have labels 1,...,rank,-1,...,-rank; -1 means a missing edge.
    The based tail, when present, is retained. No unbased conjugacy quotient
    is taken: the image of the ACTUAL based inclusion is needed.
    """
    words = tuple(tuple(w) for w in words)
    check_words(rank, words)
    words = tuple(reduce_word(w) for w in words)
    parents, edges = [0], []

    def new_vertex():
        vertex = len(parents)
        parents.append(vertex)
        return vertex

    def find(vertex):
        while parents[vertex] != vertex:
            parents[vertex] = parents[parents[vertex]]
            vertex = parents[vertex]
        return vertex

    for word in words:
        vertex = 0
        for index, label in enumerate(word):
            target = 0 if index == len(word) - 1 else new_vertex()
            edges.extend(((vertex, label, target), (target, -label, vertex)))
            vertex = target

    while True:
        changed, targets = False, {}
        for start, label, end in edges:
            key, target = (find(start), label), find(end)
            if key not in targets:
                targets[key] = target
            else:
                old = find(targets[key])
                if old != target:
                    parents[target] = old
                    changed = True
        if not changed:
            break

    adjacency = {}
    for start, label, end in edges:
        key, target = (find(start), label), find(end)
        assert key not in adjacency or adjacency[key] == target
        adjacency[key] = target
    labels = (*range(1, rank + 1), *range(-1, -rank - 1, -1))
    root = find(0)
    names, queue, rows = {root: 0}, deque([root]), []
    while queue:
        vertex, row = queue.popleft(), []
        for label in labels:
            target = adjacency.get((vertex, label))
            if target is None:
                row.append(-1)
            else:
                if target not in names:
                    names[target] = len(names)
                    queue.append(target)
                row.append(names[target])
        rows.append(tuple(row))
    result = tuple(rows)
    for start, row in enumerate(result):
        for column, end in enumerate(row):
            if end >= 0:
                assert result[end][(column + rank) % (2 * rank)] == start
    return result


def accepts(graph, word):
    rank, vertex = len(graph[0]) // 2, 0
    for label in word:
        column = label - 1 if label > 0 else rank - label - 1
        vertex = graph[vertex][column]
        if vertex < 0:
            return False
    return vertex == 0


def parity_basis(orientation):
    """Schreier basis for ker(w:F_rank -> C2), with one odd transversal."""
    if (
        not orientation
        or any(x not in (0, 1) for x in orientation)
        or not any(orientation)
    ):
        raise ValueError("The orientation character must be nonzero and binary")
    pivot = orientation.index(1) + 1
    representatives = ((), (pivot,))
    answer = []
    for sheet in range(2):
        for generator, value in enumerate(orientation, 1):
            word = reduce_word(
                representatives[sheet]
                + (generator,)
                + inverse_word(representatives[sheet ^ value])
            )
            if word:
                answer.append(word)
    assert len(answer) == 2 * len(orientation) - 1
    return tuple(answer)


def image_type(orientation, words):
    rank = len(orientation)
    parity_basis(orientation)  # Validate the character even on empty input.
    graph = stallings(rank, words)
    full = (tuple(0 for _ in range(2 * rank)),)
    parity = tuple(
        tuple(v ^ bit for bit in (*orientation, *orientation)) for v in (0, 1)
    )
    kind = "P" if graph == full else "P_plus" if graph == parity else "proper_target"
    return kind, graph


def central_filling_order(orientation, seams, signs):
    """Order of the CYCLIC quotient, conditional on normal generation.

    In E_ab use generators u_j=(x_j,w_j) and z=(1,2). A filling row is
    (exponent_vector(b_i), (epsilon_i - w.exponent_vector(b_i))/2).
    The gcd of full-size minors is its order; 0 denotes an infinite group.
    Cyclicity is supplied by normal generation, not by this determinant.
    """
    rank = len(orientation)
    check_words(rank, seams)
    if len(signs) != len(seams) or any(x not in (-1, 1) for x in signs):
        raise ValueError("One sign +/-1 is required per seam")
    rows = []
    for seam, sign in zip(seams, signs):
        vector = exponent_vector(seam, rank)
        signed_period = sum(x * y for x, y in zip(vector, orientation))
        if signed_period % 2 != 1:
            raise ValueError("Every retained seam must be one-sided")
        rows.append((*vector, (sign - signed_period) // 2))
    order = 0
    for minor in combinations(rows, rank + 1):
        order = gcd(order, abs(determinant(minor)))
    return order


def check_criterion(
    orientation,
    boundary_words,
    seams,
    *,
    complement_orientable,
    boundary_signs=None,
):
    """Return exact algebra checks, conditional on the module prerequisites.

    In the orientable case boundary_signs records whether each oriented
    boundary of F maps to b_i^2 or b_i^-2; defaults to coherent + signs.
    The caller supplies these peripheral orientations from the geometry.
    Counts use binomial arithmetic with O(k) histogram entries; this
    reusable function never enumerates the 2^k signed fillings.
    """
    rank, count = len(orientation), len(seams)
    check_words(rank, seams)
    if not count or any(character(w, orientation) != 1 for w in seams):
        raise ValueError("Retained seam cores must be nonempty and one-sided")
    kind, graph = image_type(orientation, boundary_words)
    image_ok = kind == ("P_plus" if complement_orientable else "P")
    count_ok = count == rank + int(complement_orientable)
    result = {
        "boundary_image": kind,
        "folded_vertices": len(graph),
        "image_condition": image_ok,
        "seam_count_condition": count_ok,
        "geometric_prerequisites_checked": False,
    }
    if not (image_ok and count_ok):
        return result
    if not complement_orientable:
        result["conditional_sphere_choices"] = 2**count
        return result
    sigma = (1,) * count if boundary_signs is None else tuple(boundary_signs)
    if len(sigma) != count or any(x not in (-1, 1) for x in sigma):
        raise ValueError("Invalid oriented cuff signs")
    if count % 2 or count != rank + 1:
        raise ValueError("Incompatible with the orientable-F free-half hypotheses")
    vectors = [exponent_vector(w, rank) for w in seams]
    if any(sum(s * v[j] for s, v in zip(sigma, vectors)) for j in range(rank)):
        raise ValueError("The actual oriented surface boundary relation is missing")
    histogram = Counter()
    for positive_count in range(count + 1):
        histogram[abs(positive_count - count // 2)] += comb(count, positive_count)
    successes = 2 * comb(count, count // 2 + 1)
    assert histogram[1] == successes
    result["conditional_sphere_choices"] = successes
    result["cyclic_order_histogram_zero_means_infinite"] = dict(
        sorted(histogram.items())
    )
    return result


def coordinate_images(orientation):
    """An explicit automorphism from all-odd coordinates to this character."""
    pivot = orientation.index(1) + 1
    images = tuple((i,) if bit else (pivot, i) for i, bit in enumerate(orientation, 1))
    inverse = tuple(
        (i,) if bit else (-pivot, i) for i, bit in enumerate(orientation, 1)
    )
    for generator in range(1, len(orientation) + 1):
        assert substitute(images[generator - 1], inverse) == (generator,)
        assert substitute(inverse[generator - 1], images) == (generator,)
        assert character(images[generator - 1], orientation) == 1
    return images


def regressions():
    counts = Counter()
    histograms = {}

    def compare_signed_presentations(orientation, seams, sigma, expected_histogram):
        observed = Counter()
        for signs in product((-1, 1), repeat=len(seams)):
            order = central_filling_order(orientation, seams, signs)
            assert order == abs(sum(s * e for s, e in zip(sigma, signs))) // 2
            observed[order] += 1
            counts["central_signed_presentations_checked"] += 1
        assert dict(sorted(observed.items())) == expected_histogram

    for rank in range(1, 7):
        for orientation in product((0, 1), repeat=rank):
            if not any(orientation):
                continue
            basis = parity_basis(orientation)
            kind, graph = image_type(orientation, basis)
            assert kind == "P_plus"
            assert image_type(orientation, basis[:-1])[0] != "P_plus"
            assert (
                stallings(
                    rank, tuple(reversed(basis)) + tuple(map(inverse_word, basis))
                )
                == graph
            )
            for length in range(4):
                for word in product(
                    (*range(1, rank + 1), *range(-1, -rank - 1, -1)), repeat=length
                ):
                    assert accepts(graph, word) == (character(word, orientation) == 0)
                    counts["parity_membership_checks"] += 1
            images = coordinate_images(orientation)
            # Genuine boundary-sum family: F has crosscap cores x_i and
            # r-1 boundary generators x_r^-2,...,x_2^-2 in suitable basings.
            boundary = tuple((i,) for i in range(1, rank + 1)) + tuple(
                (-i, -i) for i in range(rank, 1, -1)
            )
            seams = tuple((i,) for i in range(1, rank + 1))
            result = check_criterion(
                orientation,
                tuple(substitute(w, images) for w in boundary),
                tuple(substitute(w, images) for w in seams),
                complement_orientable=False,
            )
            assert result["conditional_sphere_choices"] == 2**rank
            counts["boundary_sum_fixtures"] += 1
            counts["boundary_sum_conditional_choice_count"] += 2**rank
            if rank % 2 == 0:
                continue
            # Genuine planar-base twisted I-bundle, k=r+1 even and every
            # boundary odd. The horizontal F has image exactly P+.
            boundary = parity_basis((1,) * rank)
            seams = tuple((i,) for i in range(1, rank + 1)) + (tuple(range(-rank, 0)),)
            named_seams = tuple(substitute(w, images) for w in seams)
            result = check_criterion(
                orientation,
                tuple(substitute(w, images) for w in boundary),
                named_seams,
                complement_orientable=True,
            )
            counts["planar_bundle_fixtures"] += 1
            histograms[rank + 1] = result["cyclic_order_histogram_zero_means_infinite"]
            compare_signed_presentations(
                orientation, named_seams, (1,) * (rank + 1), histograms[rank + 1]
            )
            # Reverse alternating cusp orientations; the same material
            # surface now uses the corresponding boundary signs.
            sigma = tuple(1 if i % 2 else -1 for i in range(rank + 1))
            reversed_seams = tuple(
                word if sign == 1 else inverse_word(word)
                for word, sign in zip(named_seams, sigma)
            )
            reversed_result = check_criterion(
                orientation,
                tuple(substitute(w, images) for w in boundary),
                reversed_seams,
                complement_orientable=True,
                boundary_signs=sigma,
            )
            assert reversed_result == result
            counts["reoriented_cuff_fixtures"] += 1
            compare_signed_presentations(
                orientation, reversed_seams, sigma, histograms[rank + 1]
            )

    # This genuine 128-cuff planar-bundle input must not enumerate its
    # signed fillings. Only the subgroup folding and closed-form count run.
    rank = 127
    orientation = (1,) * rank
    seams = tuple((i,) for i in range(1, rank + 1)) + (tuple(range(-rank, 0)),)
    large = check_criterion(
        orientation, parity_basis(orientation), seams, complement_orientable=True
    )
    assert large["conditional_sphere_choices"] == 2 * comb(128, 65)
    assert sum(large["cyclic_order_histogram_zero_means_infinite"].values()) == 2**128
    counts["large_closed_form_cuff_count"] = 128

    # Invalid letters must be rejected BEFORE reduction could erase them.
    for invalid in (((2, -2),), ((0, 0),), ((1, 2, -2, -1),)):
        try:
            stallings(1, invalid)
        except ValueError:
            counts["invalid_unreduced_word_controls"] += 1
        else:
            raise AssertionError("An invalid unreduced word was accepted")

    # Proper subgroup with the wrong index-two character, and an infinite
    # index subgroup of the correct parity group, must both be rejected.
    assert image_type((1, 1), ((1, 1), (2,), (1, 2, -1)))[0] == "proper_target"
    assert image_type((1, 1), ((1, 2),))[0] == "proper_target"
    assert (
        check_criterion((1,), ((1, 1),), ((1,),), complement_orientable=False)[
            "image_condition"
        ]
        is False
    )

    assert not check_criterion(
        (1, 1), ((1,), (2,)), ((1,),), complement_orientable=False
    )["seam_count_condition"]
    counts["rejected_image_or_count_controls"] = 4
    return {
        "status": "PASS",
        "checks": dict(counts),
        "planar_bundle_order_histograms_zero_means_infinite": histograms,
        "scope": "Exact free-group and integer arithmetic; geometric hypotheses are supplied, not recognized.",
    }


if __name__ == "__main__":
    import json

    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    print(json.dumps(regressions(), indent=2))
