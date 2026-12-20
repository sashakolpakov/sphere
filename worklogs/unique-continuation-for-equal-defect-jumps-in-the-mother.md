# Lifting a jump from the boundary quotient to the free group

Let $H$ be full, $\alpha=A$, $\beta=HA$, $T=B^{-1}A$. Assume the
two plane equalities for $(A,B)$ and $(HA,HB)$ and $g(A)=g(B)=g$.
Use the jump equations of
[the path test](double-cosets-along-permutation-paths-in-the-mother.md).
For one jump of this free mother the following are equivalent.

1. In every group, each admissible input list $x$ has **at most**
   one output $y$.
2. The map $f:X=G_A\to Y=G_T$ induces a surjection of free groups.
3. Some shortest transposition path from $A$ to $B$ preserves $g$
   at every step.
4. The jump gives a bijection on admissible lists in every group.

Consequently for **any** fixed $A$ there are at most $C^n$ such
destinations on $n$ names. The [two-queue count](coding-shortest-paths-of-constant-defect-in-the-mother.md)
proves the estimate and $2\Rightarrow3$. By
[the switch calculation](reusing-an-arbitrary-permutation-in-the-path-mother.md)
and minimum-path interpolation $3\Rightarrow4\Rightarrow1$.
We prove $1\Rightarrow2$. In particular a lower construction
using more than exponentially many destinations at equal defect
must exploit a jump giving more than one output on some input
over some group. A passing path need only control the inputs
attainable along that path.

The edges of $X$ are the names, directed from $\alpha$ cycles to
$\beta$ cycles. In $Y$ the edges are $T$ cycles, directed from
$(\alpha,T)$ orbits to $(\beta,T)$ orbits. The map sends names to
their cycles. Both graphs are connected and both ranks are $2g$
by (4) of the path test. Base them at the right vertices incident
to a chosen name $0$ and its image. Write $F_X,F_Y$ for the free
groups of based walks modulo immediate retracing. Use the loop
$$
 \partial=\prod_{j\text{ in }H\text{ order starting at }0}
                  j^{-1}(A^{-1}j)
$$
in $X$, where $j^{-1}$ means traversing edge $j$ backwards.
The next right vertex contains $Hj$ since $\beta A^{-1}=H$.
Put $w=f_*\partial$ and
$$
       Q_X=F_X/\langle\!\langle\partial\rangle\!\rangle,
 \qquad Q_Y=F_Y/\langle\!\langle w\rangle\!\rangle.
$$

## Based labels

For any group $K$, homomorphisms from $Q_X$ to $K$ are edge
assignments $s$ satisfying the boundary product, modulo changes
$s_i\mapsto l_i s_i r_i^{-1}$ constant at left and right endpoints
respectively, with $r_0=1$. Indeed one can normalize a spanning tree
to units uniquely under these changes. The same holds for $Q_Y$,
where $s$ pulled back to the names is constant on $T$ cycles and
the vertex changes are constant on the joint orbits.

For $X$ define
$$
   g_0'=1,\qquad g'_{Hj}=s_{A^{-1}j}^{-1}s_j g'_j,
          \qquad h_i=s_i g'_i.
$$
The boundary product makes the recursion consistent. Thus
$s_i=h_{Ai}(g'_{HAi})^{-1}$, and
$x_i=h_i^{-1}h_{Ai}=(g'_i)^{-1}g'_{HAi}$ is an admissible input.
Conversely given $x$, integrate its two cycle lists to $h,g'$, fixing
$g'_0=1$. The available changes of these potentials are exactly
the vertex changes above, and $s=h(g')^{-1}$ satisfies the same
recursion. This identifies $\operatorname{Hom}(Q_X,K)$ with input
lists, with no residual conjugation.

For $Y$, $s$ constant on $T$ gives also
$s_i=h_{Bi}(g'_{HBi})^{-1}$ since $BT=A$. Thus $h,g'$ give matching
output differences $y$, and the mixed products follow by telescoping.
Conversely the two plane equalities give these simultaneous potentials
from any pair $x,y$ solving the jump, by (6) of the path test. Then
$s$ is constant on $T$ and the remaining freedom is exactly the
normalized vertex change on $Y$. Hence
$\operatorname{Hom}(Q_Y,K)$ is the set of pairs $x,y$, and
precomposition by $\bar f:Q_X\to Q_Y$ forgets $y$.

Condition 1 says this precomposition is injective for every $K$.
Thus $\bar f$ is onto. Indeed if its image $I'$ were proper, let
$Q_Y$ act by left translations on $Q_Y\times\{0,1\}$. Conjugate
the action by the permutation swapping the two copies just over
$I'$. The two homomorphisms agree on $I'$ and disagree outside it,
a contradiction. If existence is assumed as well, a left inverse
already follows by taking $K=Q_X$.

## Reducing the boundary by free word operations

Take $g>0$, since rank zero needs no proof. We show that in a free
basis of $F_X$ the loop $\partial$ is
$$
      R=[a_1,b_1]\cdots[a_g,b_g],\qquad [a,b]=aba^{-1}b^{-1}.
$$
Use signed edge symbols with sign reversal $\iota$, and let $C$
be the cyclic successor in the displayed walk $\partial$. Every
symbol occurs once. The cycles of $C\iota$ are the vertices.
On positive symbols this is $A^{-1}$ and on negative symbols it
is $\beta$.

Delete the two symbols for each edge of a spanning tree. This reads
$\partial$ in the free basis of the other edges. At each deletion
the edge joins distinct current vertices. Removing its two symbols
from $C$ splices the two corresponding cycles of $C\iota$ into one,
as the predecessor leading to either removed symbol now continues
at the successor of its opposite in $C\iota$. Thus the resulting
word has a single cycle of $C\iota$.

A nonempty such word cannot have adjacent inverse symbols, as they
would give a fixed point of $C\iota$. It has two interlaced pairs,
since any noncrossing pairing has an adjacent pair. Rotating the
word and choosing signs, write it as
$$
                        a U b V a^{-1} X b^{-1} Y.
$$
Here $U,V,X,Y$ are strings on the other letters. Replace the basis
elements $a,b$ by
$$
                p=aV^{-1}X^{-1},\qquad q=XVU b X^{-1}.
$$
This is invertible with all other letters fixed. The word becomes
$[p,q] X V U Y$. The remainder has the same single-cycle property
if nonempty. Its successor times sign reversal is the first return
of $C\iota$ to the remaining symbols, as following past the four
removed symbols connects the ends of $X,V,U,Y$ respectively to
the starts of $V,U,Y,X$, skipping empty strings. Iterate.
Rotations are harmless even inside this induction. Conjugating a
remainder by a word in its letters is an inner automorphism of its
free factor and extends by fixing all previous pairs. This proves
the claimed basis form, allowing also a common conjugation of the
whole basis.

## Why existence follows

The map $f_*:F_X\to F_Y$ is invertible on abelianizations. Indeed
both relators are zero there and the surjection is between free
abelian groups of equal rank. On free nilpotent quotients of each
class this makes $f_*$ an isomorphism. To check this directly,
choose a map back on free generators lifting the inverse matrix.
Each composite acts as the identity on every successive quotient
of the lower central series, since these are generated by iterated
commutators of generators, multilinear in the abelianized inputs.
Induction using the successive central extensions proves the
assertion. The isomorphisms carry the specified relator to the
specified relator, so they also induce isomorphisms on every
nilpotent quotient of fixed class of $Q_X,Q_Y$ (use the universal
quotients by the next lower central subgroups).

For clarity here is a word proof that $Q_X$ is residually nilpotent.
The case $g=1$ is abelian. For $g=2$ write
$$
              [a,b]=[d,c]=v .
$$
This is the double of a free group on two generators along the
cyclic subgroup of $v$. Retract the second factor to the first
by sending $d,c$ to $a,b$, then conjugating their images by $v^N$.
This respects the relation. It separates any given nonidentity
word from one for all sufficiently large $N$.

Indeed by the normal form for amalgamated products we can
conjugate to a single nonidentity factor or an alternating
cyclically reduced word whose factors lie outside the amalgamated
subgroup. In the second case the image alternates powers
$v^N,v^{-N}$ with fixed intervening words outside $\langle v\rangle$.
Cancellation across any such intervening word $u$ is bounded.
It can consume at most $|u|$ letters against $u$. If it then
cancels a full period directly between the powers, the two
trims against $u$ have the same length modulo four, since
$aba^{-1}b^{-1}$ and its inverse each have four different
letters. Writing the two trimmed pieces as suffixes of the same
periodic string (invert the right one), $u$ is the inverse of
one such suffix times the other. It is therefore a power of $v$.
This is excluded. For large $N$ both halves of each power are
longer than the cancellation bound, so all junctions reduce
independently.

For $g>2$ take $d=g-1$ and map
$\langle a,b,x,y\mid [a,b][x,y]=1\rangle$ to $\mathbb Z/d$
by $a\mapsto1$, sending the other letters to zero. In the kernel
use the representatives $1,a,\ldots,a^{d-1}$. With $A_*=a^d$
and $b_j,x_j,y_j$ the conjugates by $a^j$, the rewritten relations
are
$$
 b_{j+1}b_j^{-1}[x_j,y_j]=1,\qquad
      0\le j<d,\qquad b_d=A_*b_0A_*^{-1}.
$$
These are all the relations by Schreier rewriting. Eliminating
$b_1,\ldots,b_{d-1}$ leaves $[A_*,b_0]\prod_j[x_j,y_j]=1$,
the presentation of $Q_X$. Thus nonidentity elements can again
be detected in free groups.

Finally a nonempty reduced word in syllables $z_{i_j}^{e_j}$ on
free generators is detected by the substitution $z_i\mapsto1+X_i$
in noncommuting integral power series truncated above the syllable
count. The coefficient of $X_{i_1}\cdots X_{i_s}$ is $\prod e_j$,
since adjacent syllable indices differ. The units with constant
term one in this truncation form a nilpotent group by degree.
This finishes the residual argument and proves injectivity of
$\bar f$, hence the isomorphism.

## Two group theorems and a coset calculation

Use the two epimorphisms from free groups of rank $2g$ to $Q_X$
given by the quotient $q_X$ and by $\bar f^{-1} q_Y$.
By [Larsen Louder, *Nielsen equivalence in closed surface groups*,
Theorem 1.1 and Definition 2.1](https://arxiv.org/pdf/1009.0454),
there is an isomorphism $e:F_X\to F_Y$ with
$$
                    \bar f^{-1} q_Y e=q_X.
$$
Indeed the presentation just obtained is the orientable presentation
in Definition 2.1, $2-2g\le0$, and the two markings have equal
length. This includes $g=1$ and $g=3$.

Consequently $e(\partial)$ and $w$ have the same normal closure
in the **free group** $F_Y$. By Magnus's normal-closure theorem,
as stated in [O. Bogopolski and K. Sviridov, *A Magnus theorem for
some one-relator groups*, Theorem 1.1](https://arxiv.org/pdf/0904.1143#page=1),
$w$ is conjugate to $e(\partial)$ or its inverse. Conjugate the free
basis accordingly and in the inverse case reverse the pairs and
interchange their members. Thus $w$ itself is a product of standard
commutators in a free basis of $F_Y$.

Put $I=f_*(F_X)$. Crucially $w\in[I,I]$. Read this basis expression
for $w$ in the right coset action of $F_Y$ on $I\backslash F_Y$,
starting at $I$. For any single directed generator edge, signed
traversal count along based loops defines a homomorphism $I\to
\mathbb Z$ because cancelling adjacent inverses preserves the count.
Every such count is therefore zero on $w$. Each generator occurs
once each way, so both occurrences must traverse the very same edge
in opposite directions. In one commutator let the successive cosets
be $v_0,v_1,v_2,v_3,v_4$. Pairing the first and third steps gives
$v_0=v_3, v_1=v_2$. Pairing the second and fourth gives
$v_1=v_4, v_2=v_3$. Hence all five coincide. Every basis generator
fixes $I$, proving $I=F_Y$.

[Word and jump checks](verify_unique_continuation_jump.py)
