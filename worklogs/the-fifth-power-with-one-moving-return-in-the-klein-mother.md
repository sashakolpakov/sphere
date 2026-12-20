# A fifth power with one moving return in the Klein mother

The [eleven-square word](a-noncrossing-matching-from-one-moving-return-in-the-klein-mother.md)
has a thirteen-square variant. Fix permutations $F,T$ of $m$ sites
with $S=T F$ full and $|T|+|F|=m-1$, where $|X|=m-c(X)$.
Consider solutions $M$ of
$$
                        T M^{-1} T M^5=(M F)^3.                \tag{1}
$$
For each numerical solution put arbitrary group labels on the
arrows of $M$, keeping $T,F$ bare. A solution passes if requiring
(1) as labelled permutations forces every label to be one over
every group. Permutation products act rightmost first and labels
multiply in traversal order. The number of passing solutions at
fixed $T,F$ is bounded by
$$
                          48(52m)^2 S_{104m}.                   \tag{2}
$$
In particular, extra numerical identities used to choose a solution
do not impose any extra relations on its labels.

## Fixed permutations and transports

Use the [one-moving-return test](imprimitive-registrations-in-the-klein-square-mother.md#one-moving-return-of-the-common-rotation).
On $0,\ldots,51$ use $A,Z$ given by bitwise XOR with $1,2$
respectively. The cycles of $H$, numbered from zero in the following
order, are
$$
\begin{array}{lll}
(2,50,47,46,44,34,32)&(0,38,35)&(6,3,33,36)\\
(1,4,42,39)&(10,7,37,40)&(5,8,43)\\
(9,12,41)&(14,11,13,16)&(18,15,17,20)\\
(22,19,21,24)&(26,23,25,28)&(30,27,49)\\
(31,51)&(29,45,48).
\end{array}
$$
Directly, $H,A$ and $H,Z$ are separately transitive and $H A,H Z$
have fourteen cycles each. All transports are identity except
$$
               h_{32}=T F,\qquad z_{32}=F,\quad z_{34}=F^{-1},
                        \qquad z_{44}=T,\quad z_{46}=T^{-1}.
$$
The root return makes both lifted pairs transitive. The lifted
$H$ and $H A$ each have a single prescribed full return and all
others trivial. For $H Z$ there are singleton base cycles at
$32,44$ with returns $F,T$. Its remaining changed steps are at
the end of
$$
              (2,38,6,42,10,43,9,13,17,21,25,49,31,45,46,34)
$$
and their product is $(T F) F^{-1} T^{-1}=1$. Thus the three lifted
cycle counts all equal $13m+1$.

## Reading and reconstructing the registration

Write $g_i$ for the registration on $H$ cycle $i$, taking $g_0=1$.
The root labels are all one by a single pin and the full return.
Between turns $i$ and $i+1$ modulo fourteen, use the entry in
position $i$, numbered from zero, of
$$
 M^{-1},F^{-1},M^{-1},F^{-1},M^{-1},F^{-1},
                  M,M,M,M,M,T,M^{-1},T.                       \tag{3}
$$
Direct the underlying edge forwards for a positive letter and
backwards for a negative letter. These edges have transport one.
Add two loop edges at turn zero in positions $14,15$, with transports
$F,T$ respectively.

Each square compares two consecutive directed edges of one of
the following lists, in the given order.
$$
 \begin{array}{c|l}
 M&0,2,4,6,7,8,9,10,12\\
 F&14,1,3,5\\
 T&15,13,11 .
 \end{array}
$$
Indeed, in square $j$ the slots $4j,4j+1$ are their tails and
$4j+2,4j+3$ their heads, using the displayed numbering of $H$ cycles.
The second edge in each square gives the tree of positions $1$
through $13$. The square condition equates the values
$g_v^{-1} z g_u$ on the two edges, where $u,v$ are tail and head
and $z$ is the transport. Consequently each list has one common
value. For the last two these are the bare $F,T$ by their loops.
Name the first value $M$.

Writing $X_i$ for the signed entry in (3), we get
$g_{i+1}=g_i X_i^{-1}$. Thus $g_0=1$ determines every $g_i$,
and the closure condition is $X_{13}\cdots X_0=1$, exactly (1).
Conversely this recursion produces the unique normalized registration
for every such $M$, including with labels. At $m=1$ the word gives
$M^4=M^3$ and hence the base passes. The
[forgetting inequality](imprimitive-registrations-in-the-klein-square-mother.md#the-cost-of-forgetting-the-blocks)
now gives (2).

## A numerical specialization

Define $L=T M^{-1}$ and $Q=M F$, so $L Q=S$. Equation (1)
is precisely
$$
                           L^2 M^6=Q^3.                        \tag{4}
$$
Thus for even $m$ one can take $M^6=1$ and $L^2=Q^3=S^{m/2}$
numerically. In the label test the full six successive labels
in (4) must still be read. The right side is bare only when
its labels have actually been proved trivial.

[Checks of the base, the word and the lifted pairs](verify_klein_fifth_power.py)
