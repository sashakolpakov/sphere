# Alternating circuits in the four-block lift

Use left-to-right products, including for permutations. A pair is plane
when transitive with the three cycle counts of the factors and product
summing to the degree plus two. We extend the
[four-block lift](a-universal-four-block-quotient-with-one-full-return.md)
to signed words with arbitrary multiplicities. The construction needs
no auxiliary tree or noncrossing condition in its input.

## The input on $2e$ darts

Take a permutation $T$ and two perfect matchings $P,J$, with $(T,P)$
and $(T,J)$ both plane. Write $m=c(T)$. Require $P,J$ together to
form $t=m-1$ alternating circuits, counting common edges as circuits
of length two. On each circuit choose one generator $z$. Use the
letter $z$ on one bank and $z^{-1}$ on the other, so either matching
interchanges inverse letters. Require that the products of the letters
along every $T$ cycle in forward order force every generator to be one,
in every group. The bank choice has no effect.

For $e\ge1$ let $D_e$ count such triples up to simultaneous renaming.
With the normalized counts of the
[two-involution mother](two-free-involutions-and-one-shift-in-the-mother.md),
$$
                   D_e\le 4\cdot48\, S_{16e},
         \qquad    M_r\le 4r D_{2r}.                              \tag{1}
$$
In particular the lower-bound search may use arbitrary signed
presentations with one more cyclic row than generators, provided the
occurrences admit the two indicated matchings. The occurrence order
and both matchings survive in the output up to the stated multiplicity.

## Positive rows on the two permutations

Put $X=TP$. We construct $Q$ such that
$$
   J=Q^{-1}P Q,\quad c(Q)=e+t,\quad QX\text{ full},\qquad
   \langle P,Q\rangle\text{ and }\langle P,J\rangle
                 \text{ have the same orbits}.                   \tag{2}
$$
Moreover $Q$ preserves both banks of each circuit.

Here is the group calculation. More generally for arbitrary $P,Q,X$
with $(X,P)$ plane put $T=XP$. In the four-block test
$g_{iX}=g_i$, $h_i=g_i g_{iP^{-1}}^{-1}$, $h_i=h_{iQ}$, set
$u_i=h_i^{-1}$. The exact condition on $u$ is
$$
  u_{iQ}=u_i,\qquad
  \prod_{i\text{ around }C}u_i=1
        \quad(C\text{ any cycle of }P\text{ or }T).               \tag{3}
$$
Indeed label every $X$ step by one and a $P$ step ending at $i$
by $u_i$. A $T$ step ending at $i$ then has the same label.
The cycle products in (3) are exactly the remaining hypotheses for
[plane elimination](nonuniform-digons-and-six-matchings-in-three-pairs.md#necessity-of-eight-local-equalities).
It gives potentials $f_i$ with $f_{iX}=f_i$ and
$f_{iP}=f_i u_{iP}$. Taking $g_i=f_i^{-1}$ gives the asserted formula,
and conversely such potentials give (3) by telescoping. Trivial labels
correspond to constant potentials by transitivity.

Now (2), including the bank property, makes the $P$ equations of
(3) and $Q$ equalities precisely the assignment of one signed
generator per circuit. Indeed every $P$ step inverts the value and
every $Q$ step preserves it. These moves connect each circuit, and
the banks determine the parity of inversions. The remaining equations
are the stated $T$ products. This accounts for the noncommutative test.

We have $c(X)=e+2-m=e+1-t$, and $(P,X)$ is plane. For $Q'=P Q P$,
$$
          Q'^{-1}QX=P J T P,\qquad c(JT)=c(X).
$$
Thus (2) supplies every other hypothesis of the
[general lift](a-universal-four-block-quotient-with-one-full-return.md#the-lift-and-its-returns).
It uses $8e$ names. The projection to the four blocks recovers $X,P,Q$
and hence $T,J$. There are at most four projections and at most
48 readings of the fine action per unmarked output. This proves the
first bound in (1).

## The binary choice of $Q$

Only the binary test is needed for existence. Use one coordinate
for each $X$ cycle, and let $v_i$ be its unit vector at dart $i$.
On a circuit with $k$ pairs index the banks modulo $k$ so that
$$
                  a_i P=b_i,\qquad b_i J=a_{i+1}.
$$
Write $A_i=v_{a_i}$, $B_i=v_{b_i}$ and $H_i=A_i+B_i$.

Use $k-1$ independent formal differences of the $H_i$ on each
circuit, for instance $H_i+H_0$ for $i\ne0$. Together these rows
form a basis of the even-sum space on the $X$ cycles. Indeed a
binary assignment $g$ annihilating them makes $g_i+g_{iP}$ constant
on each circuit. These constants solve the $T$ products additively
since $g_{iT P}=g_i$. The binary test makes them zero and then
$g$ is constant by transitivity. The row count $e-t=c(X)-1$
proves the basis assertion.

We replace these rows by actual differences of unit vectors while
maintaining a basis. At any stage use the already selected rows and
the formal differences within each current circuit. To process one
circuit, quotient the even-sum space by all the rows outside that
circuit, including the selected rows. Its $k-1$ remaining differences
are a basis of the quotient. For $k=1$ there is nothing to do.

Conjugating the current $J$ by $(a_i\,a_j)$, $i\ne j$, splits the
circuit into the cyclic intervals $[i,j)$ and $[j,i)$ of pair indices.
The new formal rows span the differences within these two intervals.
Keep the transposition, selecting $A_i+A_j$, if this restores full
rank. The other option $(b_i\,b_j)$ splits it into $(i,j]$ and
$(j,i]$ and selects $B_i+B_j$. These assertions follow by swapping
respectively the targets and the sources of $b_\ell\mapsto a_{\ell+1}$.

### When every split fails

Identify the quotient with the even vectors on the $k$ indices,
sending $H_i+H_j$ to $\epsilon_i+\epsilon_j$. Represent the
differences of the $A_i$ by rows of a binary matrix $F$, so
$F_i+F_j$ represents $A_i+A_j$. For example start with the images
of $A_i+A_0$, then add a common vector to all rows to make
$F_{ii}=0$. The individual rows need not be even. The $B$
differences are then represented by the rows of $F+I$.

Differences inside the two intervals span the even vectors of even
sum on the first interval. Thus failure of both pivots for every
distinct $i,j$ means
$$
  \sum_{\ell\in[i,j)}(F_{i\ell}+F_{j\ell})=0,\qquad
  \sum_{\ell\in(i,j]}(F_{i\ell}+F_{j\ell})=1 .
$$
Adding gives $F_{ij}+F_{ji}=1$. If $j=i+d$ in forward cyclic order,
$1\le d<k$, the first sum therefore gives
$$
 F_{ij}=d+\sum_{i<\ell<j}(F_{i\ell}+F_{\ell j}) \pmod 2
$$
with indices unrolled along the interval. By induction $F_{ij}=d\bmod2$.
Indeed the interior sum is $(d-1)d\bmod2=0$. The reverse relation
forces $k$ odd. In this circulant each row and its successor differ
at every coordinate except the row's own index,
$$
                      F_i+F_{i+1}=\mathbf 1+\epsilon_i .
$$
Any $k-1$ of these differences are independent, by examining the
omitted coordinate first. Hence the whole circuit can be finished
at once using only the $a$ bank. Take transpositions along a star
on the $a_i$, in an order whose reverse product is the forward
cycle $a_i\mapsto a_{i+1}$. The selected differences form a basis,
and conjugating the current matching successively by these
transpositions reduces it to $P$ on that circuit.

### Completion

On a successful single split, recurse on the two smaller circuits,
taking the quotient afresh each time. In all cases if the successive
transpositions are $\tau_1,\ldots,\tau_{e-t}$, set
$Q=\tau_{e-t}\cdots\tau_1$. The final matching is
$Q J Q^{-1}=P$. All transpositions preserve the original banks.
As $J$ belongs to $\langle P,Q\rangle$, the orbit assertion follows.

The selected edges form a spanning tree on the $X$ cycles by the
basis assertion. They also form a forest on darts, since a cycle
there would give a dependence after projecting to $X$ cycles.
Consequently the transpositions merge distinct cycles at each step
both starting from the identity and starting from $X$. This gives
$c(Q)=2e-(e-t)=e+t$ and $c(QX)=1$, completing (2).

The exceptional branch really occurs for binary input. On one circuit
of odd size $k>1$ in pairs take $X=J$ and $T=JP$. The two $T$ rows
give $z^k=1$. They pass the binary test but fail the group test.
Here $B_i=A_{i+1}$ and $H_i=A_i+A_{i+1}$. Since the $H_i$ sum to
zero, in the quotient coordinates $H_i$ is $\mathbf1+\epsilon_i$.
Consequently $F_i+F_{i+1}=\mathbf1+\epsilon_i$, exactly the
exceptional circulant differences. For $j=i+d$ the sum of these
$d$ differences has even sum on $[i,j)$ and odd sum on $(i,j]$.

## Why the unrestricted family still fits

Use the
[encoding of a normalized input](a-universal-four-block-quotient-with-one-full-return.md#encoding-every-normalized-input)
on $4r$ darts, with its $X,P,Q$, and set $T=XP$, $J=Q^{-1}P Q$.
The first plane pair follows from $(X,P)$ since $T=XP$ and
$TP=X$. The permutation $Q$ consists of $r-1$ transpositions on
distinct pairs of $P$ edges, with no $P$ edge used twice. Thus the
alternating circuits are $r-1$ four-cycles and two common edges.
Here $m=r+2$ and $t=r+1$. The orbit and bank properties hold on
each circuit, so (3) proves the signed group test. For transitivity
of $T,J$, a separate direct argument works whenever that test holds.
The binary row matrix on the $t$ generators has rank $m-1$, and
summing the rows on a union of $T,J$ orbits gives zero since $J$
pairs equal binary entries. Hence there is just one orbit. The
cycle count follows from $Q'^{-1} QX=P J T P$.

Finally $X=TP$ and $Q' Q=P J$, so the inverse reading of the
normalized input uses only $T,P,J$. It gives the two signs up to
interchange and at most $2r$ possible namings per choice of signs
for a fixed transitive pair. This proves the second bound in (1).

[Verification of the pivots, exceptional circulants, signed rows and
four-block lifts](verify_alternating_circuit_lift.py)
