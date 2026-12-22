# A solvable restriction and alternating kernels on twelve blocks

Use the [six-row comparison](universal_six_equation_lift.md).
For the rotations **after** the flag joins take the mother
$$
  \mathcal M=\langle a,b,c\mid c^2=1\rangle,\qquad
  \Delta=\langle a,b\rangle.
$$
Use left permutations and $m\ge7$ coprime to six. Fix $a,b$ as
the two rotations of that comparison on the $12m$ cosets $j_i$,
with $\tau=(0\,1\,\ldots\,m-1)$ on the indices. On the twelve
blocks they act by
$$
 \begin{aligned}
  a_0&=(0\,1\,2\,3)(4\,5\,6)(7\,8\,9)(10\,11),\\
  b_0&=(0\,6)(1\,7\,11\,5)(2\,9)(3\,4\,10\,8).
 \end{aligned}
$$
Only $3\to0$ in $a$ and $6\to0$ in $b$ shift the index by $\tau$.
This transitive action of $\Delta$ is fixed by $m$ alone.

Choose even $T,F$ on the $m$ indices with
$$
       T^6=(0\,1\,2\,3\,4), \qquad F^{-1},F^{-1}T\preceq\tau.    \tag{1}
$$
Vary a single permutation $S$ satisfying
$$
          S^2=T S F,\qquad
          \langle d_i\mid d_i d_{S i}=d_{F i}\rangle=1.           \tag{2}
$$
Write $U=TS$, $V=TU$, $G=UT^{-1}$ and $W=G^{-1}$. Give $c$ the
following six transports, with inverses on reverse arrows.
$$
\begin{array}{c|rrrrrr}
 \text{arrow}&0\to4&1\to9&2\to10&3\to11&5\to8&6\to7\\\hline
 \text{transport}&U&V&W&W&G&T
\end{array}
$$
We allow disconnected $\langle T,F\rangle$ on the indices.

## Counting kernels

Write $P_m$ for the number of distinct kernels of the resulting
epimorphisms of $\mathcal M$, taking all choices in (1) and
(2). Outside the indicated sizes put $P_m=0$.

* The fixed image of $\Delta$ is $C_m^{12}\rtimes H$, where
  $H=\langle a_0,b_0\rangle$ is solvable of order $1152$.
* The full image is $A_m^{12}\rtimes A_{12}$ in the displayed
  imprimitive action.
* Distinct triples $T,F,S$ give **distinct normal subgroups**.
  Thus $P_m$ is exactly the number of triples. Each kernel is
  the normal core of a point stabilizer.

With an absolute $K$, for $N\ge3$,
$$
 \boxed{\quad P_m\le 48 S_{24m},\qquad
          S_N\le K^N\max_{360N+5\le m<420N+13}P_m .\quad}         \tag{3}
$$
In the second bound one can even take the largest count at
one fixed $T,F$ for each $m$. There is no polynomial or factorial
charge for renaming on the first side.

## The fixed image

The pairs $\{0,2\},\{1,3\},\{6,9\},\{4,7\},\{5,8\},\{10,11\}$
form an invariant partition for $H$. So do
$I=\{0,1,2,3,10,11\}$ and its complement, each made of three
pairs. Thus $H$ is solvable by the successive permutation groups
of degrees two, three and two. Starting with the identity list
on twelve symbols, append all new lists obtained by multiplying
each processed list on the left by $a_0,b_0$. This gives $1152$
lists, and the orbit of $\{0,6\}$ is all $36$ cross pairs between
the two sets. The [GAP check](verify_wreath_six.g) verifies both.

The kernel of the action of this fixed image on twelve blocks
consists of translations in $(\mathbb Z/m)^{12}$. It contains
$b^4$, which shifts by two in blocks $0,6$ and fixes the rest.
Conjugating and using that two is a unit gives the sum of
the two coordinate vectors at every cross pair. These span the
kernel of the sum on $I$ minus the sum on its complement, by
taking differences within either set. Now $a^{12}$ shifts by
three on each of $0,1,2,3$ and fixes all other blocks. Its
difference of sums is twelve, also a unit. Hence we have all
translations, proving the fixed image assertion.

## A common set of words for the alternating factors

We use the elementary fact that three-cycles whose triples form
a connected hypergraph generate the alternating group. Starting
with a triple, adjoining a triple with two old letters and one
new letter gives all cycles on the new letter and two old ones
by conjugation and inversion. With only one shared letter and
two new ones $x,y$, we get $(i\,x\,y)$ for every old letter $i$.
Multiplying one by the inverse of another first gives a triple
on two old letters and $x$, reducing to the preceding case.

The quotient generators $a_0,b_0,c_0$ are even. Here $c_0$
exchanges the six indicated pairs of blocks. The tenth power
of $a_0 c_0$ is $(1\,7\,4)$, since the other cycles have lengths
five, two and two. Its conjugate supports are connected. For example
they include
$$
 \{1,7,4\},\{2,5,8\},\{7,10,11\},\{0,6,9\},
 \{3,6,9\},\{1,3,9\},\{5,8,10\}.
$$
Taking images successively under the three generators gives these
sets. Thus the quotient is $A_{12}$.

The transports are even by (1), the sign in (2), and oddness
of $m$. This gives containment in $A_m^{12}\rtimes A_{12}$.
Choose a word $v=v_m(a,b)$ acting by $\tau$ on block 6 alone.
In the mother put $w=ab^2c$. From block 6 the route of $w$ is
$$
                         6\to7\to11\to5\to6 .
$$
The sheet action there is exactly $T$. Thus on block 6 the
word $w^6$ acts by $p=(0\,1\,2\,3\,4)$, irrespective of all
the parameters. Consequently
$$
                         w^6 v w^{-6}v^{-1}
$$
is supported on block 6 alone and acts there by
$p\tau p^{-1}\tau^{-1}=(0\,1\,5)$. Conjugation by powers of $v$
gives connected triples since each consecutive pair occurs.
Conjugation by the fixed $\Delta$ gives all twelve isolated
alternating groups. This proves the image assertion.

More is true. **The same words in the mother give the same
elements of $A_m^{12}$ for every triple at this $m$.**
If two kernels coincide, the resulting isomorphism between the
two images therefore fixes this entire direct product pointwise.
The two images of $c$ induce the same conjugation on that product.
Its centralizer in the full symmetric group is trivial, since a
commuting permutation must preserve each factor's support and
commute with the natural alternating action there. A point
stabilizer of that action has only one fixed point. Thus the
images of $c$ coincide. They give $T,U$ and hence $S=T^{-1}U$
and $F=U^{-1}S^2$. This proves injectivity on kernels without
any classification of automorphisms of the image.

## Transferring the bounds

The six-row compatibility and group calculations do not require
transitivity of $T,F$. Only the extra connectedness condition on
unpinned letters has been dropped. The three pairs of rotations
remain transitive as required in the balanced comparison.
Distinct kernels cannot give simultaneously conjugate actions.
The [48 readings](native-sphere-tables-from-three-set-partitions.md)
on $12m$ sites give the first inequality of (3).

For the other direction take the maximum in the
[pure square](universality-of-the-pure-twisted-square-in-the-flag-mother.md)
on $n$ indices, with the
[common numbering](universal_six_equation_lift.md#the-two-counting-directions)
giving $F^{-1},F^{-1}T$ as prefixes. The old $T$ has cycle
lengths at most three, so $T^6=1$ there. Add disjoint consecutive
intervals to the clock, putting the following five names first.

* On $0,\ldots,4$ put $T=S=(0\,1\,2\,3\,4)$ and $F=1$.
* For odd old $T$, add two names with $T=S$ a transposition
  and $F=1$. For odd old $F$, add a separate pair with $F=S$
  a transposition and $T=1$.
* Add at most three common fixed points to make the size $m$
  coprime to six.

Each new interval satisfies both prefix tests there. Noncrossing
partitions on disjoint intervals concatenate to a noncrossing
partition. Equation (2) holds on every added interval. Indeed
$S=T$ with $F=1$ kills $d_{Si}$ directly, and $S=F$ with $T=1$
kills $d_i$. Thus (1) and (2) hold globally. The added data depend
only on the fixed coefficients. Restriction recovers every original
solution and $5\le m-n\le12$. This proves the second inequality.

The [image checks](verify_wreath_six.g) use cyclically equivalent
numberings with the five consecutive names following the input.
