# Separating two roots of the universal square by group increments

Work with the [universal twisted square](universality-of-the-pure-twisted-square-in-the-flag-mother.md)
in $\Gamma=A_4*_{C_3}S_3$. For fixed $Y,Z$ a root $D$ satisfies
$D^2=YDZ$. Its group test is
$$
              \langle x_i\mid x_i x_{Di}=x_{Zi}\rangle=1.       \tag{1}
$$
Here is a sufficient criterion for an exponential upper bound
which allows the comparison classes to be arbitrary subsets of
roots. It uses the noncommutative test (1). Simultaneous
renaming is unnecessary since $Y,Z$ are fixed in advance.

## The two derivatives

Fix one root $Q$ and assign elements $g_j$ of any one group to
the sites. Put
$$
                   A_j=g_{Qj}g_j^{-1},\qquad
                   B_j=g_{Yj}g_j^{-1}.
$$
Suppose another root $D$ passes (1). If
$$
               A_{Di}=A_{Qi},\qquad B_{Di}=B_{Qi}
                           \quad\text{for all }i,              \tag{2}
$$
then $g_{Di}=g_{Qi}$ for every $i$.

Indeed set $x_i=g_{Qi}^{-1}g_{Di}$. The first equality says
$g_{Q^2 i}^{-1}g_{QD i}=x_i$. The second, applied at $Zi$,
gives $g_{YQZ i}^{-1}g_{YDZ i}=x_{Zi}$. Hence
$$
     x_i x_{Di}
       =(g_{Q^2 i}^{-1}g_{QD i})(g_{QD i}^{-1}g_{D^2 i})
       =x_{Zi}.
$$
Thus (1) gives the assertion. No group condition on $Q$ was
used. It even suffices to have
$A_{Di}^{-1}B_{DZi}=A_{Qi}^{-1}B_{QZi}$ by direct substitution.

## Adaptive classes without a fixed ambient group

Initially put all sites in one class. At the beginning of a round
there is a partition $\mathcal C$ for which any two surviving
roots satisfy $Di\sim Qi$ for each $i$. For a given reference
root $Q$, in each class independently give a colour to each site
$j$ there. Send the colours in numerical order and in the order
of $Qi$, at the same cost, using a prefix code. Use the class
of $Qi$ to interpret its colour. It is known from the earlier
rounds as the common class of all surviving images of $i$.

The following refinement depends only on these two records and
the original coefficients. For each reference root $Q$ sharing
the records take the presentation
$$
 \left\langle g_j,a_{C,c},b_{C,c}\ \middle|\
       g_{Qj}=a_{C,c}g_j,\quad g_{Yj}=b_{C,c}g_j
       \quad(j\in C,\ \text{colour }c)\right\rangle.            \tag{3}
$$
Refine by equality of $g_j$ in each of these groups, intersecting
the partitions over the reference roots. This is an argument
about cardinalities with well-defined partitions. It requires
no algorithm for deciding word equality. For any two surviving
passing roots $D,D'$ and any such reference root $Q$, (2) applies
twice. It gives $g_{Di}=g_{Qi}=g_{D'i}$ in (3). This proves the
required invariant for the next round.

Consequently one can use **a different group for each root and
each round**, with colours reused independently on different
old classes. To prove separation inside a class it suffices to
exhibit assignments satisfying (3) that separate the desired
pairs of sites. Even a different assignment per pair suffices.
For counting, include any descriptions of the prefix codes and
the round boundaries in the cost. If the final common classes
have orders $b_C$, the price of the last assignments is at most
$\sum_C\log_2(b_C!)$ bits up to rounding.

For example a single assignment for each root with all $g_j$
distinct and a bounded alphabet of pairs $(A_j,B_j)$ gives an
exponential bound immediately. A second example starts once
the images of a collection of individual sites are fixed.
Within the resulting singleton classes the two increments can
be arbitrary, even different between roots, for zero further
cost. In particular if the remaining classes admit separate
assignments, and each of $Q,Y$ sends a site outside its class
only at known singleton classes, one may combine independent
group alphabets by free product. At a nonsingleton class the
two increments are internal and only the local colours are
needed. Crossings out of a singleton impose no compatibility
condition. One must include the cost of achieving those classes.

In fact, even the partitions need not be made common. A reference
root may choose its own partition at a step as long as it was
already proved, from earlier equality of records, that $Di,Qi$
lie in the same part of this reference partition. With the same
prefix alphabet for all parts, equality of the two strings forces
the **reference** colours at $Di$ and $Qi$ to agree. The meaning
of each colour can vary by part and root. The proof by (2) uses
only the reference meaning.

Here is a useful two-round version. Partition the graph of $Q,Y$
in any way, with $r$ crossing arrows. First use as $g_j$ distinct
symbols for the parts. In each increment array all but at most
$r$ entries are one. Send the two sparse arrays and their
$Q$-pullbacks, using $O(n+r\log(2n))$ bits. This forces $Di$
and $Qi$ into the same reference part without ever transmitting
a membership list. Pin each crossing tail by marking its position
and its $Q$-preimage, at cost $O(r\log(2n))$. These pins force
$Di=Qi$ whenever either is such a tail. Place the parts independently
in different groups as above. For all unpinned tails it suffices to
encode the internal increments locally. Thus $r=O(n/\log(2n))$
and total linear local cost give an exponential estimate even for
a collection of parts requiring unrelated group presentations.

This condition on the universal roots differs from a claim
about placing *arbitrary* graphs in Cayley graphs. The latter
has [a packing obstruction](sphere-collars-obstruct-global-cayley-placements.md).
In particular the one-round criterion by itself gives no
uniform estimate for the whole family.

## A scalar determinant separating all pairs

A related exact identity needs no labelling hypothesis. Fix any
injective numerical assignment $f$ on the indices. For a permutation
$T$ write
$$
   m_T(a,b)=
   \begin{cases}
      (f(Ta)-f(Tb))/(f(a)-f(b)),&a\ne b,\\
      1,&a=b.
   \end{cases}
$$
For arbitrary roots $D,Q$ form the matrix
$$
       (L_{D,Q}x)_i=x_{Di}+m_Q(Di,Qi)x_i
                            -m_Y(DZi,QZi)x_{Zi}.
$$
For distinct roots $x_i=f(Di)-f(Qi)$ is a nonzero vector in its
kernel by telescoping at $QDi$. For $D=Q$ the matrix is the
abelian relation matrix of (1). Thus the matrix indexed by roots
with entries $\det L_{D,Q}$ is diagonal, and counts the roots with
zero rational first Betti number by its rank.


This elementary diagonalization would imply a general exponential
upper bound given a factorization of the scalar matrix through
dimension $C^n$. The divided differences involve mixed pairs
of images, and the formula alone gives no such factorization.
One can test a structured subfamily by the following sufficient
condition. If on that subfamily
$$
                 L_{D,Q}=U_D V_Q
$$
with an internal dimension at most $c n$ and with the two matrices
depending only on their indicated roots, Cauchy–Binet bounds the
scalar rank by $\binom{\lfloor cn\rfloor}n$. In particular an
additive separation $U'_D+V'_Q$ would suffice. The same implication
applies to any replacement matrix with the same vanishing and
nonvanishing properties.

[Verifier for group increments and the mixed determinant](verify_group_increments_and_mixed_determinant.py)
