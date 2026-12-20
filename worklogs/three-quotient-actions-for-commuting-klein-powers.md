# Three quotient actions for commuting Klein powers

Use the [three powers](arbitrary-three-powers-from-one-moving-klein-return.md)
with the same parameters $p,q,r,\epsilon$, $a=(p+q)r+\epsilon$.
The permutations on $m$ sites are
$$
   S=T F\ \text{full},\qquad c(T)+c(F)=m+1,\qquad
   P=M^r,\quad L=T P^{-1},\quad Q=P F.
$$
In this note use separate names for the two power returns,
$$
       D=L^p,\qquad C=Q^q,\qquad A=M^a=D^{-1}C.                 \tag{1}
$$
Thus $A$ is the difference called $D$ in (3) of the three-power
calculation. Only $M$ carries unknown labels. The labelled test
imposes $L^p M^a=Q^q$ with $T,F$ bare.

**Theorem.** Among the solutions of (1) with no nonzero rational
additive labels, the branch
$$
                       P C=C P                                  \tag{2}
$$
has at most $K^m$ choices of $M$ at fixed $T,F$ for an absolute
$K$. This includes every finite label group on that branch.

Since $P$ commutes with $A$, (2) is equivalent to $P D=D P$.
Either $C=1$ or $D=1$ suffices. The theorem also applies if $M$
commutes with $T$ or $F$, since then $P$ commutes with $L$ or
$Q$ respectively. There is no requirement that $C,D$ commute
with each other or that the extra numerical commutations extend
to labels.

## The orbit counts

For a list of permutations, $o(\cdot)$ denotes its joint orbit
count. Use
$$
 \begin{aligned}
 h&=o(T,M),& h'&=o(T,P),&
 e_D&=o(P,D),\\
 j&=o(F,M),& j'&=o(F,P),&
 e_C&=o(P,C),\\
 e&=o(M,C)=o(M,D)=o(P,C,D).
 \end{aligned}
$$
The last equality holds since $A=D^{-1}C$ and
$\langle P,A\rangle=\langle M\rangle$ by coprimality. All of
the following incidence graphs are connected, by transitivity of
$T,F$. The first two columns give vertex sets, the last column
the edges. Each entry names the family of orbits by its count.
An edge joins the two containing orbits.
$$
 \begin{array}{cc|c}
 h & j & e\\
 h'& j & e_D\\
 h & j'& e_C.
 \end{array}                                                     \tag{3}
$$
For example $D$ belongs to both $\langle T,P\rangle$ and
$\langle F,M\rangle$ by (1), and $C$ has the opposite property.

## Tree potentials without the commutation hypothesis

For arbitrary $u$ on the sites give each $M$ arrow from $i$ to
$M i$ the label $u_{M i}-u_i$. The pair
$$
                   b_i=u_i-u_{T^{-1}i},\qquad
                   f_i=u_{F i}-u_i
$$
ranges bijectively, modulo a constant in $u$, over pairs with
zero sums on the $T$ and $F$ cycles respectively. Indeed the
kernel is constant by transitivity and the target dimension is
$2m-c(T)-c(F)=m-1$.

Write $R^*x$ for the vector with entries $x_{R i}$. Set
$\ell=L^*$ and $q_*=Q^*$, and define
$$
    B=\ell+\ell^2+\cdots+\ell^p,\qquad
    J=I+q_*+\cdots+q_*^{q-1}.
$$
Restrict $B$ to the allowed $b$ space and $J$ to the allowed
$f$ space. The labelled equation on these gradients is
$$
                        A^* B b=J f .                            \tag{4}
$$
In fact the only missing increments in the gradient on the
left are the $T$ arrows ending at $L^t A i$, $1\le t\le p$,
and on the right the $F$ arrows starting at $Q^t i$, $0\le t<q$.
The numerical endpoints agree. Since the only allowed labels
are zero, the dimension of the solution space of (4) is exactly
$c(M)-1$, corresponding to $u$ constant on $M$ cycles.

Here are three immediate consequences.
$$
        e_D=h'+j-1,\qquad e_C=h+j'-1,\qquad e=h+j-1.           \tag{5}
$$
For the first, take $y$ constant on $P,D$ orbits and
$b=(\ell^{-1}-I)y$. As $L^{-1}=P T^{-1}$, this is also
$((T^{-1})^*-I)y$. It has zero $T$ sums, and $B b=(I-D^*)y=0$.
The space of such $b$ has dimension $e_D-h'$ since vanishing
also forces $T$ invariance. Setting $f=0$ in (4) forces $u$
constant on $F,M$ orbits, so $\dim\ker B=j-1$. This gives
$e_D\le h'+j-1$, with equality by (3). For $e_C$ take
$f=(I-q_*)y$ for $P,C$ invariant $y$. Here $Q=P F$, and
$J f=(I-C^*)y=0$. This gives $\dim\ker J=h-1$ and the
second equality.

For the last equality, make a bipartite graph with $h'$ and
$e$ vertices and $e_D$ edges, again by containment. It has
$h$ components since $\langle T,P\rangle$ and
$\langle M,D\rangle$ generate $\langle T,M\rangle$. Thus
$e_D\ge h'+e-h$. Substituting the first equality gives the
last, using the first connected graph in (3). All three graphs
in (3) are trees.

## Two quotient actions

Now assume (2). On each orbit of $T,P$, the element $D$ is
central in the induced action, since it commutes with $P,L$.
It therefore has equal cycle lengths within that orbit.
These lengths need not agree on different orbits. Take the
quotient by the $D$ cycles separately in each component,
writing bars for the induced permutations. Let $n_D=c(D)$.
Then
$$
       c(\bar L)=c(L),\qquad c(\bar P)=e_D,
                        \qquad \bar L\bar P=\bar T.
$$
The first fact uses $D=L^p$. The kernel of $B$ consists
exactly of vectors constant on $D$ cycles with zero sums
on both $L,T$ cycles. Indeed subtract successive length-$p$
sums, and conversely sum whole periods on each $L$ cycle.
For a constant vector on fibres, a vanishing cycle sum is
equivalent to vanishing of its quotient cycle sum, since the
former repeats the latter a positive integral number of times.
The incidence matrix of $\bar L,\bar T$ has rank
$c(\bar L)+c(\bar T)-h'$ by connectivity in each component.
Consequently
$$
 \begin{aligned}
 j-1=\dim\ker B
 &=n_D-c(\bar L)-c(\bar T)+h'\\
 &= e_D-h'+2g_D,\\
 2g_D&=n_D+2h'-c(\bar L)-c(\bar P)-c(\bar T).
 \end{aligned}
$$
By (5) this forces $g_D=0$. The usual cycle inequality is
therefore sharp on each component. Call such a pair plane.

In just the same way, $C$ is central on each orbit of $F,P$.
On its quotient $\bar Q=\bar P\bar F$, $c(\bar Q)=c(Q)$ and
$c(\bar P)=e_C$. The kernel of $J$ is the space of vectors
constant on $C$ cycles with zero sums on $Q,F$. Its dimension
$h-1=e_C-j'$ forces plane equality in each component of this
second quotient.

## The third quotient action

Take the quotient by $P$ in each orbit of $P,C,D$, where $P$
is central by (2). On $n_P=c(P)$ quotient sites one has
$$
      c(\bar D)=e_D,\qquad c(\bar C)=e_C,\qquad
                    c(\bar D^{-1}\bar C)=c(M).
$$
For the third identity use $\langle P,A\rangle=\langle M\rangle$.

The two separate kernels already computed and (4) give
$$
 \dim( A^*\operatorname{im} B\cap\operatorname{im} J )
       = c(M)-1-(j-1)-(h-1)=c(M)-e.                             \tag{6}
$$
Let $Y$ denote the $P$-invariant vectors. For any $y\in Y$ the
same telescoping choices $b=(\ell^{-1}-I)y$ and $f=(I-q_*)y$
are allowed, even without $D,C$ invariance. Thus the intersection
in (6) contains
$$
            A^*(I-D^*)Y\ \cap\ (I-C^*)Y .
$$
These spaces lie in $Y$. Their orthogonal complements in $Y$ are
the $A^*$ image of the $\bar D$-invariants and the $\bar C$-invariants
respectively. The intersection of these complements has dimension
$e$. Indeed a $\bar C$-invariant vector in the first complement is
also invariant under $\bar A^{-1}\bar D\bar A=\bar C^{-1}\bar D\bar C$,
equivalently under $\bar D$. Therefore
$$
       c(M)-e\ \ge\ n_P-e_D-e_C+e .
$$
The cycle inequality for $\bar D^{-1},\bar C$ gives exactly the
reverse inequality. Thus the third quotient is plane too.

## Counting and registration

For one connected plane pair on $b$ sites there are at most
$K_0^b$ possibilities up to relabelling. For example, root its
bipartite rotation graph, record a plane spanning tree and mark
the remaining darts in the tree contour. The missing edges form
a noncrossing matching in that contour, by plane equality.

In each of the three quotient families the central permutation is
known up to naming by recording its cycle length $d$ per component.
From a connected quotient pair on $b$ sites there are at most
$d^{2b}$ lifts commuting with that permutation up to naming. In
cyclic coordinates on each fibre, every lifted arrow is a shift.
This costs at most $\exp(O(bd))$ including the choice of $d$.
The argument applies to all lengths including one and to every
component separately.

Use a single incidence graph with nodes for the three component
families $h',j',e$. Join the first and third by the $e_D$ orbits,
the second and third by the $e_C$ orbits. It is connected by
$T,F$, and by (5) it has $h'+j'+e-1$ edges. Thus it is a tree.
The lifts at its nodes specify respectively
$$
             (T,P,D),\qquad (F,P,C),\qquad (P,C,D).
$$
On a link the two sides share either the transitive $P,D$ action
or the transitive $P,C$ action of that link. An isomorphism of
these actions is determined by one image, costing at most the
link size. All link sizes sum to $2m$. This recovers the joint
action, and $M$ follows from $M^r=P$, $M^a=D^{-1}C$ by Bézout.

There is no separate permutation of the links to pay for. Root
the tree, mark the parent orbit at every nonroot node, and order
its children by the remaining orbits in the chosen local numbering,
distinguishing the two kinds of links. Use the resulting plane tree.
The node sizes sum to $3m$, so sizes, tree, parent marks, lifts
and link registrations together cost $\exp(O(m))$. Finally at
fixed $T,F$ the full cycle $S$ allows at most $m$ simultaneous
namings. This proves the bound.

[Checks of the windows, trees and component quotients](verify_three_klein_quotients.py)

## A check with noncommuting returns

On six sites take $T=(0,1)(2,3,4)$, $F=(1,2)(4,5)$, and
$p=q=5$, $r=6$, $\epsilon=1$. Set $M=T F$. Here $P=1$,
$D=T^{-1}$, $C=F$ and $M^a=M$. The $D$ cycles have lengths
one, two and three in different components.

A version with nontrivial $P$ uses seven copies of each site.
Add one modulo seven in the copy coordinate on just the $T$
arrow at site zero. All other $T,F$ arrows preserve it.
Take $P$ to add $-5$ at every site. Form $D,C$ by (1) from
$P,T,F$, then put $M=D^{-1}C P^{-10}$. The checker verifies
$M^6=P$ and the full numerical equation. Both examples have
$C D\ne D C$ and nonsingular rational label matrices. These
examples test the hypothesis used for the exponential estimate.
