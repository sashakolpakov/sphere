# Four star subgroups in the six-involution mother

Take the free product
$$
 M=\mathop{*}_{0\le a<b\le3}\langle s_{ab}\mid s_{ab}^2=1\rangle ,
 \qquad M_a=\langle s_{ab}\mid b\ne a\rangle,\qquad s_{ba}=s_{ab}.
$$
Here we use the four subgroups $M_a$. This changes the subgroup
test from the [twelve cyclic subgroups](nonuniform-digons-and-six-matchings-in-three-pairs.md).
Fixed points are allowed and no common bipartition is assumed.

Use an action on a set $X$ of size $n>1$. Each $M_a$ must be transitive.
Let $H$ be one point stabilizer and put
$$
             J=\left\langle H\cap gM_ag^{-1}: g\in M,\ 0\le a<4
                      \right\rangle .
$$
The generating family is closed under conjugation by $H$.

Write $m$ for the total number of transpositions in the six
involutions, counting them separately. Use two finite checks.

* At $x$ use the simple graph on the four indices with edge $ab$
  present if $s_{ab}x\ne x$. Require connectivity. Choose one of the
  two orientations of the usual rotation of $K_4$ and restrict to
  the present edges. For instance the four orders of neighbours can
  be $(1,2,3),(0,3,2),(0,1,3),(0,2,1)$, or their simultaneous reverses.
  The choice may depend on $x$.
* At $a$ take the graph on $X$ with one edge for each transposition
  of the three involutions in $M_a$. Use at $x$ the order just
  specified at $a$. If $R$ rotates the outgoing darts and $L$
  reverses them, require $c(RL)=2+|E|-n$. This test uses the same
  choices of signs at the four indices.

Count conjugacy classes of $H$ satisfying the checks for some signs
and $H=J$, keeping the six generator names. Denote the count by $D_{n,m}$.
Then
$$
                  D_{n,m}\le 1152\,S_{8m}.                         \tag{1}
$$
For odd $n$ a pass requires **one fixed point per involution**.
Thus $m=3(n-1)$ and unbounded $\log(1+D_{n,3(n-1)})/n$ suffices.
An ordering of the $n$ cosets is never counted.

## Calculating the actual quotient

Use labels $u_a(x)$ in any group. For each transposition
$x\leftrightarrow y$ of $s_{ab}$ impose just
$$
        u_a(x)u_b(x)^{-1}=u_a(y)u_b(y)^{-1}.                       \tag{2}
$$
Pin $u_0(x)=1$ for every $x$ and $u_a(o)=1$ for one $o$ and all $a$.
The presented group is $H/J$.

Indeed a word at $o$ is a path in the Schreier graph. Reverse
directions have inverse labels by the involution relations. A fixed
arrow has label one since its one-letter return belongs to a star.
All closed paths inside a star have product one by the definition of
$J$, with access paths to every starting site. These are exactly
the required relations, by the coset description of the intersections.
By transitivity in each star the label on $x\to y$ there must be
$u_a(x)^{-1}u_a(y)$, using potentials based at $o$. Agreement on the
two stars using the same arrow is exactly (2). Coordinate changes
at $x$ multiply all four potentials on the right by the same factor,
so we may set $u_0=1$. Equivalently pin a tree of the zeroth star
before integrating the other three. These operations give inverse
word substitutions. There are $3(n-1)$ generators and $m$ equations,
so binary rank already requires $m\ge3(n-1)$. For odd $n$ this is
the maximum possible number of transpositions.

For (1) use the complete bipartite graph on $X$ and the four
indices with letters directed from the indices to $X$. The square
for $(ab,xy)$ reads $u_a(x)u_b(x)^{-1}u_b(y)u_a(y)^{-1}$.
The two local graphs are exactly those specified above, with the
same order at both ends of an incidence. All incidences are used.
The [single walk construction](a-single-walk-group-in-the-three-layer-action.md)
therefore gives an action on $4m$ slots of $F(t,p,q)$ with returns
$t,p,q,pt,qt,qp^{-1}$. Its based quotient is $H/J$.
After the at most 48 readings of that action, naming the four
indices takes at most $4!$ choices. The squares recover all the
transpositions and hence the six permutations including fixed sites.
This proves (1).

## A three-block action

Colour the three edges of the directed path $0,1,2,3$ red and those
of $2,0,3,1$ blue. The orientations only specify which way to read
a label. Use three blocks $O,R,B$ of $d$ sites each. For a red edge
$e$ choose a bijection $U_e:O\to R$ and an involution $T_e$ on $B$.
The generator exchanges $O,R$ by $U_e$ and its inverse and acts as
$T_e$ on $B$. For blue edges use $V_e:O\to B$ and $T_e$ on $R$.
At odd $d$ require exactly one fixed site of each $T_e$.
Every star is transitive on the three blocks. The action there
passes (2) since both colours span the four indices.

Here is the entire group calculation on **one block**. Use a triple
$x(i)=(x_1(i),x_2(i),x_3(i))$ at $i\in O$, pinned to $(1,1,1)$
at one site. Use the mutually inverse substitutions
$$
 \begin{aligned}
 F(x)&=((x_1x_2)^{-1},\ x_1x_2x_3,\ (x_2x_3)^{-1}),\\
 F^{-1}(y)&=(y_2y_3,\ (y_1y_2y_3)^{-1},\ y_1y_2).
 \end{aligned}                                                     \tag{3}
$$
Define $(U_*x)_e(j)=x_e(U_e^{-1}j)$ for the red coordinates
and likewise $V_*$ for the blue coordinates. The only tests left are
$$
 \begin{array}{ll}
     [F(U_*x)]_e(j)=[F(U_*x)]_e(T_ej) & (e\text{ blue},\ j\in R),\\
     [F^{-1}(V_*F(x))]_e(j)=[F^{-1}(V_*F(x))]_e(T_ej)
                                      & (e\text{ red},\ j\in B).
 \end{array}                                                       \tag{4}
$$
The two applications of $F$ or $F^{-1}$ act separately at each site.
In particular $3d-3$ letters suffice and the $3(d-1)$ equations
at odd $d$ have bounded length even if all six transports are long
permutations. Each use of (3) means literal substitution.

To verify this take the red directed edge differences
$u_a(i)u_b(i)^{-1}$ in the specified path order. Since $u_0=1$ they
recover all $u_a(i)$. The blue differences are $F(x)$ by multiplying
along the red path, and reading back along the blue path gives its
inverse. The equations exchanging blocks now determine every red
difference on $R$ and every blue one on $B$. Substitution on the
two remaining blocks gives (4) with no other equations. This is
an elimination over arbitrary groups.


Equivalently put one free $z_e$ on each orbit of each of the three
blue $T_e$ on $R$, writing the same letter at both ends of a pair.
Then $x=U_*^{-1}F^{-1}(z)$. Pin the three words of $x$ at $o$ and
compare the red $T_e$ pairs of
$$
                  F^{-1} V_* F U_*^{-1} F^{-1}(z).                \tag{5}
$$
There are $3(d+1)/2$ letters and as many relations. Each component of
(5) has length at most 27, so a comparison costs at most 54 letters.
The group is unchanged because the blue equations in (4) simply
identify letters after an invertible change of free basis before the
pins. The four graph checks still apply to the original permutations.

## Counting lifts without counting site orders

Let $L_d$ count the six bijections and six involutions on named blocks,
each $T_e$ having exactly one fixed point. Count only those satisfying
the rotation and transitivity tests and presenting the trivial group
in (4). Do not count sign choices. For odd $d$,
$$
         L_d\le 3(d!)^3 D_{3d,9d-3}
                    \le 3456(d!)^3 S_{72d-24}.                    \tag{6}
$$
Indeed the projection onto the prescribed three-site action is an
equivariant map, determined by the image of one site. Thus there are
at most three projections, even if the action also has many unrelated
systems of blocks. Given one projection, numbering the fibres costs
at most $(d!)^3$. The named action specifies every input uniquely.
One may prescribe the first transport of each colour to be the
identity, dropping the factor $(d!)^3$ to $d!$. For these normalized
inputs, rooting at the first site of $O$ and counting up to simultaneous
permutations fixing the root instead costs at most $3d$ readings per
conjugacy class by the same argument. Each rooted class has $(d-1)!$
named versions since a commuting permutation fixing a site in a
transitive action is the identity.

## Two independent changes of coordinates

The following simplification can be used before testing new inputs.
If all three blue $T_e$ are the same involution $T$, the first line
of (4) merely requires $x_e$ to be constant on the pairs of
$U_e^{-1}TU_e$, one involution per red coordinate. Indeed the three
equalities hold at the same two sites and $F$ is invertible. If all
red $T_e$ equal $S$, the second line likewise reduces to invariance
of the blue coordinates $F(x)_e$ under $V_e^{-1}SV_e$.
When both conditions hold this is exactly (2) on $d$ sites with
these six new involutions. The local tests at size $3d$ must still
be checked.

For instance use identity transports, $T=(0\,1)(2\,3)\cdots$
and $S=(1\,2)(3\,4)\cdots$ on the odd list $0,\ldots,d-1$.
The union of their pairs is a path. All $x$ coordinates are constant
along both sets of pairs, hence pinned. To check the rotations,
the lifted red generators all agree and so do the blue ones. The
two matchings on $3d$ names form a path, obtained by replacing each
name $i$ by the three consecutive vertices $R_i,O_i,B_i$ in one
direction or the other. At the ends the surviving row edges form
one of the two spanning trees. At each star, one path matching is
doubled. Giving successive sites opposite signs puts the parallel
copies in reverse orders and yields one extra circuit per doubled
edge, as required. This verifies existence at every odd block size.
For unbounded logarithmic rate the remaining counting target in
(6) is a number of named solutions growing faster than
$(d!)^3 C^d$ for every constant $C$ along a sequence.

[Verification of both sets of returns, the free substitutions and the lift](verify_four_star_subgroups.py)
