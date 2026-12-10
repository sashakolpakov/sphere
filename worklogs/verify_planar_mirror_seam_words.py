"""Exact based-word verifier for a mirror with planar seam complement.

Run: python3 -B worklogs/verify_planar_mirror_seam_words.py

Geometric prerequisites (NOT certified by this program): W is an actual
connected nonorientable compact 3-manifold; the disjoint retained odd
bands have connected planar complement F in its boundary. The words b_i
are their ACTUAL based core words, using one common access tree in F.
With coherent cuff orientations and their boundary order, product b_i^2
is trivial in P = pi_1(W). An arbitrary conjugation of just one supplied
word changes this based input and is not a harmless renaming.

For epsilon_i in {-1,1}, set c_i=b_i^epsilon_i and a=c_1. The filled
group has presentation

    P+ / normal_(P+)(c_i a^-1 : i>1),  P+=ker(w_1:P -> C2).

Here a chosen filling curve is oriented to cross F positively; reversing
the choice reverses its downstairs core word. Planarity is essential:
the cuffs generate pi_1(F). No boundary-image-surjectivity hypothesis is
used. In particular, this is NOT normal closure in P.

The code builds a literal two-sheet Reidemeister--Schreier presentation
for P+, optionally retaining ambient relators. Independently it builds
the HNN cuff relations and the filling words. After the first filling
kills the stable letter, every cuff equalizer is a certified product of
conjugates of the stated q_i=c_i a^-1. Indeed, if r_i=a q_i a^-1,

  c_i^2 (a c_i^2 a^-1)^-1 = [q_i, r_i a^2].

The right-hand conjugator is in P+. This does not assert that r_i dies.
Only certified elementary Tietze eliminations are used to recognize a
trivial, free, or one-generator cyclic group. Unresolved presentations
remain unresolved; a homology determinant is never a triviality test.

Geometric regressions use W=S x I, where S is a disk with r attached
Mobius bands. Standard cores on both pages give planar F. Exchanging
Mobius holes tests nontrivial based words but preserves the unbased core
system. A genuine two-sided twist on the two-crosscap page has
phi_n(x)=x(xy)^n and phi_n(y)=(xy)^-n y. Coherent signs give C_(n^2+1);
top signs (+,-) and bottom signs (-,+) give the trivial group for EVERY
integer n. These are mathematical surface fixtures, not native Regina
triangulations. All geometric hypotheses remain external on user inputs.
"""

import argparse
import json
from collections import Counter
from itertools import product
from math import gcd

from verify_boundary_image_sphere_criterion import (
    character,
    check_words,
    exponent_vector,
    inverse_word,
    parity_basis,
    reduce_word,
    substitute,
)
from verify_order_two_product_tree_fillings import determinant


def power(word, exponent):
    word = tuple(word) if exponent >= 0 else inverse_word(word)
    return reduce_word(word * abs(exponent))


class ParityCover:
    """Two-sheet rose cover, with the first odd generator as tree edge."""

    def __init__(self, orientation):
        self.orientation = tuple(orientation)
        self.basis = parity_basis(self.orientation)
        self.rank = len(self.orientation)
        self.kernel_rank = len(self.basis)
        self.pivot = self.orientation.index(1) + 1
        self.edges = {}
        number = 0
        for sheet in (0, 1):
            for generator in range(1, self.rank + 1):
                if (sheet, generator) == (0, self.pivot):
                    self.edges[sheet, generator] = 0
                else:
                    number += 1
                    self.edges[sheet, generator] = number
        assert number == self.kernel_rank
        for i, word in enumerate(self.basis, 1):
            assert self.rewrite(word) == (i,)

    def rewrite(self, word, sheet=0):
        """Rewrite a CLOSED sheet path, using actual directed edge visits."""
        word = tuple(word)
        check_words(self.rank, (word,))  # Before reduction, including cancellations.
        if sheet not in (0, 1):
            raise ValueError("The starting sheet must be 0 or 1")
        start, output = sheet, []
        for letter in word:
            generator = abs(letter)
            next_sheet = sheet ^ self.orientation[generator - 1]
            if letter > 0:
                edge = self.edges[sheet, generator]
            else:
                edge = -self.edges[next_sheet, generator]
            if edge:
                output.append(edge)
            sheet = next_sheet
        if sheet != start:
            raise ValueError("Only an orientation-even closed path has a kernel word")
        return reduce_word(output)

    def expand(self, word):
        check_words(self.kernel_rank, (word,))
        return substitute(word, self.basis)


def planar_mirror_presentation(orientation, seams, signs, ambient_relators=()):
    """Return the exact quotient and its HNN equalizer certificates.

    Inputs are based words in generators 1,...,len(orientation). Even
    ambient relators may describe a nonfree P; both lifts are retained.
    The result is a conditional geometric conclusion. A false free cuff
    relation is reported, not silently treated as an actual planar F.
    For nonfree P, the program does not solve that boundary word problem.
    """
    cover = ParityCover(orientation)
    seams = tuple(tuple(w) for w in seams)
    ambient_relators = tuple(tuple(w) for w in ambient_relators)
    check_words(cover.rank, (*seams, *ambient_relators))
    if not seams or len(seams) % 2:
        raise ValueError("A connected planar seam complement has positive even k")
    if len(signs) != len(seams) or any(s not in (-1, 1) for s in signs):
        raise ValueError("Supply one sign +/-1 per seam")
    if any(character(w, cover.orientation) != 1 for w in seams):
        raise ValueError("Every seam must be orientation-odd")
    if any(character(w, cover.orientation) for w in ambient_relators):
        raise ValueError("The orientation character must kill every ambient relator")

    cores = tuple(power(w, sign) for w, sign in zip(seams, signs))
    a = cores[0]
    q_ambient = tuple(reduce_word(c + inverse_word(a)) for c in cores)
    q = tuple(cover.rewrite(w) for w in q_ambient)
    assert not q[0]
    lifted = tuple(
        cover.rewrite(relator, sheet)
        for relator in ambient_relators
        for sheet in (0, 1)
    )
    stable = cover.kernel_rank + 1
    hnn, equalizers, certificates = [], [], []
    for c, q_i, q_word in zip(cores, q, q_ambient):
        square = power(c, 2)
        opposite = reduce_word(a + square + inverse_word(a))
        left, right = cover.rewrite(square), cover.rewrite(opposite)
        hnn.append(reduce_word((stable,) + left + (-stable,) + inverse_word(right)))
        equalizer = reduce_word(left + inverse_word(right))
        conjugator_ambient = reduce_word(a + q_word + a)
        # a q a = (a q a^-1) a^2 is orientation-even.
        conjugator = cover.rewrite(conjugator_ambient)
        certificate = reduce_word(
            q_i + conjugator + inverse_word(q_i) + inverse_word(conjugator)
        )
        assert equalizer == certificate
        assert cover.expand(equalizer) == reduce_word(square + inverse_word(opposite))
        equalizers.append(equalizer)
        certificates.append((q_i, conjugator))

    fillings = tuple(reduce_word(w + (stable,)) for w in q)
    assert fillings[0] == (stable,)
    # Literal stable-letter elimination recovers the certified equalizers/q_i.
    kill_stable = tuple((i,) for i in range(1, stable)) + ((),)
    assert tuple(substitute(w, kill_stable) for w in hnn) == tuple(equalizers)
    assert tuple(substitute(w, kill_stable) for w in fillings) == q
    boundary = reduce_word(letter for seam in seams for letter in seam + seam)
    return {
        "rank": cover.kernel_rank,
        "relators": tuple(w for w in (*lifted, *q[1:]) if w),
        "ambient_kernel_relators": lifted,
        "filling_relators": q[1:],
        "hnn_rank": stable,
        "hnn_relators": (*lifted, *hnn, *fillings),
        "equalizer_certificates": tuple(certificates),
        "free_cuff_relation": not boundary if not ambient_relators else None,
        "free_handlebody_seam_count": len(seams) == 2 * cover.rank,
        "geometric_prerequisites_checked": False,
    }


def cyclic_reduce(word):
    word = reduce_word(word)
    while word and word[0] == -word[-1]:
        word = word[1:-1]
    return word


def elementary_group(rank, relators):
    """Certified Tietze elimination only; no heuristic group identification."""
    check_words(rank, relators)
    active = set(range(1, rank + 1))
    relators = [cyclic_reduce(w) for w in relators if cyclic_reduce(w)]
    eliminated = 0
    while True:
        pivot = None
        for index, word in enumerate(relators):
            multiplicities = Counter(map(abs, word))
            candidates = sorted(g for g, count in multiplicities.items() if count == 1)
            if candidates:
                pivot = index, candidates[0]
                break
        if pivot is None:
            break
        index, generator = pivot
        word = relators.pop(index)
        position = next(i for i, x in enumerate(word) if abs(x) == generator)
        prefix, suffix = word[:position], word[position + 1 :]
        replacement = (
            inverse_word(prefix) + inverse_word(suffix)
            if word[position] > 0
            else suffix + prefix
        )
        replacement = reduce_word(replacement)
        images = tuple(
            replacement if g == generator else (g,) for g in range(1, rank + 1)
        )
        assert not substitute(word, images)
        relators = [cyclic_reduce(substitute(w, images)) for w in relators]
        relators = [w for w in relators if w]
        active.remove(generator)
        eliminated += 1
        assert all(abs(x) in active for w in relators for x in w)
    if not relators:
        return {"kind": "trivial" if not active else "free", "rank": len(active)}
    if len(active) == 1:
        order = 0
        for word in relators:
            order = gcd(order, abs(sum(1 if x > 0 else -1 for x in word)))
        return {"kind": "trivial" if order == 1 else "cyclic", "order": order}
    return {
        "kind": "unresolved",
        "rank": len(active),
        "relators": len(relators),
        "eliminated": eliminated,
    }


def square_homology_order(presentation):
    """0 means infinite H1; finite H1 need not be cyclic or trivial pi_1."""
    rank, relators = presentation["rank"], presentation["filling_relators"]
    if presentation["ambient_kernel_relators"] or len(relators) != rank:
        raise ValueError("This control requires a square free-half presentation")
    return abs(determinant(tuple(exponent_vector(w, rank) for w in relators)))


def page_seams(images):
    """Bottom standard cores followed by reversed inverse top cores."""
    rank = len(images)
    return tuple((i,) for i in range(1, rank + 1)) + tuple(
        inverse_word(w) for w in reversed(images)
    )


def hole_exchange(images, index):
    """Actual adjacent Mobius-hole braid; a BASED change of the core system."""
    images = list(images)
    x, y = images[index : index + 2]
    images[index : index + 2] = (y, reduce_word(power(y, -2) + x + power(y, 2)))
    return tuple(images)


def twist_images(exponent):
    a = (1, 2)
    return (
        reduce_word((1,) + power(a, exponent)),
        reduce_word(power(a, -exponent) + (2,)),
    )


def regressions(max_twist):
    totals = Counter()
    # Independent edge traversal/expanded-word checks, including all nonzero
    # characters and negatively oriented generator traversals.
    for rank in range(1, 4):
        alphabet = (*range(1, rank + 1), *range(-1, -rank - 1, -1))
        for orientation in product((0, 1), repeat=rank):
            if not any(orientation):
                continue
            cover = ParityCover(orientation)
            for length in range(5):
                for word in product(alphabet, repeat=length):
                    if character(word, orientation):
                        continue
                    for sheet in (0, 1):
                        representative = () if sheet == 0 else (cover.pivot,)
                        expected = reduce_word(
                            representative + word + inverse_word(representative)
                        )
                        assert cover.expand(cover.rewrite(word, sheet)) == expected
                        totals["two_sheet_path_checks"] += 1

    # Genuine product-page families, with every signed filling inspected.
    standard = []
    for rank in range(1, 6):
        seams = page_seams(tuple((i,) for i in range(1, rank + 1)))
        histogram = Counter()
        for signs in product((-1, 1), repeat=2 * rank):
            p = planar_mirror_presentation((1,) * rank, seams, signs)
            assert p["free_cuff_relation"] and p["free_handlebody_seam_count"]
            group = elementary_group(p["rank"], p["relators"])
            assert group["kind"] in ("trivial", "free")
            bad = sum(signs[i] != signs[-1 - i] for i in range(rank))
            assert group.get("rank", 0) == bad
            assert square_homology_order(p) == (0 if bad else 1)
            histogram[bad] += 1
            totals["standard_signed_geometric_fixtures"] += 1
        assert histogram[0] == 2**rank
        standard.append({"rank": rank, "free_rank_histogram": dict(histogram)})

    # Hole exchanges check basing/cuff order; their unbased cores are unchanged.
    for rank in range(2, 5):
        for schedule in product(range(rank - 1), repeat=3):
            images = tuple((i,) for i in range(1, rank + 1))
            for index in schedule:
                images = hole_exchange(images, index)
            seams = page_seams(images)
            p = planar_mirror_presentation((1,) * rank, seams, (1,) * (2 * rank))
            assert p["free_cuff_relation"]
            assert elementary_group(p["rank"], p["relators"])["kind"] == "trivial"
            totals["based_hole_braid_geometric_fixtures"] += 1

    twist_controls = []
    for n in range(-max_twist, max_twist + 1):
        seams = page_seams(twist_images(n))
        for signs, expected in (((1, 1, 1, 1), n * n + 1), ((1, -1, -1, 1), 1)):
            p = planar_mirror_presentation((1, 1), seams, signs)
            assert p["free_cuff_relation"]
            # In the literal cover basis u=y x^-1, z=x^2, v=x y:
            # coherent signs give u, v^-1(zu)^n, v^-n z^-1. Eliminate
            # u and z to get v^(n^2+1). The contrasting signs give
            # v^-1, v^-n u, v^-n z^-1, which kill v,u,z for every n.
            u, z, v = (1,), (2,), (3,)
            predicted = (
                (u, reduce_word(inverse_word(v) + power(z + u, n)))
                if signs == (1, 1, 1, 1)
                else (inverse_word(v), reduce_word(power(v, -n) + u))
            ) + (reduce_word(power(v, -n) + inverse_word(z)),)
            assert p["filling_relators"] == predicted
            group = elementary_group(p["rank"], p["relators"])
            assert group["kind"] == ("trivial" if expected == 1 else "cyclic")
            if expected > 1:
                assert group["order"] == expected
            assert square_homology_order(p) == expected
            totals["genuinely_changed_page_geometric_fixtures"] += 1
            twist_controls.append({"twist": n, "signs": signs, "group_order": expected})

    # Genuine nonfree-P control: attach one 1-handle BETWEEN the two
    # RP^2 boundary components of RP^2 x I. The boundary is now connected;
    # the two disk complements are joined to an annulus. Its based cores
    # are x and y x y^-1 in P=<x,y | x^2>. Choose y orientation-even.
    # The planar cuff word is R * y R y^-1, R=x^2. Every filling gives Z.
    for signs in product((-1, 1), repeat=2):
        seams, relation = ((1,), (2, 1, -2)), (1, 1)
        assert reduce_word(power(seams[0], 2) + power(seams[1], 2)) == reduce_word(
            relation + (2,) + relation + (-2,)
        )
        p = planar_mirror_presentation((1, 0), seams, signs, (relation,))
        assert elementary_group(p["rank"], p["relators"]) == {
            "kind": "free",
            "rank": 1,
        }
        totals["nonfree_half_geometric_fixtures"] += 1

    # Deliberately unrelated algebraic data: formula identities still hold,
    # but the nontrivial free cuff relation explicitly forbids calling these
    # a planar boundary of the asserted free half.
    algebra = (((1,), (1,)), ((1,), (2,), (1, 2, 1), (2, 1, 2)))
    for seams in algebra:
        rank = max(abs(x) for word in seams for x in word)
        for signs in product((-1, 1), repeat=len(seams)):
            p = planar_mirror_presentation((1,) * rank, seams, signs)
            assert not p["free_cuff_relation"]
            totals["algebra_only_nonboundary_controls"] += 1

    # Normal closure in P+ is strictly weaker than normal closure in P.
    # For x odd and y even, killing y leaves x y x^-1 alive in the
    # free kernel. These intentionally are not planar boundary words.
    cover = ParityCover((1, 0))
    q, odd_conjugate = cover.rewrite((2,)), cover.rewrite((1, 2, -1))
    assert elementary_group(cover.kernel_rank, (q,)) == {"kind": "free", "rank": 2}
    assert elementary_group(cover.kernel_rank, (q, odd_conjugate)) == {
        "kind": "free",
        "rank": 1,
    }
    totals["normal_closure_subgroup_control"] += 1

    # A balanced unimodular presentation with a nontrivial permutation
    # quotient must remain unresolved, never be called a sphere by H1.
    perfect_relators = (
        power((1,), 3) + power((2,), -5),
        power((2,), 5) + power((1, 2), -2),
    )
    assert abs(determinant(tuple(exponent_vector(w, 2) for w in perfect_relators))) == 1
    assert elementary_group(2, perfect_relators)["kind"] == "unresolved"
    permutations = ((1, 2, 0, 3, 4), (3, 4, 1, 2, 0))
    inverses = tuple(tuple(p.index(i) for i in range(5)) for p in permutations)
    for word in perfect_relators:
        image = tuple(range(5))
        for letter in word:
            permutation = (permutations if letter > 0 else inverses)[abs(letter) - 1]
            image = tuple(image[permutation[i]] for i in range(5))
        assert image == tuple(range(5))
    assert permutations[0] != tuple(range(5))
    totals["unimodular_nontrivial_group_control"] += 1

    invalid = (
        lambda: ParityCover((0,)),
        lambda: ParityCover((1,)).rewrite((2, -2)),
        lambda: planar_mirror_presentation((1,), ((2, -2, 1), (-1,)), (1, 1)),
        lambda: planar_mirror_presentation((1,), ((1,), (1, 1)), (1, 1)),
        lambda: planar_mirror_presentation((1,), ((1,), (-1,)), (1, 0)),
        lambda: planar_mirror_presentation((1,), ((1,), (-1,)), (1, 1), ((1,),)),
        lambda: planar_mirror_presentation((1,), ((1,),), (1,)),
    )
    for operation in invalid:
        try:
            operation()
        except ValueError:
            totals["invalid_input_controls"] += 1
        else:
            raise AssertionError("Invalid input was accepted")
    return {
        "status": "PASS",
        "scope": "Exact word certificates and stated surface fixtures; no native 3D recognition",
        "checks": dict(totals),
        "standard_page_families": standard,
        "twisted_page_controls": twist_controls,
    }


def main():
    if not __debug__:
        raise RuntimeError("Run without -O: the regression assertions are required")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--max-twist", type=int, default=5)
    args = parser.parse_args()
    if args.max_twist < 0:
        parser.error("--max-twist must be nonnegative")
    print(json.dumps(regressions(args.max_twist), indent=2))


if __name__ == "__main__":
    main()
