# Literal facial peeling leaves only the residual dipole seeds

This concerns the planar-dipole triple class in PR #1, specifically
`worklogs/planar-dipole-cycle-closure-matching-bound.md` at commit
`efcbf7d16812a0e683c68728a9d65bc6f492d2e6`. It is a statement about a
particular certificate for the facial group, not a bound on all sphere
triangulations or all presentations of the trivial group.

Fix its oriented plane map G=(A,U), with 6n edges and 2n+2 faces.
There are g=n+1 closed cycle triples and g planar face dipoles; the
remaining n-1 triples are open paths. Use the signed facial words from
[the cubic-plane presentation](cubic-plane-edge-triples-and-the-sphere-group.md).

## The balanced raw presentation

The two facial words of a dipole are cyclic inverses. Indeed, its T bands
pair the active face darts in opposite cyclic order, and T reverses the
sign of every closed-cycle letter. Open-path letters are the identity.
Choose one face of each dipole and omit those identity letters. This gives
g generators and g relators, with each generator appearing exactly three
times in total, counting signs and repeated occurrences separately.

The three occurrences of a generator correspond to the three T bands of
its cycle triple. Thus the relator rows containing those occurrences are
exactly the dipoles used by that triple, with multiplicity. Opposite
facial words are automatic here; they do not imply triviality of the
facial group.

## Raw peeling and backward registration

A **raw peeling certificate with k residual rows** consists of distinct
generators x_1,...,x_(g-k) and distinct relators r_1,...,r_(g-k), such that
deleting the letters x_1,...,x_(i-1) from the original word r_i leaves
only occurrences of x_i, whose signed exponent sum is +1 or -1.

The check uses the original words with only these already killed names
deleted. In particular, an adjacent y y^-1 pair belonging to a still-live
generator must remain in the raw word for this check. No substitution
x=w in other surviving names is permitted. Free reductions performed for
some unrelated purpose do not invalidate a certificate that still passes
this original-word check, but they cannot be used to justify its witness
condition.

These are genuine Tietze steps: each r_i proves x_i=1 after the preceding
steps. When k=0 the facial group is trivial, and the existing two-surface
and capping argument gives a sphere. For k>0 this certificate alone makes
no claim about the residual group.

**Registration lemma.** Once T is registered on the k residual dipoles,
the self-adjacent-dipole data and cycle-triple propagation in PR #1 recover
T on every eliminated dipole, without recording the peeling order.

To prove this, scan the witnesses backwards. Earlier witness rows contain
no occurrences of x_i: x_i was still live when those rows were used.
The number of occurrences of x_i in its own row r_i is odd, since their
sum is +1 or -1, and is at most three. There are two cases.

* If that number is three, all three T bands of the cycle x_i belong to
  the dipole r_i. That dipole is self-adjacent: among the three U edges of
  the alternating circuit, one must join its two mate faces, by parity.
  The PR self-adjacent metadata therefore registers it initially.
* If that number is one, the other two occurrences belong to later
  witness rows or residual rows. Their dipoles are already registered.
  The cycle-triple rule then determines the band in r_i and hence its
  entire opposite-cyclic dipole matching. This works also when the two
  known occurrences lie in the same dipole.

For completeness, the rule is the actual involution identity

    T(U(T(z))) = U(T(U(z)))

on a closed alternating triple. Knowing its two adjacent bands determines
the third, and one band determines a planar dipole's full active matching.
This proves the registration lemma.

## The resulting count

Let D_raw,k(G) be the tables admitting such a certificate with at most k
residual rows, where 0<=k<=g. Retain the PR metadata: the active-dart mask,
the cycle-U-edge mask, one canonical separating U edge per self-adjacent
dipole, and its cyclic offset. Their total number is at most

    2^(12n) * 2^(6n) * 2^(6n) * 2^(5n+1) = 2^(29n+1).

For each residual dipole record one active T band. Its endpoints give an
even subset of the 12n darts, with a perfect matching on that subset.
For at most k bands, the number of such records is at most

    sum_(s=0)^k binom(12n,2s) (2s-1)!!
      <= 2^(12n-1) (2k-1)!!.

Use (-1)!!=1. The unnamed PR decoder installs these bands, installs the
self-adjacent dipoles, and repeatedly applies cycle propagation. The
registration lemma proves that it recovers the entire table. Neither a
list of residual dipole names nor the elimination order is needed. Hence

    |D_raw,k(G)| <= 2^(41n) (2k-1)!!.

For k=0 no residual record is needed, giving the sharper bound

    |D_raw,0(G)| <= 2^(29n+1).

These are upper bounds on the particular raw-peeling subclass, not lower
bounds inferred from the decoder's formal address space. A factorial
population cannot survive inside the k=0 subclass. Any proposed positive
construction relying on more general substitutions must separately price
and verify those substitutions and its geometric inverse.

## A sufficient raw-support test

Form the bipartite graph with one vertex for each relator, one for each
generator, and an edge whenever that generator occurs in the original
relator, regardless of sign or multiplicity. Suppose this **raw support
graph has a unique perfect matching** and the signed exponent matrix is
unimodular.

Match each row to its pivot generator. Orient every other support edge as
a dependency from that row's pivot to the generator on the other end.
A directed cycle would alternate with the perfect matching and produce a
second perfect matching. Thus the dependency graph is acyclic. Ordering
its vertices so dependencies come first makes the raw support triangular.
The signed exponent matrix is triangular in the same order. Its integral
diagonal entries have product +1 or -1, so each is +1 or -1. The resulting
ordering is a raw peeling certificate with k=0.

Both hypotheses matter. A unique matching in the support of the signed
exponent matrix is insufficient: opposite occurrences can cancel there
while remaining present in the group word. Unimodularity alone likewise
does not imply a raw peeling order or a trivial group.
