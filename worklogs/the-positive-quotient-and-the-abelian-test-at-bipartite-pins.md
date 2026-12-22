# A positive quotient and a second test for bipartite pins

Use the [bipartite pinned matching](two-commutator-actions-from-bipartite-pinned-matchings.md)
with rightmost-first products. Write
$$
 R=ST,\quad V=TST^{-1},\quad W=TRT^{-1}=TS,\quad C=SV^{-1}=RW^{-1}.
$$
Assume both pairs $S,V$ and $R,W$ are transitive with
$2c(S)+c(C)=2c(R)+c(C)=t+2$, and $T$ full.
The relevant pinned group $G$ has generators $u_i,v_i$ and rows
$$
 u_1=1,\qquad
 v_{S i}=v_{T^{-1}i}u_i v_i,\qquad
 u_{S^{-1}i}=u_i v_i u_{T i}.
$$
For the matching application choose $1$ on a bridge of the first
incidence graph.

## A positive quotient

There is a surjection from $G$ onto the
[positive commutator presentation](an-exact-commutator-test-for-positive-returns-in-the-nielsen-mother.md)
$$
            w_{S i}=w_i,\qquad \prod_{i\text{ along }O}w_i=1
                     \quad (O\text{ an } R\text{ cycle}).             \tag{1}
$$
Use $w_i=u_i v_i$ and impose just the first family of (1).
The bare equations of $G$ become
$$
                    u_i=w_i u_{W i}=w_i u_{R i}.
$$
Indeed the second bare equation at $S i$ gives the first equality.
The first bare equation at $T i$ gives
$v_{R i}=v_i w_{T i}$ and $w_{T i}=w_{R i}$, giving the second.

These relations force (1). Conversely the products along $W$ hold
as well since $W=S^{-1}R S$. The two steps with source $i$
have the same multiplier, so their mixed circuits also have
identity transport. Thus there is a unique consistent choice of
all $u_i$ given $u_1=1$. For the elementary argument solve along
a tree on sites using the two types of arrows. On changing names
by the computed values, tree arrows have identity labels.
In the adjacency graph of the $R,W$ and mixed circuits join the two
circuits using each arrow. It is connected since the arrows with
a given source meet in a mixed circuit and successive arrows of
one type meet in a pure circuit. Deleting the tree arrows leaves it
connected, since a cut of circuits gives a binary circulation of
arrows and the tree cannot support a nonempty one. With $t+1$
arrows on $t+2$ circuits, leaf stripping now kills every label.
This also verifies the reconstruction over noncommuting groups.

## A symmetric matrix for the full abelianization

Write $L(U)=2I-U-U^{\mathsf t}$ using permutation matrices.
The abelianization of $G$ is the cokernel of any principal
one-site deletion from
$$
                         \Delta=L(S)+L(R)-L(T).                     \tag{2}
$$
Indeed set $x_i=v_i^{-1}$ in $G$ itself and substitute
$u_i=x_{T^{-1}i}x_{S i}^{-1}x_i$. The remaining bare rows are
$$
     x_{R^{-1}i}x_i^{-1}x_{S^{-1}i}
        =x_{T^{-1}i} x_{S i}^{-1} x_i x_{R i}^{-1} x_{T i}.
$$
In additive notation the right side minus the left is (2).
All row and column sums vanish. The pin on $u_1$ has coefficient
sum one, so expressing all $x_i$ relative to any one $x_j$ lets
us eliminate $x_j$ using the pin. The row at $j$ is redundant.

For any simultaneous block quotient of $S,R$, the reduced cokernel
upstairs surjects onto the reduced cokernel downstairs. In fact it
is the lattice of sum-zero vectors modulo $\Delta\mathbb Z^t$,
as seen by dropping one coordinate. Summing over each block maps
onto the corresponding lattice downstairs and intertwines the two
matrices. In particular, triviality upstairs requires every reduced
determinant downstairs to be $\pm1$.

## The difference persists in lifts with all the required cycle counts

Take the [one active pair](eighteen-fixed-blocks-and-one-symmetric-fibre-in-the-modular-mother.md)
on $d$ names. Write $p=K,\ q=X$,
$Y=p q p^{-1},\ Z=q p$. Thus $q$ is an involution with just one
fixed site $j$, and $qY$ is full. Assume
$$
 c(q)+c(Z)+c(YZ)=d+2,\qquad
         \langle h_i\mid h_i h_{p i}=h_{Z i}\rangle=1.
$$
Use $t=5d$ and these cycles, one of each displayed kind per $i$.
$$
\begin{aligned}
 S&:\ (a_i,b_{p^{-1}i},d_i),\quad (c_i,e_{Z i}),\\
 R&:\ (a_i,c_i,b_i),\quad (d_i,e_i).
\end{aligned}
$$
Then (1) is trivial, the two plane tests and the bridge test hold,
and yet every such lift fails (2) by a fixed divisor three.

Indeed call the two kinds of $S$ letters $A_i,E_i$.
The positive words are $A_i E_{Z i} A_{p i}$ and $A_i E_i$.
Eliminating $E_i$ and putting $h_i=A_i^{-1}$ gives the input rows.
The full order $T=S^{-1}R$ cycles the five types
$a,e,b,d,c$, returning on $a$ by $q p^{-1} q p$,
conjugate to the inverse of $qY$.
The permutation $S C S^{-1}=S R S^{-1} R^{-1}$ has routes
$$
  a_i\longmapsto e_{Z p i},\quad e_i\longmapsto b_{p^{-2}i},
   \quad b_i\longmapsto a_{Z i},\quad
  d_i\longmapsto d_{q i},\quad c_i\longmapsto c_{Z^{-1}i}.
$$
Its return on $a$ is $q p^{-1}q p^2$, conjugate to $YZ$.
Hence $c(C)=d+2$, proving both equalities.

For transitivity, if a bit $f$ is invariant under $S,V$ then
$f_i+f_{T i}$ is $S$-constant and sums to zero along $R$,
since $f_{T i}=f_{R i}$. Thus it vanishes by (1) and $f$ is
constant. The $R,W$ test follows by exchanging $S,R$, replacing
$T$ by $T^{-1}$ and using the transpose of the nonsingular
binary incidence matrix of (1). This gives transitivity of
$R,T^{-1}RT$, hence of $W,R$.
At the distinguished $d_j$, the sites $S d_j=a_j$ and
$S^2 d_j=b_{p^{-1}j}$ belong to one $S C S^{-1}$ cycle by the
displayed routes, since $qj=j$. Therefore $d_j,S d_j$ belong to
one $C$ cycle, the bridge condition.

Finally project to the five types, so
$S=(a,b,d)(c,e)$ and $R=(a,c,b)(d,e)$. A reduced determinant of
(2) has absolute value three. Thus the positive quotient and the
two plane actions can retain the full input while the kernel of
the quotient prevents the lift from passing. The input is readable
up to naming once types are marked. The $R$ cycles identify
$a_i,b_i,c_i$ and $d_i,e_i$, the $S$ triples align $d_i$ to $a_i$
and give $p$, and the $S$ pairs give $Z$.

## Creating the bridge at any input

The bridge requirement can be supplied by adding just two names.
Start with $S,R$ satisfying the two plane tests and $T=S^{-1}R$
full, without any bridge assumption. Choose any $i$, put
$k=S i$, and introduce names $a,b$. Extend the original
permutations by fixed points where needed. Take
$$
                    S'=(a,k)S,\qquad R'=(a,b)R .
$$
Then $T'=S'^{-1}R'$ inserts $a,b$ just before $i$ in $T$.
Both cycle counts $c(S),c(R)$ grow by one. With
$F=S C S^{-1}=S R S^{-1}R^{-1}$,
$$
                   F'=(a,k) F (b,R k).
$$
Hence the count of $C$ stays unchanged. The pair $S',R'S'R'^{-1}$
remains transitive, since $S'$ inserts $a$ in an old cycle and
$R'S'R'^{-1}$ does so with $b$. This pair is conjugate to
$S',V'$ by $S'$. Also $W'=S'^{-1}R'S'$ replaces $i$ by $a$
in $W$ and adds $(i,b)$, preserving transitivity with $R'$.
The new name $b$ is fixed by $S'$, giving a bridge.

The pinned group is unchanged. The pin may move from any $u_j$
to any other $u_l$, since on the bare rows the substitution
$u_i\mapsto u_i h,\ v_i\mapsto h^{-1}v_i$ works for common $h$.
Use $h=u_l^{-1}$ to normalize $u_l$ and the analogous inverse
substitution to return. Thus we may retain an original pin
while checking the extra names.

In terms of $w_i=u_i v_i$ the bare rows are
$$
        v_{R i}=v_i w_{T i},\qquad u_{S^{-1}i}=w_i u_{T i}.
$$
On the two new names they say
$$
        v_b=v_a w_b,\qquad v_a=v_b w_i,\qquad
        u_i=w_a u_b,\qquad u_b=w_b u_i .
$$
Consequently $w_b=w_i^{-1}$, $u_b=w_i^{-1}u_i$, $v_b=u_i^{-1}$,
$v_a=v_i$, $w_a=w_i$ and $u_a=u_i$.
The remaining rows give precisely the original system, since
a new right-hand index $a$ or left-hand index $a$ on them
just replaces the old $i$. All substitutions are reversible.
Marking $a,b$ permits erasure of the added names at polynomial cost.

[Checks](verify_pinned_origami.py)
