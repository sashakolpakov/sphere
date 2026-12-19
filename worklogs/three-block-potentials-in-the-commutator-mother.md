# Three-block potentials in the commutator mother

Products here act **from left to right**. Write $c(U)$ for cycle
count and $|U|=d-c(U)$ on $d$ letters. A pair is plane if it acts
transitively and the three cycle counts of the factors and product
sum to the degree plus two.

On blocks $0,1,2$ use $A=(0\,1)$ and $W=(1\,2)$. On fibres of
size $d$ use identity transports on $0\to1$ for $A$ and $1\to2$
for $W$. Put $Q,P$ on $1\to0,2\to2$ for $A$, and $S,R$ on
$2\to1,0\to0$ for $W$. The following family has one free full
cycle $s$ and a comparison of two commutators,
$$
 s=P^{-1}Q\text{ full},\qquad
 |P|+|Q|=|R|+|S|=d-1,\qquad
 C=R^{-1}sRs^{-1}=S^{-1}P^{-1}SP .                              \tag{1}
$$

## Exact test and count

Count simultaneous classes of $(P,Q,R,S)$ satisfying (1) for
which the following implication holds in every group. For a
potential $f$ on the $d$ letters set
$$
   x_i=f_{i s^{-1}}^{-1}f_i,\qquad y_i=f_i^{-1}f_{iP}.
$$
Then require
$$
       x_{iR}=x_i,\qquad y_{iS}=y_i
                  \quad\Longrightarrow\quad f\text{ constant}.    \tag{2}
$$
If $B_d$ counts these classes, then
$$
                          B_d\le576\, S_{48d}.                    \tag{3}
$$

Indeed the first return of $A W A^{-1} W^{-1}$ to block zero is
$$
           P^{-1}Q R Q^{-1} S^{-1} P S R^{-1}=1
$$
by (1). Its block permutation is a three-cycle. Thus there are $d$
commutator cycles, and $c(A)=c(W)=d+1$. Also $A$ and $W^{-1}AW$
are transitive together. From block zero, reach block two by
$W^{-1}AW$ with transport $R^{-1}$. The $A$ loop there and the
square of $W^{-1}AW$ at block zero give $R^{-1}P R,R^{-1}Q R$,
which generate a full cycle. It follows that $(A,W^{-1}A^{-1}W)$
is plane.

Use a letter per cycle of $W$ and take the products on $A$ cycles.
The letters on block zero are $x_i=x_{iR}$, those on the other
two blocks $y_i=y_{iS}$. The products are precisely
$$
     \prod_{i\text{ around }Q} x_i y_i=1,\qquad
     \prod_{i\text{ around }P} y_i=1                             \tag{4}
$$
on each individual cycle in forward order. The potentials above
solve both lists, since $x_i y_i=f_{iQ^{-1}P}^{-1}f_{iP}$.
Conversely the two lists specify potential differences on
the cycles of $P^{-1}QP$ and $P$. Their incidence graph, with
one edge per site joining its two cycle vertices, is a tree.
It is connected by fullness of $s$ and has $d+1$ vertices.
Choose one potential, propagate around each cycle reached, then
continue across the tree. Products (4) are exactly the consistency
conditions. Thus (2) is necessary and sufficient, even for
nonabelian groups.

Apply the [two stars](two-stars-and-transposition-in-the-four-block-mother.md#choosing-the-common-full-cycle)
to $A,W$ on $3d$ letters. Choosing a shortest factorization and
a tree among the factors works for cycles of arbitrary lengths.
The matching construction has $6d$ darts. Its hub is unique since
$c(A)>1$. Reading that hub and its paired leaves recovers $A,W$
up to simultaneous naming, without choosing a starting dart.
The [alternating-circuit bound](alternating-circuits-in-the-four-block-lift.md)
gives at most $192\,S_{48d}$ such classes. An equivariant
projection onto our named three blocks has at most three choices
by transitivity. For any projection the two identity tree arrows
identify the three fibres up to common naming. This proves (3).

## A forced tree on the commutator cycles

For every pass put
$$
    H_R=\langle R,sRs^{-1}\rangle,\qquad
    H_S=\langle S,P^{-1}SP\rangle .
$$
Make a bipartite graph on the two lists of orbits, joining the
two containing orbits by one edge per cycle of $C$. This graph
is a tree. On each respective orbit the pairs
$(R^{-1},sRs^{-1})$ and $(S^{-1},P^{-1}SP)$ are plane.

To see connectivity, an additive potential constant on joint
orbits of $H_R,H_S$ satisfies (2)'s two equalities. Hence even
binary rank forces one joint orbit. Write $r,u$ for the numbers
of orbits in the two lists. The permutation cycle inequalities give
$$
       2c(R)+c(C)\le d+2r,\qquad
       2c(S)+c(C)\le d+2u .
$$
Since $c(R)+c(S)=d+1$, we get $c(C)\le r+u-1$. Connectivity
gives the reverse, proving both claims.

## A signed permutation on a path

Take $d=2m+1$, indices modulo $d$, and
$$
      i s=i+1,\qquad i Q=-i,\qquad P=sQ .
$$
Choose an integer $a$ and a permutation $L$ commuting with $Q$.
It fixes zero. Put $R=s^a L$ and $J=L^{-1}P L$. There is a
choice of $S$ satisfying (1) whenever
$$
            2c(s^a L)+c(sL^{-1}s^{-1}L)=d+2 .                   \tag{5}
$$
For that choice the test (2) is exactly
$$
\begin{gathered}
 x_{iR}=x_i,\qquad y_{iP}=y_{iJ}=y_i^{-1},\qquad
 y_i=1\text{ if }iP=i\text{ or }iJ=i,\\
 x_i y_i x_{-i}y_{-i}=1\ (i\ne0),\qquad x_0 y_0=1
                  \quad\Longrightarrow\quad x_i=y_i=1.
\end{gathered}                                                    \tag{6}
$$

The two near-perfect matchings $P,J$ have one path, possibly a
single site, and $t$ alternating circuits. The product
$PJ=sL^{-1}s^{-1}L$ has $2t+1$ cycles. On each circuit write the
pairs as $b_i P=a_i,\ b_i J=a_{i-1}$ with indices cyclic.
Map $a_i$ to $a_{i-1}$ by $S$ and fix $b_i$. Do the same on the
path, with $a_0$ fixed by $P$, $a_k$ fixed by $J$, pairs indexed
$1,\ldots,k$, and $a_0 S=a_k$. This gives $S^{-1}P S=J$ and
$|S|=m-t$, which is $c(R)-1$ by (5). The commutator equality
in (1) follows from $R^{-1}sR=JQ$. The $P$ list of (4) with
$y_{iS}=y_i$ now gives exactly the $y$ conditions in (6).

For a test using only $x$, put $F_i=x_{-i}\cdots x_i$ for
$0\le i\le m$ in numerical order. Require $F_m=1$ and extend
by $F_{-i-1}=F_i^{-1}$. With $x_{iR}=x_i$ the remaining
conditions are
$$
             F_{iL}=x_{-i-a}\cdots x_{i-a}
                          \qquad (0\le i\le m).                 \tag{7}
$$
Indeed the $Q$ products give $y_i=F_i^{-1}$ by induction.
The same induction in the $L$ order uses $x_{iL}=x_{i-a}$,
since $R=s^aL$. Conversely (7) imposes the reversed-pair
condition for $J$ by that recurrence and the $Q$ products. More
explicitly, writing $z_i=y_{iL}$, the recurrence gives
$x_{iL} z_i x_{(-i)L}=z_{i-1}$ for $1\le i\le m$. Hence
$z_{-i}=z_{i-1}^{-1}$ and $z_m=1$. The last identity uses
that the shifted full product is a cyclic rotation of $F_m$.

## Changing the power by repeating each slot

For $a=1$ let $\Gamma$ commute with negation on $2n+1$ slots
with shift $\bar s$. Keep zero single. Replace every other slot by
$w\ge1$ consecutive sites in the shift order. The lifted $L$ sends
one block to its $\Gamma$ image preserving internal order. Opposite
blocks correspond in reverse order under negation, so this $L$
still commutes with $Q$. Now $m=nw$ and (5) becomes
$$
       2c(\bar s\Gamma^w)+c(\bar s\Gamma^{-1}\bar s^{-1}\Gamma)
                   =2n+3.                                       \tag{8}
$$
Indeed $sL$ has first return $\bar s\Gamma^w$ on last sites,
including zero, and every cycle meets that set. The commutator
fixes all interior slots other than last sites, on which it induces
the displayed smaller commutator. If $b_i$ denotes the $x$ value
at a last site, the product of $x$ around a nonzero block $i$ in
shift order is
$$
                b_{i\Gamma^{w-1}}\cdots b_{i\Gamma} b_i .
$$
This follows by advancing each site to a last site by $sL$.

[Permutation identities, potential labels, orbit trees, signed
paths and repeated slots](verify_three_block_commutator.py)
