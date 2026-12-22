# A positive word test on the complement of a cube prefix

Work with the [middle coefficient](cube-middle-coefficient.md) in
the flag mother $\Gamma=A_4*_{C_3}S_3$. Compose permutations
rightmost first. Fix a full cycle $P$ on $m>1$ sites. Vary $L,K$
subject to
$$
    J=L K^{-1}L=P^{-1} K P,\qquad
    N=L K L^{-1}\le P .                                          \tag{1}
$$
Here $\le$ is the prefix order in transposition length. Test
$$
   G=\langle a_i\mid a_i a_{Li}=a_{Pi} a_{KPi}^{-1}\rangle=C_2.    \tag{2}
$$
The number of passes is at most $C_0^m S_{576m}$ for an absolute
constant $C_0$. In particular superexponential growth here suffices
for the lower bound. An additional **necessary** group test uses
just the cycles of $J$ and $C=N^{-1}P$.

## Direct transfer

Put $S=P N^{-1}$, $E=L S$. The identities $L^2=NJ$ and
$J=P^{-1} K P$ give
$$
            L S L^2=L K P=N L S N,
      \qquad E^2 S^{-1} E=N E N S .
$$
Use the middle coefficient triple $(N S,S^{-1},N^{-1})$.
Its product is identity and $N S$ is conjugate to the full
cycle $P$. Also $cN+cS=m+1$ by the prefix condition. This
gives precisely the required transitivity and cycle sum $2m+2$.
On putting $a_j=x_{S^{-1}j}$ in the middle coefficient rows,
they become
$$
             a_j a_{Lj} a_{S L^2 j}=a_{S N j},
$$
which is (2) since $S L^2=K P$. For fixed $P$ the prefix $N$
costs at most $4^m$ choices and determines the coefficient
triple. Then $E$ recovers $L=E S^{-1}$ and $K=L^{-1} N L$.
The [middle coefficient bound](cube-middle-coefficient.md)
gives the asserted estimate.

The direct substitution also works when $P$ has several cycles,
provided $N,S$ are transitive together and
$cN+cS+cP=m+2$. The arguments below use a full $P$.

## Alternative transfer to three lists

Put $s=K P L^{-1}$, $\lambda=L^{-1}$ and $H=L^{-1}s$.
The equation in (1) gives $s=P L K^{-1}$ and $s K\lambda=P$.
On sites $A_i,D_i,B_i$ let $P_0$ act by $P$ on the first list
and fix the rest. Let $Q$ exchange $D_i,B_i$ and fix the first
list. Put
$$
 E A_i=D_i,\qquad E D_i=B_{\lambda i},\qquad
 E B_{\lambda i}=A_{s i}.
$$
With $F=QE$ and $T=E^2 F P_0^{-1}F^{-1}$ we have
$$
          T A_i=B_{\lambda i},\quad T B_i=D_{K i},
                  \quad T D_i=A_{s i}.
$$
Thus $T$ is full with return $P$ to the first list. Also $P_0\le T$.
In $QT$ the $B$ list has permutation $K$ and the other two
lists alternate with return $H$ on the $D$ list. By $P=sK\lambda$
and $H=\lambda s$, $s(KH)s^{-1}=P$ and
$s K s^{-1}=P N P^{-1}$ by $s=P L K^{-1}$.
Hence $K\le K H$ by (1), and $cK+cH=m+1$.
This says $Q\le T^{-1}$, since $cQ=2m$ and
$c(Q^{-1}T^{-1})=c(QT)$.

Set $R=Q^{-1}T^{-1}$. The triple $P_0,Q,R$ is transitive,
its four cycle counts sum to $6m+2$ by the two prefixes,
and $E^2 Q E=R^{-1} E P_0$ by definition. In the middle
coefficient presentation write $a_i,d_i,b_i$ for the letters
of $A_i,D_i,B_i$. The last two lists give
$d_i=a_i^{-1},\ b_{\lambda i}=a_i$. The first list gives
$a_i^{-1}a_{Pi}=b_i a_{s\lambda^{-1} i}=a_{Li} a_{KPi}$,
exactly (2). These eliminations are reversible.

Label the $3m$ names in the order of $T$. The two prefixes
give at most $4^{6m}$ coefficient choices and determine $R$.
For each use the middle coefficient bound at $3m$. Recover
the first list from $\operatorname{supp}(P_0)$, the second by
$E$ and the third by $Q$ from the second. This identifies
$\lambda,s$ and hence $L,K$ up to the $m$ possible origins
of the prescribed $P$. This gives the weaker cost $1728m$. In particular the
cycle structure of $s$ was unrestricted.

## A necessary positive presentation

In a pass $m$ is odd and the binary nullity in (2) is one, by
the [adjugate test](three-letter-square-root.md#checks-and-an-oddness-restriction)
since the exponent matrix has all row and column sums two.
In particular $\langle L,K\rangle$ is transitive by taking
functions constant on its orbits.

Give each $J$ cycle a letter $b_{[i]}$. On each $C$ cycle
$(i_1,\ldots,i_r)$ impose the **positive** product
$$
                    b_{[i_1]}\cdots b_{[i_r]}=1.                 \tag{3}
$$
If (2) holds then (3) presents the trivial group.

Indeed work inside the group (3). Integrate its letters to
values $v_i$ by
$$
                 v_{Ni}=v_i,\qquad v_{Ci}=v_i b_{[i]} .
$$
The bipartite graph of the cycles of $N,C$ with one edge per
site is connected since $NC=P$ is full. It is a tree since
$cN+cC=m+1$. Starting with one edge value 1, propagate
around each newly reached cycle. Equation (3) guarantees
consistency. In particular $v_{Pi}=v_i b_{[i]}$.

Set $a_i=v_i v_{Li}^{-1}$. Since $L^2=NJ$, $LK=NL$
and $KP=PJ$, we obtain
$$
 a_i a_{Li}=v_i v_{Ji}^{-1},
 \qquad
 a_{Pi}a_{KPi}^{-1}=v_{Pi}v_{PJi}^{-1}=v_i v_{Ji}^{-1}.
$$
Thus all $a_i$ coincide with one element of square one. In
fact mapping every letter of (2) to the nonidentity element of
$C_2$ is onto, hence an isomorphism on a pass. Along an odd
cycle of $L$ the equation $v_i=a_i v_{Li}$ now forces that
common value to be 1. Thus $v$ is constant along $L$ and $N$,
hence along $K$ by $N=LKL^{-1}$. Transitivity gives constant
$v$ and triviality of all $b$.

## Recovering all arrows whose rows lost the destination

The incidence matrix counting visits from each $C$ cycle to
each $J$ cycle has full column rank over every field. Thus
$cK=cJ\le cC=m+1-cK$. Moreover each $C$ cycle contains at
most one fixed point of $J$, since two would give identical
unit columns. These conclusions also follow from binary
nullity one alone for odd $m$, using the same integration
over the binary field.

Now fix $L,K$ and prescribe only the arrows $i\mapsto Pi$ at
sites moved by $J$. At the other sites $KPi=Pi$, so (2)
loses those destinations altogether. Even so there is **at
most one completion**. The prescribed arrows give the arrows
of $C=N^{-1}P$ except at fixed sites of $J$. Since at most one
arrow is missing per cycle, every open path must close on
itself, including a path consisting of one isolated site. This
recovers $C$ and then $P=NC$. It rules out obtaining a factorial
by independently reconnecting chains at these sites.

## Allowing the other arrows to move

Use $S=P N^{-1}$ and $M=N J N^{-1}=L^2N^{-1}$. Simultaneous
conjugation by $P$ expresses (3) with one generator per $K$
cycle and one positive word per $S$ cycle. Also $S M S^{-1}=K$.
For fixed $L,K$ the following two cases still give at most
exponentially many $P$.

1. If $S$ commutes with $K$, on each joint orbit it cyclically
   permutes the $K$ cycles. The $S$ words there are powers
   of cyclic rotations of one word listing the generators once
   each. With two or more generators, assigning 1 and $-1$ to
   two of them and zero to the others in the additive integers
   would give a nontrivial quotient. With one generator all
   powers have the same exponent since $K$ is transitive and
   commutes with $S$. Triviality therefore forces $S=1$.
2. If $S^2=1$, it interchanges $K$ and $M$ by conjugation.
   Thus it permutes their joint orbits. Two exchanged orbits
   would have only two-letter words on their union and hence
   a quotient $C_2$ there. So each orbit is preserved. On an
   orbit of size $l$, one image determines $S$ by propagation
   under $K,M$. The product of the sizes is at most $2^m$.

These bounds are conditional on the fixed pair. Counting all
possible pairs $L,K$ requires a separate argument.

[Checks of the middle coefficient transfer, integration and completion](verify_positive_cube_complement.py)

## Charging only the excess inside the joint orbits

Keep $L,K$ fixed, hence $M=L^2N^{-1}$ fixed. For a pass we have
$$
     \operatorname{Orb}(K,M)=\operatorname{Orb}(K,S).
$$
Indeed $M=S^{-1}KS$. A binary function $v$ constant on $K,M$
orbits has $v_{Si}+v_i$ constant on $K$ cycles. These values
sum to zero on each $S$ cycle. By (3) in its conjugated form
all are zero. Thus $v$ is constant on $K,S$ orbits, and the
other direction follows from the formula for $M$.

In an orbit $I$ of $K,M$ put $n_I=|I|$, $k_I=c(K|_I)$,
$D_I=(K^{-1}M)|_I$. With transposition lengths restricted to
the orbit, set
$$
  \delta_I=|S|_I-\tfrac12 |D_I|\ge0 .
$$
These are integers since $D_I$ is a product of a conjugate
of $S^{-1}|_I$ with $S|_I$. The permutation inequality gives
$|D_I|\ge2(k_I-1)$. Since $|S|=cK-1$, the sum of the
$\delta_I$ is at most $o(K,M)-1$.

For prescribed $\delta_I$ the count of $P$ is at most
$$
                C_1^m\prod_I n_I^{2\delta_I}.                   \tag{4}
$$
Indeed $D_I=(K^{-1}S^{-1}K)S$ on this orbit. Thus
$|S|_I+|D_I S^{-1}|_I-|D_I|=2\delta_I$.
Apply the [two-list count](two-orbit-counts-for-the-unrestricted-twisted-cube.md#counting-a-pair-of-permutations-and-their-roots)
to the pair $S,D_I$ on $I$, with $b_I=o(S,D_I)$ there.
Its exponent is $2\delta_I-2(cD_I-b_I)$.
Restoring the names from the fixed permutation $D_I$ uses at
most $cD_I-b_I$ extra powers of $n_I$ as in the
[component labelling argument](two-paired-edge-tests-for-the-middle-coefficient.md#the-relevant-factorial).
This proves (4). The tuples of nonnegative excesses cost at
most exponentially many choices. In particular, $o(K,M)$ of
order at most $m/\log(2m)$ gives an exponential bound at the
fixed pair, as does $\sum_I\delta_I\log(2n_I)=O(m)$ even with
many small orbits.
