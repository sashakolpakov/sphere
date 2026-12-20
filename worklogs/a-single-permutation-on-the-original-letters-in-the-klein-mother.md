# One permutation on the original letters in the Klein mother

This is a direct use of the [parity subgroup of the dihedral mother](two-first-return-words-in-a-dihedral-mother.md#the-parity-subgroup-and-a-single-moving-permutation).
It shortens the [eight-site transfer](eight-site-components-on-the-fixed-modular-path.md)
and gives a new option for making the subgroup test pass.
A separate list indexed by the cycles of the unknown permutation
can kill a residual group from the other list.

Fix $g\ge1$. Take three copies $U_i,V_i,Y_i$ of $g$ names.
Use rightmost composition and put $C=\prod_i(U_i\, V_i\, Y_i)$.
Fix any permutation $D$ on these $3g$ sites with
$$
     \langle D,C\rangle\text{ transitive},\qquad
             c(D)+c(DC)=2g+2 .                                    \tag{1}
$$
Choose **any** $\sigma\in S_g$. Set
$$
    F U_i=U_{\sigma^{-1}i},\quad
    F V_i=Y_{\sigma^{-1}i},\quad
    F Y_i=V_{\sigma i}.
$$
Use $g$ generators $x_i$. Define
$$
       z_{U_i}=z_{V_i}=x_{\sigma^{-1}i}^{-1},\qquad z_{Y_i}=x_i.
$$
Impose the forward products
$$
   \prod_{i\in L}x_i=1\quad (L\text{ a cycle of }\sigma),
    \qquad
   \prod_{j\in K}z_j=1\quad (K\text{ a cycle of }DF).               \tag{2}
$$
Let $M_g$ be the maximum number of choices giving the trivial
group at fixed $D$. There is an absolute constant $K_0$ such that
$$
     S_N^{(1)}\le K_0^g M_g\quad(g=N+1),\qquad
                        M_g\le 192g\, S_{8g}.                      \tag{3}
$$
Thus to get a superexponential lower bound one can use even a
family with a vanishingly small fraction of all permutations.
The required scale for the fraction is
$\exp(-g\log g+g f(g))$ with $f(g)$ unbounded above. Neither
connectedness nor a particular cycle count is required of
$\sigma$ or $DF$.

## The mother and its conjugacy classes

Use $\Lambda=\langle a\rangle *\langle e,b\rangle=
\mathbb Z * V_4$ with the three return words $a,ae,ab$.
Here $e,b$ are distinct commuting involutions, and the four-group
acts freely. These three words give the parity-subgroup list
in the linked reduction, up to free generator change and conjugacy.
Let $A,E,B$ denote the permutations. Assume
$$
         \langle A,E\rangle\text{ transitive},\qquad
                    c(A)+c(AE)=2g+2
$$
in degree $4g$. The based first returns of $a,ae$ kill the
whole stabilizer in $\langle a,e\rangle$. Indeed after imposing
the $a$ cycles, use their incidence rotation with edges the $E$
pairs and faces the $AE$ cycles. The equality gives a tree on
the faces complementary to a spanning tree on the vertices.
The face words eliminate the remaining labels from its leaves.
Equivalently, one can gauge all $A,E$ arrows to one uniquely
when based at one site.

The remaining labels $x(i)$ are on the $B$ arrows. They satisfy
$$
       x(Ei)=x(i),\qquad x(Bi)=x(i)^{-1},\qquad
                   \prod_{i\in L} x(i)=1\quad(L\in\operatorname{Cyc}(AB)).
                                                                    \tag{4}
$$
The first two rules are precisely the four-group relations.
Thus (4) is the point stabilizer modulo the internal normal
closure of the three families of returns.

This also gives a direct size bound. In the four-colour mother
use matchings $1,A,AE,AB$ on the two shores. After the identity
arrows have been pinned the three differences between the last
three matchings are $E,B,EB$. All three act freely with order
two, so the first returns of the differences give precisely the
relations of $V_4$. In detail, writing $u=ae,v=ab$, the three
squares are $(a^{-1}u)^2,(a^{-1}v)^2,(u^{-1}v)^2$. The other
three returns are exactly $a,ae,ab$. By the existing
[four-colour stabilizer criterion](torsion-generated-four-generator-coxeter.md#from-a-subgroup-to-a-triangulation)
a pass gives a sphere on $8g$ tetrahedra. The four colours and
a shore have at most 48 readings after forgetting them. At
fixed $A,E$ at most $4g$ renamings commute with both since
one image determines a commuting permutation on a transitive
set. This accounts for conjugacy in the second inequality of (3).

## The fourth set of sites

Add sites $X_i$ and set
$$
 \begin{array}{ll}
 E=(X_i\,Y_i)(U_i\,V_i)\quad\text{over all }i,&
 B=(X_i\,U_{\sigma i})(Y_i\,V_{\sigma i})\quad\text{over all }i,\\
 A U_i=X_i,\quad A X_i=D U_i,&
 A Y_i=D Y_i,\quad A V_i=D V_i .
 \end{array}
$$
The first return of $A$ off the $X$ set is $D$, and that of
$AE$ is $DC$. No cycle stays on the deleted sites. The joint
orbits of $A,E$ correspond to those of $D,C$ because the
$E$ steps and $U_i\mapsto X_i$ connect each quartet.
Thus (1) is precisely the required coefficient test. The
four-group acts freely by the definitions. Set $x(X_i)=x_i$.
The $AB$ cycles on the $X$ set give the first list of (2).
On its complement $AB=DF$ and its $B$ labels are exactly $z$.
This proves (2) with no further tests. Reading $B$ at $X_i$
recovers $\sigma$.

## The reverse construction

Use the [one added slot per pole](eight-site-components-on-the-fixed-modular-path.md#one-new-slot-at-every-pole)
for a native one-vertex signed list. Keep the old words and the
new ones. Write $\lambda$ for the cyclic orders of length four,
$t$ for the turn involution and $J$ for the involution matching
occurrences across opposite poles. Each of $\lambda,t,J$
exchanges the two bits in the linked calculation and
$J\lambda J=\lambda^{-1}$. We have
$c(t\lambda)=2g+2$, and $t,\lambda$ are transitive together.

On the $4g$ sites of bit zero take
$$
                  A=t\lambda,\qquad E=\lambda^2,\qquad
                         B=\lambda^{-1}J.
$$
Then $E,B$ generate free four-groups on the two pairs of
slots at opposite poles. The two bit restrictions of
$t\lambda$ have the cycle counts of $A$ and $AE$ since $t$
conjugates $t\lambda^{-1}$ to $(t\lambda)^{-1}$ and exchanges
bits. Every two-step word in $t,\lambda$ preserving bits is
generated by $t\lambda,\lambda^2$. This proves the coefficient
conditions. The cycles of $AB=tJ$ on these sites read the
signed words in one orientation each. The other bit would give
the inverse readings. The old words already suffice to give
the trivial group.

Take the $g$ added sites of bit zero as $X$. Since $t$ pairs
added sites to added sites, $U=A^{-1}X=\lambda^{-1}tX$ is the set
of bit-zero predecessors of the added sites of bit one.
Each pole has just one added site, hence $X,EX,U,EU$ partition
the entire set. Also $BX=U$ since $J$ pairs added sites.
Name $X_i$ arbitrarily, set $U_i=A^{-1}X_i$, $Y_i=EX_i$,
$V_i=EU_i$. This is exactly the construction above.
In particular the extra words are precisely the cycles of
$\sigma$ and the old words are the $DF$ list.

The inverse reads the old signed list directly from $DF$ and
the indicated signs. This determines the original input by
the [native signed inverse](../sphere-whitehead-presentations.md).
Up to renaming the indices, coefficients $D$ have exponential
inventory. Use the connected plane incidence rotation $D,C$
in (1) with one selected $U$ at each triple. A rooted spanning
tree with ordered children and a noncrossing pairing of the
remaining half-edges gives a linear-bit code, including the
vertex types and selected sites. The indices can be named in
that traversal order. Hence the first inequality of (3) follows.


## A criterion for the extra words to matter

There is an exact rank formula for what the $\sigma$ words can
repair. Use the two orbit lists
$$
       \mathcal U=\operatorname{Orb}(A,B),\qquad
       \mathcal V=\operatorname{Orb}(AE,EB).
$$
Form a bipartite graph $\mathcal H$ with one edge per $AB$ cycle
joining its two orbits. It is connected since the two lists
together generate $A,E$. Write $\mathcal H_\sigma$ for the
spanning subgraph retaining just the $X$ cycles.

Suppose (2) passes at least over $\mathbb F_2$. Then
$$
 \dim_{\mathbb F_2}\operatorname{Hom}
       (\langle x\mid DF\text{ words only}\rangle,C_2)
                =\beta_1(\mathcal H_\sigma).                      \tag{5}
$$
In the exact group test one can delete the equations of
**any forest** in $\mathcal H$. Hence if the right hand side
vanishes, all the $\sigma$ words already follow over arbitrary
groups. For positive right hand side one can keep just that
many $\sigma$ words by deleting a spanning forest there.

Indeed let $u,v$ count the two sets of orbits. At each vertex
the binary return rows sum to zero by pairing across $B$ or
$EB$. These give $u+v-1$ independent dependencies. On the
other hand the two permutation inequalities give
$$
  c(A)+c(AB)\le 2g+2u,\qquad c(AE)+c(AB)\le 2g+2v.
$$
Adding gives $c(AB)\le g+u+v-1$. Full rank therefore forces
equality in both and every dependency is a cut. Those supported
on the $DF$ words have dimension $c_0(\mathcal H_\sigma)-1$,
where $c_0$ counts components. Subtracting ranks proves (5).
On each orbit the rotation $A$ with pairing $B$, or $AE$
with pairing $EB$, has plane equality. Since labels invert
across either pairing, one missing cycle word follows from
the others by complementary tree elimination. Removing leaves
gives the forest rule.

## Simultaneously repairing a free group of growing rank

Take $D$ acting by $u,v,y$ within the three respective lists.
Condition (1) is joint transitivity on the $g$ indices and
$$
               c(u)+c(v)+c(y)+c(u y v)=2g+2 .
$$
The $DF$ equations then split. On the $U$ list they are the
products of $x_{\sigma^{-1}i}^{-1}$ around $u\sigma^{-1}$.
Starting on $Y$ the other equations are the products
of $x_i x_{\sigma^{-1}v\sigma i}^{-1}$ around
$y\sigma^{-1}v\sigma$. These formulas allow varying both
products while keeping all the $\sigma$ words.

In particular let $u$ be the numerical full order, with $v=y=1$.
The second products vanish freely. At $k=c(\sigma)$, every
noncrossing $\sigma$ in $u$ gives
$$
    \langle x\mid DF\text{ words}\rangle=F_{k-1},\qquad
    \langle x\mid DF\text{ words and }\sigma\text{ words}\rangle=1 .
$$
Indeed the first products alone are on disjoint sets of letters
and there are $g+1-k$ of them. Add the $\sigma$ words. The
incidence graph between the two lists, with a shared letter as
edge, is connected since $u$ is full. It has $g+1$ vertices
and is a tree, so all letters die by deleting leaves. Conversely
outside the noncrossing set the two lists together have fewer
than $g$ words by parity and the cycle inequality. Thus the
number of repairs at fixed $k$ is precisely the Narayana number
$\binom{g}{k}\binom{g}{k-1}/g$. Taking $g=2r$ and $\sigma$
a noncrossing perfect matching already repairs $F_{r-1}$
for every one of the $\operatorname{Cat}_r$ matchings.
The repair uses the same $4g$ cosets for all $k$.

[Checks of the old slots, all three returns and the repair formula](verify_klein_original_letters.py)
