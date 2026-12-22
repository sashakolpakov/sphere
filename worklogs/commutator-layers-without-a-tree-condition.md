# Commutator layers with no tree condition

Use rightmost-first products. Choose arbitrary pairs of permutations
$(a_t,b_t)$ on the same $d\ge 2$ names. Suppose
$$
 \langle a_t:t\rangle\text{ transitive},\quad
 \sum_t|a_t|+|a_1\cdots a_s|=2d-2,\quad
 \sum_t |b_t|=d-1,\quad
 \prod_{t=1}^s [a_t,b_t]=1,\qquad [a,b]=a b a^{-1} b^{-1}.         \tag{1}
$$
Require
$$
   k_i^{-1} k_{a_t i}\ \text{constant on each $b_t$ cycle}
                   \quad\Longrightarrow\quad k_i\text{ all equal}            \tag{2}
$$
over every group. **No joint transitivity of the $b_t$ is required.**
In particular there is no requirement that they give a tree.

An active slot $(t,i)$ is one moved by either permutation in its layer.
Use $m$ slots, either active only or all $sd$ slots, and keep the two
permutations on the slots and the cyclic time order of visits at each name.
Write $|p|=d-c(p)$ on $d$ names. The number of resulting records
passing (1),(2), up to simultaneous renaming of slots, is at most
$$
                              96 S_{4m}.
$$
At **fixed** $a_1,\ldots,a_s$, let $L_m$ count labelled lists
$b_1,\ldots,b_s$ passing with $m$ active slots. Then
$$
            L_m\le 96d\,2^m S_{4m},\qquad m\le6(d-1).               \tag{*}
$$
In particular the number of layers can grow arbitrarily. Only
the supports enter the cost. With all slots retained the analogous
bound for the whole list count is $96sd S_{4sd}$.

### Index-$m$ stabilizer in the free mother

On the slots let $R$ advance cyclically in time at each name, and
let $a,b$ act within layers by $a_t,b_t$. In the
[five-return mother](erasing-entire-letter-cycles-in-the-five-return-mother.md)
$\Phi=F(x,y,t)$ use
$$
          x\mapsto Q=a^{-1},\quad y\mapsto P=Q R,\quad t\mapsto E=b.
$$
The actions of $Q,P$ generate $a,R$ and are transitive. We have
$$
 c(Q)=m-\sum|a_t|,\quad c(P)=c(a_1\cdots a_s),\quad
 c(Q^{-1}P)=d,\quad c(E)=m-d+1=c(Q)+c(P)-1.
$$
Indeed, with all slots present, $R Q$ returns to the first layer by
$a_s^{-1}\cdots a_1^{-1}$. Likewise
$(E Q E^{-1})^{-1}P=b a b^{-1} a^{-1} R$ has $d$ cycles. Moving
$R$ to the left gives first return by the inverse of the commutator
product in (1). Removing a slot fixed in its layer by both permutations
only shortens the across-layer circuits. Transitivity in (1) guarantees
at least one visit at every name. Thus both pair equalities hold.

Before identifying the letters on $E$ cycles, the solutions to the
positive words on $P,Q$ are precisely
$$
                    w_i=k_{Q^{-1}i}^{-1} k_i,\qquad k_{R i}=k_i
$$
with $k$ on slots, up to a common left factor. Indeed
$P^{-1}=R^{-1} Q^{-1}$, so the two lists telescope. Conversely
put the label $w_i$ on both arrows $Q^{-1}i\to i$ and
$P^{-1}i\to i$. The pure returns are trivial by assumption, and
the mixed walks taking one arrow and returning by the other have
trivial labels. The plane pair equality gives vertex potentials by
the [two-list elimination](erasing-entire-letter-cycles-in-the-five-return-mother.md#full-group-including-the-extra-generators).
Equality of the labels gives $R$-constancy. Consequently constancy
of $w$ on $E$ cycles is (2) after inversion. This proves triviality
of the positive group. It also gives rank $c(E)$ over the binary
field. The switched pair is transitive since its components give
independent row dependencies in the same occurrence matrix, which
has only one dependency. The five-return criterion gives normal
generation of the index-$m$ stabilizer by the first returns and the
claimed $96 S_{4m}$ bound. All of $a,b,R$ are recovered.

### Recovering the numerical names and layers

Every $b_t$ cycle contains at most one name fixed by $a_t$.
Indeed use a tree of comparisons on each cycle in (2) over the
binary field. Two fixed names would give a zero comparison if joined
directly. There are just $d-1$ comparisons of rank $d-1$ after
pinning a name.

Mark a subset of slots consisting of the first $a$-moved visit
in linear time at each name. On a representative, prescribe the
numerical name of one $R$ cycle. At any identified name the fixed
list of $a_t$ now determines the times at **all** its $a$-moved
slots in cyclic order. Following the corresponding $a$ arrows
identifies their target names. By transitivity this labels every
name. Every nontrivial $b$ cycle contains an $a$-moved slot, which
gives its layer, so the full list is recovered. This costs at most
$d\,2^m$. With all slots present, just one slot's name and time
propagate by $R,a$, giving the alternative cost $sd$. Finally
the support of a permutation has size at most twice its length,
which gives the active bound in (*).

### Independent rotation check

There is also a longer encoding, giving $48\cdot 4^{4m} S_{8m}$.

Use [the single walk bound](a-single-walk-group-in-the-three-layer-action.md)
on two vertices, with one edge $i$ per name. The edge letter is $k_i$.
In one layer abbreviate $a_t,b_t$ by $a,b$. For each surviving slot $i$
insert a walk with letters
$$
               k_i^{-1} k_{a i} k_{a b i}^{-1} k_{b i}.
$$
Call its four occurrences
$S_i^+,T_{a i}^+,T_{a b i}^-,S_{b i}^-$ respectively. Here the signs are
role names. On each physical edge $i$ at both ends rotate the layers in
descending order and within its slot use
$$
                            S_i^-,S_i^+,T_i^+,T_i^-.
$$
There are four occurrences per slot. These walks give exactly (2)
after pinning any edge to one. The order of occurrences is the same at
both ends as required.

On the left the turn matching pairs $S_i^\pm$ with $T_{a i}^\pm$.
On the right it pairs $S_i^+$ with $S_{b i}^-$ and $T_j^+$ with
$T_{\epsilon j}^-$, $\epsilon=a b a^{-1}$. For the circuit count apply
matching then rotation. On the left there is a digon $S_i^+,T_{a i}^-$
per slot, the $T^+$ returns by $a^{-1}$ within the layer, and the $S^-$
steps go to the next layer by $a$. Thus the left count is
$m+(m-\sum|a_t|)+c(a_1\cdots a_s)=2m-d+2$. On the right the $S^+$
and $T^-$ steps stay in their layer and follow $b$ and
$\epsilon^{-1}$ respectively. Each $S_i^-$ goes to $T_{b^{-1}i}^+$
and then to the next layer by $\epsilon b^{-1}$. The count is
$2(m-\sum|b_t|)+d=2m-d+2$. These calculations can be made first
with all slots since removing a slot fixed by $a,b$ simply suppresses
an identity step on the across-layer circuit, and no name loses
every visit. Both turn graphs have $d$ vertices and $2m$ edges.
The left is connected by (1), the right by (2), because a function
constant on all $b_t,a_t b_t a_t^{-1}$ orbits satisfies (2) additively.
This proves both required circuit equalities. To read back, mark each
occurrence by one of its four role names. Slot blocks and cyclic orders
are now explicit, and the two turn matchings recover $a,b$ on slots.
This proves the longer encoding bound.

### Three-layer factorization

Let $D=\eta\xi$ be full with $|\eta|+|\xi|=d-1$. Choose $X,Y,E$ with
$$
   (Y\eta Y^{-1})(X\xi X^{-1})=E D E^{-1},
                 \qquad |X|+|Y|+|E|=d-1.                            \tag{3}
$$
The group test now uses two sets of letters $v_i,w_i$. The products
of $v$ around $\eta$ and $w$ around $\xi$ in forward order are one.
The remaining conditions are
$$
             v_{Y i}=v_i,\qquad w_{X i}=w_i,
                     \qquad v_{E i} w_{E i}=v_i w_i.              \tag{4}
$$
If they force $v=w=1$, the bound for (1) holds with $s=3$, retaining
every choice of $X,Y,E$ at fixed $\eta,\xi$ up to the indicated cost.

Indeed put $\beta=\eta^{-1},\alpha=\beta\xi^{-1}\beta^{-1}$ and
$C=\alpha^{-1}\beta^{-1}=\beta^2 D \beta^{-2}$. Take
$$
 (a_1,a_2,a_3)=(\alpha,C,\beta),\quad
 (b_1,b_2,b_3)=(\alpha^{-1}\beta X\beta^{-1}\alpha,
                     \beta^2 E\beta^{-2},\beta Y\beta^{-1}).
$$
Now $[\beta,b_3][\alpha,b_1]=
\beta^2(Y\eta Y^{-1})(X\xi X^{-1})\beta^{-2} C^{-1}$, so the
commutator equation is exactly (3). Put
$v_i=k_{\beta^2 i}^{-1} k_{\beta i}$ and
$w_i=k_{\beta i}^{-1} k_{\beta\xi i}$.
The cyclic products telescope. Conversely all such $v,w$ integrate
to $k$ up to one left factor, since the $\eta,\xi$ cycles form a
tree on their $d$ incidences. In detail set $z_i=k_{\beta i}$.
Then $v_i=z_{\beta i}^{-1} z_i$, $w_i=z_i^{-1} z_{\xi i}$.
One value on either cycle gives all the others, and the incidence
tree gives consistency. The three tests (2) give exactly (4).

In (3), $P=E^{-1}Y,Q=E^{-1}X$ register two shortest products
of $D$. This differs from the [previous two-product model](registering-two-minimal-products-in-the-mother.md):
we do not require $P,Q$ transitive, the length condition is on three
separate permutations, and all of (4) are retained.

### Folded matching instance

Let $d=2m+1$, $D$ a full cycle, $H$ a reflection with $H D H=D^{-1}$,
and $K=H D$. Choose an arbitrary permutation $E$ and any $p$.
Write $Z=E D^p$, $A=Z K Z^{-1}$, $B=Z H Z^{-1}$.
Let $a,b$ be the numbers of alternating closed components of
$(K,A),(H,B)$ respectively, counting two coincident pairs as one
closed component. Each pair of matchings also has one path, possibly
a common fixed point. Use
$$
    a+b=|E|.                                                       \tag{5}
$$
Put $u$ anti under both $K,A$, and $v$ anti under both $H,B$, with
the convention that a fixed point has value one. Thus each path is
trivial and every closed component contributes one free variable with
alternating exponents. The test asks
$$
                      v_{E i} u_{E i}=v_i u_i                       \tag{6}
$$
to force triviality.

To prove sufficiency use $\eta=H,\xi=K$ in (3). Choose a conjugator
$X$ sending $K$ to $A$, as follows. On a path $0,1,\ldots,2j$ starting
at the fixed point of $K$, take the cycle on the even positions in
decreasing order. On a closed component of size $2j$ use one cycle
of $A K$ and fix its other cycle pointwise. These choices send
$K$ to $A$ by conjugation and have length $j$ on the path and
$j-1$ on the closed component. For any anti-$K$ letters, constancy
on $X$ is exactly being anti under $A$ as well. On the path it
forces all values to one, on a closed component it makes every
other position constant. Use $Y$ similarly for $H,B$. Then
$|X|=m-a,|Y|=m-b$, and $B A=E D E^{-1}$. This proves (3) and
(4), with $w=u$. Conversely in (3) with $\eta=H,\xi=K$,
the two matchings on the left are necessarily $B,A$ for some $p$,
since a reversing involution of $D$ is $D^{2p}H$. Full rank
of (4) in the binary field forces $|X|=m-a$ and $|Y|=m-b$.
Indeed select a path spanning each $X$ cycle, in total $|X|$ edges.
After contracting the $K$ pairs, the selected edges are independent:
they give the $|X|$ equations on anti-$K$ values in the binary field
(one value per pair and zero at the fixed site), and all $2m$ rows
of (4) must be independent. Hence they form a forest on contracted
vertices. On the original sites the selected edges together with
their $K$ images form a forest too. Each contracted tree lifts to
two copies after choosing the sheet labels successively from a root,
with the two copies identified at one vertex if it contains the
fixed site. Thus the product $A K = X(KX^{-1}K)$ uses a forest of
$2|X|$ transpositions and has this length. This equals $2(m-a)$
by the alternating cycle counts. Moreover for anti-$K$ values
anti-$A$ implies constancy on $X$, since it gives constancy on
$A K$ cycles, exactly the lifted tree components. The same proof
applies to $Y$.

At fixed $E,p$ the possible minimal conjugators $X,Y$ cost at
most exponentially many choices because $X$ is a prefix of
$A K$ and $Y$ a prefix of $B H$. Thus (5),(6) capture the growth
question of this entire three-layer reflection specialization.

[Permutation, return and group checks](verify_commutator_no_tree.py).
