# A twisted square in a three-block action of the mother group

Use the [flag mother](mother-group-permutation-coordinates.md)
$\Gamma=A_4*_{C_3}S_3$, its free rank-three subgroup $F$ of index
24 from the colour quotient, and the normal closure $R_H$ in a point
stabilizer $H<F$ of the based first returns of $b^{-1}t$ in the
induced flag action. Products of permutations act rightmost first.

There are two related constructions here.

* With a block-preserving third generator, **one fixed pair on
  $3n$ sites** suffices for the unrestricted growth question. At
  $n=4r+5$ it gives $(4r)!$ pairwise nonconjugate candidates in
  $F$, all with the exact imprimitive image $S_n^3\rtimes S_3$.
* With a cyclic third generator of order three the same fixed
  pair gives a lower-bound problem on **one unknown permutation
  $D$**. Fix two prefixes $Y,Z$ of $L=(0\,1\,\ldots\,n-1)$
  in transposition length. Take every solution
  $D^2=YDZ$ in $S_n$. Its filled stabilizer is exactly
  $$
        H/R_H\simeq
        \langle x_i\ (0\le i<n)\mid x_i x_{Di}=x_{Zi}\ (0\le i<n)\rangle .
  $$
  These words also test rigidity of the equation under group-valued
  lifts. Counting only those solutions giving the trivial group,
  and summing over both prefixes, gives a number $M_n$ with
  $S_{6n}\ge M_n/(144n)$. This sector supplies a sufficient lower
  bound criterion. Universality below uses the first sector.

## The fixed action

Take three blocks with positions $b_i,c_i,e_i$. Let
$$
 T=L_b\prod_i(c_i\ e_i),\qquad U=L_e\prod_i(b_i\ c_i).
$$
Here $L_b,L_e$ are copies of $L$. On the common circle
$b_0,c_0,e_0,b_1,c_1,e_1,\ldots$ both $T,U$ are noncrossing
prefixes. They generate a transitive group. Equivalently
$c(T)=c(U)=n+1$ and $UT^{-1}$ has the $n$ cycles
$(b_{i+1},c_i,e_{i+1})$ with indices modulo $n$.

Use matchings $(1,T^{-1},U^{-1},p)$ for arbitrary $p$.
The [three-return calculation](three-positive-cycle-systems-from-complementary-packet-transports.md#direct-calculation-in-the-flag-stabilizer)
gives
$$
                H/R_H=\langle X\mid W(p),W(Tp),W(Up)\rangle ,
$$
where $W(s)$ takes one positive word in the site letters $X$ around
each cycle of $s$. This has $6n$ tetrahedra in the native count.
For $n\ge3$ the simultaneous centralizer of $T,U$ is the $n$ common
rotations. A commuting permutation preserves each unique long cycle,
and the two banks of transpositions force their phases to agree with
one another and with the phase on $c$. Each unmarked output permits
at most 48 colour and shore readings, so there are at most $48n$
named readings in any such family.

## Block-preserving generator

Let $A,C\le L$ and take $B$ arbitrary. Put
$p=(A^{-1}, B^{-1}, C^{-1})$ on $(b,c,e)$ respectively.
On $b$ the $p,Tp$ systems give $W(A^{-1}),W(LA^{-1})$.
The incidence graph of these cycles is connected by the full
cycle $L$, and the prefix equality gives $n+1$ vertices for $n$
edges. Leaf elimination along this tree kills every $b$ letter.
Likewise $p,Up$ kill all the $e$ letters. Restricting the three
systems to the remaining $c$ letters gives the cycle orders
$B^{-1}, C^{-1}B^{-1}, A^{-1}B^{-1}$. Invert each generator
and relator, and conjugate the labels by $B^{-1}$. The result is
$$
                J(A,C,B)=\langle X\mid W(B),W(AB),W(CB)\rangle .
$$
The [fixed quartet comparison](two-fixed-prefixes-for-the-unrestricted-sphere-count.md)
therefore embeds at native size $6n$ with no condition on the
third old permutation. This also shortens the
[four-phase substitution](four-phases-on-one-fixed-quartet-anchor.md)
by one site per index.

### Fixing the entire image

Use the old quartet prefixes on $4r$ sites for $A,C$ in their
displayed order, and any permutation there for $B$. Append five
sites, fixing them in $B$. On these sites let $A$ have one
consecutive triple on the first three. Use the last pair for an
optional transposition in each of $A,C$. Choose those two bits so
that if $B$ is odd then $A,C$ are even, and if $B$ is even then
$A$ is odd and $C$ even. All new arrows in the two prefixes are
noncrossing. The five new letters in $J$ die by singletons and
its old words are unchanged.

Since $n=4r+5$ is odd, $T^2$ supplies the full cycle on $b$
alone, and $U^2$ does the same on $e$. Removing those cycles
from $T,U$ gives the pure block transpositions. Conjugating
the isolated $b$ cycle by powers of $p$ generates on $b$ the
normal closure of $L$ in $\langle L,A\rangle$. The latter
contains the alternating group because $A^2$ is a consecutive
3-cycle and its $L$-translates generate it. Here the consecutive
triples generate $A_4$ on the first four indices and then, by
two-transitivity on the old indices, supply all triples involving
the next index. The isolated normal closure is even and nontrivial,
hence is $A_n$ by simplicity. Conjugating by the block permutations
gives $A_n^3$. The sign vector of $p$ has weight one, so its block
translates give the whole sign quotient. This proves the asserted
wreath image.

The unique 3-cycle in the $b$ restriction of $p$ rules out all
nonidentity common rotations in comparing any two of these actions.
The $c$ restriction then recovers $B$. Thus the $(4r)!$ stabilizers
are pairwise nonconjugate in $F$. If $h_r$ is the number passing,
$$
       h_r/48\le S_{24r+30}.
$$
In the reverse direction $h_r$ is precisely the old quartet count
by the word proof. Thus $\limsup \log h_r/r=\infty$ is equivalent
to $\limsup \log S_N/N=\infty$.

## Cyclic generator of order three

Set
$$
 p(b_i)=c_{Bi},\qquad p(c_i)=e_{Ci},\qquad p(e_i)=b_{Ai},
 \qquad A=(CB)^{-1}.
$$
Write $D=CB$, $Z=B^{-1}CB$, $Y=CBC^{-1}$. Then
$D=BZ=YC$ and $D^2=YDZ$. Conversely the last equation
recovers $B=DZ^{-1}$ and $C=Y^{-1}D$ with $CB=D$, recovering
all three transports uniquely.

Here both prefixes are necessary for a passing action.
Indeed $\langle T,p\rangle$ is transitive by $L_b$ and the cyclic
block action. The [pairwise cycle equality](marked-colour-returns-and-the-components-of-the-four-colour-mother.md#pairwise-planarity-by-counting-the-mothers-relators)
applied to $p,Tp$ gives $c(Tp)=n+1$ since $c(p)=n$.
On $c$, $Tp$ acts by $C$, and its first return to $b$ is
$LAB=LZ^{-1}$. Thus $c(Z)+c(LZ^{-1})=n+1$. For $Up$ use the
$b$ restriction $B$ and the first return $LCA=LY^{-1}$ on
$e$. This gives $Y\le L$.

Write $b_i,c_i,e_i$ also for the corresponding group letters
and assume the prefix tests. The $p$-words are
$$
               b_i c_{Bi} e_{Di}=1.
$$
The $Tp$-words are $W(C;c)$ and $W(LZ^{-1};u)$ for
$u_i=b_i e_{Bi}$. The $Up$-words are $W(B;b)$ and
$W(LY^{-1};v)$ for $v_i=e_i c_{Ai}$.

Eliminate $e$ with the $p$-words. Then
$$
 \begin{aligned}
 u_i &= b_i c_{BZ^{-1}i}^{-1} b_{Z^{-1}i}^{-1},\\
 v_i &= c_{C^{-1}i}^{-1} b_{C^{-1}Y^{-1}i}^{-1} c_{C^{-1}Y^{-1}i}.
 \end{aligned}
$$
Consequently $W(Z^{-1};u)$ telescopes to $W(C;c)$ up to inversion
and conjugacy, since $BZ^{-1}B^{-1}=C^{-1}$. Likewise
$W(Y^{-1};v)$ is equivalent to $W(B;b)$.
The two incidence trees for the prefixes now force $u_i=v_i=1$
at every index. This is an equivalence of normal closures, since
these unit equations also imply all four systems just used.

Thus $e_{Di}=b_{Zi}^{-1}=c_i^{-1}$, or $c_i=b_{Zi}$.
The original $p$-word becomes $b_i c_{Bi}=c_i$, equivalently
$c_{Zi}=c_i c_{BZi}=c_i c_{Di}$. Conversely given these equations
take $b_i=c_{Z^{-1}i}$ and $e_j=c_{Aj}^{-1}$. These satisfy
the $p$-words and both unit families. Renaming $c_i=x_i$
proves the exact presentation, with no extra free factors.

## Lifting the equation

For any group $K$ lift $D$ by $(i,k)\mapsto(Di,kx_i)$ on
$n$ copies of $K$, with $Y,Z$ acting on the index only.
The lifted square equation reads precisely $x_i x_{Di}=x_{Zi}$.
Thus passing is equivalent to uniqueness of the unmodified lift
for every $K$. One may take $K$ to be the presented group itself
to detect failure. A test with only abelian $K$ need not suffice.

Here is a restriction on counting these solutions. Label the
$\langle Y,Z\rangle$-orbits by independent free letters $w_i$
constant within each orbit. Then $x_i=w_i^{-1}w_{Ci}$ satisfies
the lift equations. Indeed $w_{Di}=w_{Ci}$ because $D=YC$, and
$w_{CDi}=w_{CZi}$ since $D=BZ$ and $CB=YC$.
Thus passing implies $C$ preserves each orbit, and $B=C^{-1}D$
does too. The reverse containment holds by definition of $Y,Z$,
so the two orbit partitions agree. In particular gluing different
prefix orbits by otherwise independent solutions cannot contribute
to $M_n$.

If both $Y,Z$ are involutions, so are $B,C$, and $YZ=D^3$.
In a joint orbit the cycles of $D$ are permuted transitively by
$B$ and $C$, each of which inverts $D$. There are at most two
such cycles since $C=DB$. Hence $YZ$ has at most six cycles there.
The root $D$ commutes with $YZ$ and so is specified by a permutation
of at most six cycles and their phase choices, at most
$6!\,s^6$ choices in an orbit of size $s$. This multiplies to
$\exp(O(n))$ over all orbits, including the two Catalan choices
of prefixes. The unrestricted twisted square allows longer cycles.

[Direct checks of the returns, the presentations and the wreath image](verify_three_block_twisted_square.py)
