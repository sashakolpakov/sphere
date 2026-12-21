# Re-pairing incoming and outgoing arrows in the two-involution test

Use the [two-involution criterion](two-involutions-and-their-conjugator-in-the-flag-mother.md)
on \(m=2r\) sites, with \(N'=DND^{-1}\), \(G=NKN'\),
\(F=GD=NKDN\) and \(o=o(K,N,N')\). Thus
\[
 cK=cG=r+o,\qquad cD+cF=r-o+2,\qquad o(K,D)=1.
\]
The labels are K-constant and one is pinned per joint orbit of
\(K,N,N'\). Only binary nullity one after these pins is used below.

Make a directed multigraph on the K cycles, with one arrow i from
\([i]_K\) to \([Di]_K\). It is connected and balanced. Write
\[
 b=m-cK+1=cD+cF-1,\qquad
 d=b-\max\{\text{number of circuits partitioning all arrows}\}.
\]
The circuits are directed closed walks with no repeated arrow.
Loops and parallel arrows are allowed. Their indicator vectors are
independent in the binary cycle space, so \(d\ge0\).

**The number of passing simultaneous classes with \(d\le t\) is
at most \(\exp(O(m))\,t!\).** In particular \(d=O(m/\log m)\)
gives an exponential bound. One always has
\(d\le\min(cD,cF)-1\) by the two partitions D and KD. For
example \(d=0\) when the graph is a union of directed cycles with
a tree as the incidence graph of cycles against visited vertices,
each visit represented by one edge. Conversely if \(d=0\), the
incidence graph of an optimal partition is connected with one more
vertex than edge, hence a tree.

## Arbitrary turns and the binary test

Every partition is represented by a permutation
\[
             C=\phi D
\]
where \(\phi\) permutes sites within each K cycle. An incoming arrow
at slot j is followed by the outgoing arrow at slot \(\phi j\).
Over any group the substitution of C for D in
\[
               a_i^{-1}a_{Di}=a_{Ni}^{-1}a_{DNi}
\]
does not change any word after identifying K labels. This statement
keeps the original pins. In particular
\[
                         o(N,C)=1.                              \tag{1}
\]
To prove it, before pinning use one binary variable per K cycle
and one per N pair. Write the latter as \(b_i=b_{Ni}\).
Use the m equations
\[
                      b_i=a_i+a_{Ci}.
\]
Eliminating b gives exactly the previous system. On any joint orbit
of N and C these equations sum to zero, with disjoint nonempty
supports for the different dependencies on rows. Hence the nullity
before pinning is at least
\(cK+r-m+o(N,C)=o+o(N,C)\). The o pins can reduce it to one
only if (1) holds. No connectedness of the coefficient triple is
needed.

## An optimum with noncrossing turns

On each K cycle order the ports cyclically as
\[
         \ldots,\mathrm{out}(i),\mathrm{in}(i),
                     \mathrm{out}(Ki),\mathrm{in}(Ki),\ldots .
\]
The incoming port i belongs to the arrow \(D^{-1}i\).
Draw the turns as chords of this cyclic list, calling two chords
crossing when their ends alternate. We show that an optimum has
no crossing. This proof only uses the equality
\(cD+c(KD)=m-cK+2\) and transitivity.

First, in any partition with the maximum number of circuits no
circuit visits a vertex twice. Otherwise exchanging the outputs of
its two turns at that vertex splits one circuit into two.

Two different circuits have an even number of crossings in total.
Here is a binary verification. For arrow vectors x,y, put \(x_p\)
equal to the value on the arrow of port p. On the cycle space use
the bilinear form
\[
      I(x,y)=\sum_v\sum_{p<q\text{ at }v} x_p y_q+
                            \sum_{i=1}^m x_i y_i .
\]
Choose any linear cut of each port order. Shifting a cut by one
port does not change the form, since each of the two vectors has
even port sum at that vertex. The D-cycle indicators have their
ports in adjacent pairs out(i),in(i). Thus on any such indicator x
the first sum is the sum of the y values on the incoming arrows of
those pairs, cancelling the second sum. For a KD-cycle indicator
the pairs are in(i),out(Ki) and the same argument uses the outgoing
arrows instead. These two lists span the cycle space. A dependence
would assign equal coefficients to the D and KD cycles meeting at
each arrow, hence a common constant by transitivity. The span
therefore has dimension \(cD+c(KD)-1=b\). This proves \(I=0\).
For two distinct circuits of an optimum the second sum is zero,
and the contribution of a common vertex to the first is exactly
the bit for alternating ends of their two turns. This gives the
asserted parity.

Choose among optima one with the fewest crossings. If two circuits
cross, they cross at two distinct vertices by simplicity and parity.
Exchange the two outputs at each of these vertices. The first exchange
joins the circuits and the second splits the joined circuit, so
the number is unchanged. At each exchange the two turns become
noncrossing. The total number of their crossings with any third
turn cannot increase. It has the same parity and if initially zero
all four ends must be on one side of the third turn because the old
turns crossed. This contradicts the choice of optimum.

Thus the choices of \(\phi\) needed to attain the maximum cost
only linear bits in total, by encoding one noncrossing matching on
each list of ports. Equivalently \(\phi\) is a shortest prefix of K.
Indeed, on a K cycle of length l, the product of the port successor
with the chord involution restricts to \(\phi\) on incoming ports
and \(K\phi^{-1}\) on outgoing ports. Its cycle count is \(l+1\)
exactly for a noncrossing matching. Each of l transpositions has
to split a cycle, and two crossing transpositions would fail if
done first. Conversely a noncrossing list peels by adjacent
pairs. Equality on all K cycles is the shortest prefix condition.

## The factorial in the count

For fixed \(K,N,N'\) and the chosen turns one knows
\[
                 B=\phi N'\phi^{-1}=C N C^{-1}.
\]
The graph on C cycles with edges the N pairs is connected by
(1). Its cycle rank is exactly
\[
                    \lambda=r-cC+1=o+d .
\]
By the [cotree decoder](erasing-sites-from-the-two-involution-test.md#an-incidence-graph-that-uses-the-first-return),
the number of C in the prescribed names is at most
\(\exp(O(m))\lambda!\). This part of the decoder uses only N,B
and the equation \(B=C N C^{-1}\), so is valid for arbitrary
turns. Explicitly mark the N cotree edges and their image B edges,
pair these lists with signs, and cut each selected edge to two new
leaves on which C fixes the new slots. The remaining tree has a
linear code and its two matchings together are transitive, so its
naming is determined by the image of one root. Then recover
\(D=\phi^{-1} C\).

An ordered list of the o anonymous joint components of the fixed
triple has linear cost by the same [doubled pair argument](erasing-sites-from-the-two-involution-test.md#cancelling-the-hidden-orbit-factorial).
Consequently the triple itself has only exponentially many anonymous
choices, and permuting isomorphic components gives at least
\(o!\exp(-O(m))\) automorphisms. A stabilizer of D has size at most
m by transitivity of \(K,D\). The bound above already summed over
all eligible turns, and d is invariant under all these automorphisms.
Dividing the named count by the resulting orbit lower bound gives
the claim since \((o+d)!/o!=\binom{o+d}{d}d!\).

## Another expression for d

For noncrossing turns define
\[
    h_1=o(D,\phi),\qquad h_2=o(KD,K\phi^{-1}).
\]
Then
\[
         c(\phi D)=h_1+h_2-1,\qquad
         d=\min_{\phi\le K}\big((cD-h_1)+(cF-h_2)\big).
\]
Indeed the pairs \(D,\phi\) and \(KD,\phi K^{-1}\) satisfy
the product cycle inequality with equality on their components.
To see the first, split K down to \(\phi\) by transpositions, one
per lost unit of transposition length. At each split the first
cycle count rises by one. If the split does not separate a joint
component then the product cycle count must decrease by one by
the cycle inequality. If it separates a component then the
product count increases by one, since reversing the step joins
two different components and thus joins two product cycles. Hence
equality persists. For the second start at \(K^{-1},KD\) and
split \(K^{-1}\) down to \(\phi K^{-1}\). In both cases the
final product has the cycle count of \(\phi D\). Adding the two
equalities uses \(|\phi|+|K\phi^{-1}|=|K|\) and gives the formula.

[Checks](verify_directed_cycle_bound.py) verify the binary form,
the maximum and the count parameters under arbitrary turns.
