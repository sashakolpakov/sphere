# The maximum number of residual cycles in the free mother

In the [three-coefficient test](three-coefficients-and-a-full-order-in-the-free-mother.md)
put
$$
 \begin{gathered}
   H=J Z,\qquad D=Y^{-1}H,\qquad V=U^\ell,\qquad
   W=V^{-1}Y V,\qquad L=Z^{-1}W Z,\\
                 U=J W Z=H L=Y D L .
 \end{gathered}                                                \tag{1}
$$
Use rightmost-first products, $\ell\ge1$ and $|X|=b-c(X)$ on
$b$ sites. Write $k=|Y|=|W|=|L|$ and $d=c(D)$. Fullness of $U$
gives
$$
               b-1\le |Y|+|D|+|L|=2k+b-d .
$$
At $d=2k+1$ there is a direct test with one relation per
cycle of $W$ and one per cycle of $H$. It includes the effect
of the final primitive relation.

## Data and equations

Start with a transitive plane pair $J,Z$ and put $H=J Z$, so
$$
                     c(J)+c(Z)+c(H)=b+2 .
$$
Set $k=c(H)-1$. Choose a permutation $L$ of length $k$ making
$U=H L$ full. Form $W=Z L Z^{-1}$ and $Y=U^\ell W U^{-\ell}$.
Require $Y$ to be a noncrossing prefix of $H$, meaning
$$
                      |Y|+|Y^{-1}H|=|H| .                    \tag{2}
$$
Equivalently $Y$ is a noncrossing prefix on each separate
$H$ cycle. Test the group
$$
   \boxed{\displaystyle
     \left\langle y_i\ (1\le i\le b)\ \middle|\
        \prod_{i\in C}y_i=1\ (C\in W),\quad
        \prod_{i\in C} y_i y_{Zi}^{-1}=1\ (C\in H)
     \right\rangle.}                                           \tag{3}
$$
Read products in forward cycle order, interpreting $C\in W$
as a cycle of $W$, and similarly for $H$. If $W$ is a matching,
its two ends carry inverse letters and fixed sites carry one.
Only $k$ free letters remain after the $W$ equations in general.

**The test is exact.** Group (3) is trivial if and only if
the positive presentation of the three-coefficient test is
trivial. In the jointly transitive case of the dual coefficients
below, the two groups are isomorphic. If joint transitivity fails,
both have nontrivial quotients.

To check the numerical equivalence, equality in the length
bound for (1) forces $|H|=|Y|+|D|$ and $c(H)=k+1$.
Writing the product by shortest lists of transpositions,
each transposition must join two distinct components. Thus
each $Y$ cycle is within an $H$ cycle. Transitivity of $J,Z,Y$
implies that of $J,Z$, and the coefficient cycle count gives
the displayed plane equality. The converse follows by reversing
the counts using (2), which gives $d=2k+1$.
For a fixed plane pair $J,Z$ the number of passing $L$ is
bounded by
$$
                 A^{b+\ell}\sum_{j=1}^{68b+4\ell-2} S_{4j}     \tag{4}
$$
for an absolute $A$. Indeed (1) recovers $U$ from $L$ and
vice versa. For fixed $J,Z$ there are at most $4^b$ choices
of $Y$ by (2), so the [fixed-coefficient bound](three-coefficients-and-a-full-order-in-the-free-mother.md#the-test-on-b-names)
applies after enlarging the constant.

## Two independent sets of differences

Use the [dual plane calculation](dual-plane-coefficients-in-the-free-mother.md)
with
$$
           A=U^{-1}J U,\qquad B=V^{-1}L V,\qquad K=V^{-1}D V .
$$
The symbols $q_i$ denote $V$ labels and
$p_i=q_{Zi}q_{J^{-1}U i}^{-1}$ the induced $U$ labels.
Assume first that $Z,A,B$ are jointly transitive. Before the
primitive relation, labelled commutation is equivalent to
the following conditions on a potential $f_i$ constant along
$K$, normalized by $f_o=1$ at a chosen base site:
$$
 \begin{aligned}
        a_i&=q_i f_i                    &&\text{constant along } Z,\\
        c_i&=q_i f_{W^{-1}i}            &&\text{constant along } J,\\
        q_i q_{W i}^{-1}
           &=f_{(ZV)^{-1}i} f_{(ZV)^{-1}W i}^{-1}
                         &&\text{for every }i.
 \end{aligned}                                                   \tag{5}
$$
Here and below $c_i$ is a group label. For the middle equation
of (5), substitute $i=J^{-1}U j$ in the dual formula for
$q_{J^{-1}U j}^{-1}q_{U j}$. Then $W^{-1}i=Z j$ and
$W^{-1}J i=Z A j$.

On the $d$ vertices given by the cycles of $D$, the moves of
$Y,L$ together connect the vertices since $Y D L$ is full.
Replace each cycle of $Y$ and each of $L$ by a path in its
cycle order, omitting the closing step. There remain $2k=d-1$
edges, so this graph is a tree. Conjugating by $V^{-1}$ gives
a tree on $K$ cycles with moves of $W,B$. Thus the two families
$$
          e_i=f_i^{-1} f_{W^{-1}i},\qquad
          \lambda_i=f_{(ZV)^{-1}i} f_{(ZV)^{-1}W i}^{-1}       \tag{6}
$$
can be prescribed independently subject only to
$$
   \prod_{i\in C}e_i=1\ (C\in W^{-1}),\qquad
   \prod_{i\in C}\lambda_i=1\ (C\in W).
$$
Indeed the $e$ steps follow $W^{-1}$ and the $\lambda$ steps
follow $B$ after changing the indices by $(ZV)^{-1}$. Prescribe
the values on the tree, solve for $f$ from its root using the
indicated left or right differences, then obtain each omitted
step by telescoping. Reversing the order for the $W$ paths
keeps the same tree if the same undirected edge is omitted.

The required values in (6) are
$$
                e_i=a_i^{-1}c_i,\qquad
                \lambda_i=a_i c_{W i}^{-1}.                  \tag{7}
$$
In particular the two sets of cycle requirements now coincide.
Inverting the reverse product of $e_i$ gives the product of
$y_i=c_i^{-1}a_i$ in forward order. The product of the
$\lambda_i$ is a cyclic shift of that word. Conversely, given
$a_i,c_i$ constant on $Z,J$ with the $W$ products of $y_i$
trivial, (7) determines $f$ by the tree and $q_i=a_i f_i^{-1}$
satisfies (5). This proves the equivalence over arbitrary groups.

## Integration on the plane pair

The remaining task before the primitive relation is to write
$y_i=c_i^{-1}a_i$. This is possible exactly when the $H$
products of (3) hold. Necessity follows from
$$
                 y_i y_{Zi}^{-1}= c_i^{-1}c_{Zi}
                                           = c_i^{-1}c_{H i}.
$$
For sufficiency make the bipartite incidence graph on $J,Z$
cycles with each $i$ a directed edge from its $J$ vertex to its
$Z$ vertex. Each $H$ product is a closed walk on this graph.
Choose a spanning tree. The complementary edges join the $H$
cycles as a tree, each edge $i$ joining the cycles of $i$ and
$Z^{-1}i$. Indeed this second graph before deleting edges is
connected since $H,Z$ generate $J,Z$. A nonempty cut supported
on the first spanning tree would give a nonzero circulation
on it by adding the oriented $H$ walks on one side of the cut.
Each $i$ occurs once in each direction, so the circulation is
supported exactly on the cut. This proves connectivity of the
complement, which has $c(H)-1$ edges by the plane equality.

Set $\widehat a_o=1$ and solve for $\widehat a,\widehat c$
on the first spanning tree. The adjusted edge labels
$\widehat c_i y_i \widehat a_i^{-1}$ equal one there and
still have identity products around the $H$ walks. Each leaf
of the complementary tree now forces the value of the single
remaining edge in that walk. Deleting the leaves proves the
claim and shows that every solution has the form
$$
                    a_i=g\widehat a_i,\qquad c_i=g\widehat c_i
$$
for one free value $g$.

## The last word and the disconnected case

Use the primitive relation
$q_o=\prod_{j=0}^{\ell-1} p_{U^j o}$. We have $q_o=g$ by the
two normalizations. Also $p_i=q_{Zi}q_{W Z i}^{-1}=\lambda_{Zi}$,
so all $p_i$ are $g\widehat p_i g^{-1}$ with
$\widehat p_i=\widehat a_{Zi}\widehat c_{W Z i}^{-1}$.
Thus the relation is equivalent to
$$
                         g=\prod_{j=0}^{\ell-1}\widehat p_{U^j o}.
$$
It eliminates $g$ without any further condition. This proves the
isomorphism with (3).

If $Z,A,B$ are not jointly transitive, the dual orbit bound
already rules out triviality of the positive group. For (3)
assign $f_i$ a free letter for its $Z,A,B$ orbit, using one on
one orbit. Put $a_i=f_i$ and $c_i=f_{W^{-1}i}$. These are
constant on $Z,J$ respectively since $W^{-1}J W=Z A Z^{-1}$.
Moreover $y_i=c_i^{-1}a_i=f_{W^{-1}i}^{-1}f_i$ telescopes in
the forward $W$ order and has the required $H$ products.
It gives a nontrivial image because $W,B,K$ are jointly transitive
by the tree argument, and $K=Z A B^{-1}$. Thus some $W$
step changes the assigned orbit. This proves the stated
equivalence in all cases.

[Checks of the two trees, orientations and exact group substitutions](verify_maximum_cycle_defect.py)
