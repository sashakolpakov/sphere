# A twenty-tetrahedron unknot seed with a primitive spherical double cover

There is a contracted native triangulation of S³ with twenty tetrahedra and an
embedded four-edge polygon through its four true vertices such that its double
branched cover is a simple contracted S³ on forty tetrahedra, with no nontrivial
two- or four-edge cut. The data below are exact. The
[standalone verifier](verify_primitive_cyclic_branch_seed.py) checks the face
curvatures, all four planar residues, explicit elementary group eliminations,
and the complete double-cover subset cut criterion. Regina supplies an
additional independent sphere-recognition check.

This is one certified seed, not a census or a superexponential counted family.

## The base table and the branch polygon

On black and white slots 0 through 9, the four black-to-white matchings are

```
p0 = [0,1,2,3,4,5,6,7,8,9]
p1 = [6,8,4,7,2,9,0,3,1,5]
p2 = [3,5,0,9,1,7,4,6,2,8]
p3 = [9,3,8,5,7,1,6,4,2,0].
```

Glue each paired colour-c facet by the colour-preserving affine map. For a
palette (a,b), list its black circuit as a cycle of p_b^{-1}p_a. Its associated
primal edge has the two complementary vertex colours. Select these four edges:

| Primal endpoints | Dual palette | Black circuit |
| --- | --- | --- |
| 0,1 | 2,3 | (8) |
| 1,2 | 0,3 | (6) |
| 2,3 | 0,1 | (0,6) |
| 3,0 | 1,2 | (1,9) |

All four omitted-colour residues are connected spheres, so there is exactly
one true vertex of each colour. The chosen edges therefore form an embedded
polygon 0–1–2–3–0. At each vertex the two germs have different neighbour
colours, hence distinct directions; an arc through two distinct points of a
spherical vertex link is locally unknotted. Thus this is a tame knot, rather
than a loop specified only in a quotient presentation. The first two rows of
the table are the only dual bigons in the entire base, and both are selected.

The base isomorphism signature is

```
uLvwPvALALPQPQcbehfkjnolrrqqrssttstqaaaaaaaaaaaaaaaaaaaaa
```

## Integral meridional voltages

Orient each dual edge from its black end to its white end, and give its four
colour rows these integer voltages:

```
v0 = [ 0, 0, 0, 0, 0, 0, 0, 0, 0, 0]
v1 = [-1, 0, 0, 1, 0,-1, 0,-1, 0, 1]
v2 = [-1, 1, 1,-1, 0, 1,-1,-1, 0, 1]
v3 = [-1,-1, 1, 1, 1, 0,-1,-1,-1, 1].
```

For a black circuit O of p_b^{-1}p_a, its oriented voltage sum is

    sum_(x in O) (v_a(x) - v_b(x)).

Among the twenty-four primal edges, this is zero except at the four selected
ones. In the order (01,(0,6)), (03,(6)), (12,(1,9)), (23,(8)), the nonzero sums
are +1,+1,-1,+1. These assertions are literal integer equalities, not only
congruences modulo two.

For every d>=2 define the lifted matchings on the 10d black and white slots by

    P_c(x,t) = (p_c(x), t+v_c(x) mod d).

This gives the cyclic cover of the complement with each meridian of the
polygon mapping to a generator of Z/d, completed by the full branching over
that polygon. Every unselected primal edge is unbranched; a selected edge has
one lifted edge of branching index d. Each base vertex link is S² with exactly
two branch points, so its completed lift is one S². Consequently every lift
is contracted and is a closed orientable 3-manifold. In particular the formula
does not add unexamined branching at the vertices.

Every lift for d>=2 is simple. A parallel pair could only lie over a base
bigon. Its voltage difference is +1 or -1, so its two white endpoints are
different modulo d. All other base pairs already have distinct white targets.

## A short independent sphere certificate for the double cover

The verifier first checks that all four three-colour residues are connected
and have Euler characteristic two, both downstairs and upstairs. In the
connected colour-0,1,2 sphere anchor, contracting its two-complex gives one
generator x_i per colour-3 edge, and positive relators read on the cycles of
p_c^{-1}p_3, for c=0,1,2. This is the full native fundamental-group presentation,
as in the [anchored presentation proof](one-colour-sphere-switch-action.md#the-full-positive-presentation-in-the-rooted-anchor).

For the double cover use generators 1 through 20, where the generator at
(x,t) is 2x+t+1. Here is an elementary elimination sequence. Each listed
relation is its word *after all preceding substitutions and free reductions*;
a negative number denotes an inverse. The designated generator occurs exactly
once, so deleting that relation and solving for that generator is a valid
Tietze move.

| Eliminate | Relation |
| --- | --- |
| 1 | 1,20 |
| 2 | 2,19 |
| 5 | 5,18 |
| 6 | 6,17 |
| 9 | 9,16 |
| 10 | 10,15 |
| 13 | 13,14 |
| 18 | -18,19 |
| 17 | -17,20 |
| 11 | -16,11 |
| 12 | -15,12 |
| 14 | -14,15 |
| 15 | 15,16 |
| 19 | 20,19 |
| 3 | 3,8,16 |
| 4 | 4,7,-16 |
| 8 | -16,-8,-16,-20 |
| 16 | 16 |
| 7 | 7 |
| 20 | -20 |

All remaining relations freely reduce to empty. Downstairs the same algorithm
eliminates generators in order 7,8,5,6,9,3,2,4,1,10, each by a singleton relation
at its time of elimination. Thus both actual closed orientable manifolds are
simply connected, and Poincaré identifies them as S³. The proof needs only
these finite tables and substitutions; numerical geometric recognition is not
involved.

The double-cover signature is

```
OvvLzLvvAwALPPwvAwPMQQQAwQQkfgjpropqxvqwrzDFBICDFJCJCEBKHHKBLMLNMNMNLaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa
```

It follows from the double-cover case of the Smith theorem that the branch
polygon is an unknot. Hence the displayed integer-voltage construction gives
S³ for **every** d>=2, with exactly 20d tetrahedra. For a primary reference to
the unknot detection implication, Cornwell–Ng–Sivek, Theorem 3.1, proves that
the double branched cover of a nontrivial knot has a nontrivial SO(3)
representation of its fundamental group:
[Algebraic & Geometric Topology 16 (2016), p.810](https://msp.org/agt/2016/16-2/agt-v16-n2-p06-p.pdf#page=14).
The classical reference is Morgan–Bass, eds.,
[The Smith Conjecture (1984)](https://books.google.com/books?id=sXcwg4zi1_EC).

## Exact double-cover primitivity check

The double cover has twenty black slots. For every black subset U of size
between two and eighteen the verifier computes

    sum_y min(m_y(U), 4-m_y(U)),
    m_y(U) = number of colours c with y in P_c(U).

This is the minimum edge boundary over all choices of the white shore. The
code uses complementation to fix the last black slot outside U, leaving
524267 actual subsets. Every value is at least six. Simplicity separately
handles the singleton, co-singleton, and empty black cases, proving that every
four-edge cut isolates one chamber and no two-edge cut exists. The result is
a complete finite verification, not a sample of cuts.

Run, with Regina installed,

```
PYTHONPATH=/tmp/tetra-regina-runtime /Users/sasha/.venvs/global/bin/python \
  worklogs/verify_primitive_cyclic_branch_seed.py \
  --output-dir /tmp/primitive-cyclic-branch-independent
```

The output directory is an argument, permitting independent concurrent runs.
The JSON report contains all twenty-four curvatures, both full matching
tables, the initial group relators and every Tietze substitution, and the cut
minimum with a witness shore. The all-degree small-cut implication is a
separate covering theorem; the certificate supplied here establishes its
primitive-double-cover hypothesis.
