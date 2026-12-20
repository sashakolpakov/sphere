# One extra permutation in the two-strand cubic test

All permutations act rightmost first on the same $m\ge1$ names.
Write $c$ for cycle count including fixed points, $|f|=m-c(f)$,
and $f\le h$ for $|f|+|f^{-1}h|=|h|$.

Choose arbitrary $X,R,L$ and put
$$
 p=X^2R^{-1}X^{-1},\qquad g=XL^{-1},\qquad Q=L^3RL^{-3}.
$$
The permutation test is
$$
 \langle p,Q,g\rangle\text{ transitive},\qquad
 c(p)+c(Q)+c(g)+c(Qp^{-1}g)=2m+2.                           \tag{1}
$$
Require triviality of the following presentation in $m$ generators,
where the $w_i$ are abbreviations.
$$
                x_{Xi}=w_iw_{Ri}^{-1},\qquad
                w_i=x_{Li}x_{L^2i}.                           \tag{2}
$$

If $H_m$ counts these solutions up to simultaneous renaming, then
for an absolute constant $C$,
$$
                  H_m \le C^m S_{16(22m-3)} .
$$
The test includes the universal cubic comparison even at $g=1$.
At $L^3=1$ it allows changing the group test while keeping
both coefficients of a numerical cubic comparison unchanged.

## Signed cubic lists

Introduce
$$
 S=Xg^{-1},\qquad T=p^{-1}X,\qquad q=S^2 T S^{-2}.
$$
Then $S=XLX^{-1}$, $R=X^{-1}TX$ and $q=gQg^{-1}$.
Indeed $g^{-1}S^2=L^3 X^{-1}$. Conversely start with arbitrary
$S,T,g$ and set $X=Sg,\ R=X^{-1}TX,\ L=g^{-1}X$.

Use the following two families of cubic words on letters $a_i,b_i$.
$$
                 a_i a_{Si} b_i^{-1},\qquad
                 b_i b_{Ti}^{-1}a_{gi}^{-1}.                 \tag{3}
$$
At each letter order its three slots by position in these words,
from one through three at the positive pole and in reverse at the
negative pole. Each position occurs once at the letter, including
when letters repeat within a word. For the group set $x_i=a_{gi}$.
The first set of rows gives
$b_{Xi}=a_{Xi}a_{SXi}=x_{Li}x_{L^2i}$. In the second set use
index $Xi$ and $TX=XR$. This gives (2) by reversible substitution
in arbitrary groups.

Join the exit of each occurrence to the entry of the next, starting
a positive letter at the positive pole and a negative letter at the
negative pole. To read the rotation, at index $i$ name the four poles
$$
       A_i=a_i^+,\quad B_i=b_i^+,\quad
       C_i=a_{S^{-1}i}^-,\quad D_i=b_{S^{-2}i}^- .
$$
There is a path $B_i,A_i,C_i,D_i$ of turns. All remaining turns
are the following directed edges, with their directions used just
for indexing,
$$
             B_i\to A_{gi},\qquad B_i\to C_{pi},\qquad
             D_i\to D_{qi}.
$$
For example the second edge comes from the turn between
$b_{Tj}^{-1}$ and $a_{gj}^{-1}$ with $i=Tj$, as $p=SgT^{-1}$.
Label the three edge types by $g,p,q$, with $+$ at the tail,
$-$ at the head. Contract each displayed path. The four original
rotations, using the neighbouring pole name for a path incidence,
were
$$
 (C,g^-,B),\quad (A,g^+,p^+),\quad
 (A,p^-,D),\quad(C,q^-,q^+)
$$
in $A,B,C,D$ order. Hence the contracted order is
$$
                  (g^-,g^+,p^+,p^-,q^-,q^+).
$$
Following an edge and rotating gives the $g,p^{-1},q$ cycles on
the three single types $g^+,p^-,q^+$ respectively. The return on
$g^-$ through $p^+,q^-$ is $q^{-1}p g^{-1}$. This has as many
cycles as $Qp^{-1}g$ by inversion and conjugation.
Contraction preserves the faces and the components. Thus the
connected plane test is exactly (1), also for loops and parallel edges.

Apply the [signed wire transfer](one-interior-per-signed-wire-in-the-mother.md)
with $2m$ rows and the colouring given by the three positions.
Equivalently these are the [alternating two-strand incidence graphs](from-arbitrary-phase-links-to-two-cubic-types.md#reading-the-alternating-output).
To reverse, retain the two types of rows and letters, row starts and
orientations, and letter signs. The first slots identify the row
indices with the corresponding letters. The last slot of the first
row identifies $b_i$ with index $i$. The other slots give $S,T,g$
and hence the three input permutations. All marks use finite
alphabets of constant size. This proves the asserted count.

For $g=1$ one has $S=X$, $p=XT^{-1}$ and $q=X^2p^{-1}X^{-1}$.
In (3) cancel the common initial $a_i$ after substituting
$b_i=a_i a_{Xi}$. This gives $b_{Ti}=a_{Xi}$, so the exact
remaining equations are $a_i a_{Xi}=a_{pi}$. Condition (1)
becomes the connected plane test on $q,p$ for $X^2=q X p$.
Conversely every such cubic root gives these data. Thus the
[universal symmetric-coefficient family](universal-extensions-of-one-symmetric-action-in-the-cubic-mother.md)
is included.

## Two plane pairs and a tree

Let $F=Qp^{-1}$. Consider the two pairs $(Q,p^{-1})$ and $(F,g)$.
For each pair require that on every joint orbit the count of
cycles of the two permutations and their product is the orbit
size plus two. Also form a bipartite graph with the joint orbits
of the two pairs on the two sides and one edge for each $F$ cycle
joining its two containing orbits. Condition (1) is equivalent
to these two plane requirements and the graph being a tree.

Indeed the joint action of all three permutations is transitive
exactly when the graph is connected. For orbit counts $u,v$ the
sum of the two cycle inequalities gives
$$
         c(p)+c(Q)+c(g)+c(Fg)
           \le 2m+2(u+v-c(F)) \le 2m+2
$$
by connectedness, with the indicated equality cases.

In particular if $L^3=1$ then $Q=R$, and the first pair uses
the coefficients of $X^2=p X R$. If those coefficients are transitive
and plane, the remaining numerical condition is exactly
$$
                 g\le (Rp^{-1})^{-1},\qquad (g^{-1}X)^3=1 .
$$
Indeed with one first-pair orbit, (1) asks for
$c(g)+c(Fg)=m+c(F)$. Thus a numerical root can be used with
a second permutation chosen independently inside the cycles of
the coefficient product, subject to the last cube equation.
It is (2) that has to kill the letters.

## The square of a quarter turn

Here is a family satisfying both cube equations with a small
nontrivial obstruction to (2). Take a fixed-point-free involution
$M$ and a square root $D^2=M$. Put
$$
          g=M,\qquad S^3=(SM)^3=1,\qquad p=DS^{-1},
          \qquad T=p^{-1}SM .
$$
Thus $X=SM,\ L=MSM$, so $X^3=L^3=1$.
Now $pSp=MS^{-1}$ and $SMSM=MS^{-1}$, whence
$q=S^{-1}p^{-1}SMS=pM$. Consequently $Q=g^{-1}qg=Mp$,
$Qp^{-1}g=1$. The entire condition (1) is that $(p,M)$
is transitive and plane.

In this plane pair the involutions $M$ and
$S M S^{-1}=p^{-1}M p$ commute and their product is
$S^{-1}MS$. This follows by expanding $(SM)^3$.
All three act freely, so they give four-site orbits of a
Klein four-group. The permutation $S$ cycles the three nonidentity
elements by conjugation, hence acts on the set of four-site blocks.
A joint $(M,S)$ orbit consists of one or three blocks, with
respectively two or four cycles of $S$. In the first case $S$
acts nontrivially on the block by the conjugation rule, hence
has one fixed point and a triple. In the second case it cycles
the blocks freely.

**A binary character always survives.** Assume throughout
$g=M$ is a fixed-point-free involution, $D=pS$ satisfies $D^2=M$,
and $S^3=(SM)^3=1$. No plane condition is needed. The four-site
blocks give the identity
$$
                   c(S)-o(M,S) = m/4,                           \tag{4}
$$
where $o$ counts joint orbits.

Take bits $c_i$ constant on $M$ pairs and of zero sum on every
$S$ cycle. This leaves dimension at least
$m/2-c(S)+o(M,S)$, since the cycle sum equations add to zero on
each joint orbit. Introduce a single further bit $t$ and ask
$$
                       c_{Di}=c_i+t .
$$
There is only one equation per four-cycle of $D$ since $D^2=M$.
Thus (4) gives a nonzero solution, necessarily with some $c_i\ne0$.
Set
$$
            b_i=c_{S^{-1} i},\qquad
            a_i=b_{M i}+b_{p^{-1}S i}=b_{M i}+c_{S i}+t .
$$
The middle formula gives the second set of (3) since $TM=p^{-1}S$.
For the first use $(SM)^3=1$ to obtain $S^{-1} M=M S M S$.
Consequently $b_{M i}=c_{S^{-1}M i}=c_{S M S i}$ by $M$ invariance.
As $b_{M S i}=c_{S^{-1} M S i}$, summing on the $S$ cycle
at $M S i$ gives $b_{M i}+b_{M S i}=c_{MS i}=c_{S i}$. The sum over three steps is zero
also at fixed points. Hence
$a_i+a_{Si}=c_{S^2 i}=b_i$ as required.

More precisely, if $e$ is the rank of the $m/4$ equations on
the allowed $(c,t)$, the constructed characters have dimension
$m/2-c(S)+o(M,S)+1-e$. The $S$ cycle equations are exactly the
vertex incidence equations of the graph on $S$ cycles with
one edge per $M$ pair. Its rank is $c(S)-o(M,S)$ by a spanning
forest, and the displayed assignment is injective.

[Permutation, noncommuting substitution and character checks](verify_extra_permutation_two_strand.py)
