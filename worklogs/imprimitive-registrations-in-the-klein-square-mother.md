# Imprimitive registrations in the Klein square mother

Use the fixed mother
$$
          \Gamma=\langle a,z,h\mid a^2=z^2=(az)^2=1\rangle
                       =(C_2\times C_2)*\mathbb Z.
$$
Write $A,Z,H$ for the images of $a,z,h$ in a permutation
representation. Require every Klein orbit to be regular. With
$4k$ cosets put $K=H A$, $J=H Z$. Call the action balanced
when $H,A$ and $H,Z$ are separately transitive and
$$
                       c(H)=c(J)=c(K)=k+1 .                    \tag{1}
$$
The [square test](two-commuting-involutions-and-one-long-cycle-for-every-sphere.md)
uses a letter $x_i$ per $H$ cycle, one pinned to one. Use the word
$$
                     x_i x_{Z i}^{-1} x_{A Z i} x_{A i}^{-1}=1   \tag{2}
$$
on each Klein orbit. A pass requires the trivial group. These
balanced actions suffice for the unrestricted growth problem by
the [two-matching reduction](the-half-turn-and-two-noncrossing-matchings-in-the-free-mother.md#from-every-balanced-square-action).
Here (2) uses $H$ as the primary rotation. This just assigns
the name $H$ to the primary permutation called $J$ there.

## Descent through a block system

Suppose a passing balanced action of degree $4km$ has an invariant
partition into $4k$ blocks of size $m$ on which the induced Klein
action is still free. Then the block action is itself balanced
and passing. For **each** $X$ of $H,J,K$, the return permutations
$\rho_C$ of $X$ on the fibres over the base cycles $C$ satisfy
$$
                         \sum_C (m-c(\rho_C))=m-1.               \tag{3}
$$

Indeed the two transitivity statements descend. Every assignment
of (2) on the blocks gives one upstairs by pullback. Pin the base
cycle below the pinned one. Thus the base group is trivial, forcing
$c(H)\le k+1$ by rank. For each of the three permutations the
upstairs count $km+1$ is at most $m$ times its downstairs count,
so the latter is at least $k+1$. The cycle inequality for $H,A$
gives $c(H)+c(K)\le 2k+2$, and likewise for $H,Z$.
This proves (1). Each lifted cycle count is the sum of the
corresponding return counts, proving (3).

## A system of equations over the symmetric group

Fix a base and two lifts of the pairs $(H,A)$ and $(H,Z)$,
each separately transitive with the prescribed counts $km+1$
on its two rotations. Use the same lift $\widehat H$ in both.
This alignment exists whenever the $H$ returns have the same
cycle type over each base cycle, by matching them at one block
and propagating. Denote the other two lifted permutations by
$\widehat A,\widehat Z$, both involutions.

Write $a_i,z_i,h_i\in S_m$ for the transports from block $i$
on the corresponding lifts. For example $\widehat A(i,s)$
equals $(A i,a_i s)$. All actions compose rightmost first.
The unknowns are $g_i\in S_m$ satisfying
$$
 \begin{aligned}
       g_{H i}&=h_i g_i h_i^{-1},\\
       u_i&=g_{Z i}^{-1} z_i g_i,\\
       a_{Z i} u_i&=u_{A i} a_i .                               \tag{4}
 \end{aligned}
$$
The first line means that only one element of the centralizer
of $\rho_C$ per $H$ cycle is needed. Its number of choices is
$\prod_j j^{r_j} r_j!$ for $r_j$ cycles of length $j$ in
that return. The last line is one equation per square, as the
other corners give equivalent equations by inversion and
composition with the same arrows.

Require the following additional condition on the solution.
Replace each $g_i$ by a labelled permutation with the same
numerical action, allowing arbitrary group labels on its $m$
arrows. Keep $a_i,z_i,h_i$ bare, meaning labels equal to one.
Read labels in traversal order, inverting at the original source
on the reverse of an arrow. Pin one specified $g_i$ arrow to
one. The only labelled solutions of (4) must be bare, over
every group.

This is an exact test. Put $g(i,s)=(i,g_i s)$ and take
$$
                   \widehat H,\quad\widehat A,\quad
                       g^{-1}\widehat Z g .
$$
The first equation preserves both pair tests. The last one is
exactly commutation of the two involutions. Regularity of their
orbits follows from the base. In the labelled equations the
first line says that $x_{i,s}$, the label on $g_i$ at $s$, is
constant on $\widehat H$ cycles. The label on $u_i$ is
$x_{i,s} x_{Zi,u_i s}^{-1}$. Equating the last line's two
labels gives
$$
      x_{i,s} x_{Z i,u_i s}^{-1}
       =x_{A i,a_i s} x_{A Z i,a_{Z i}u_i s}^{-1}.
$$
These are precisely (2) upstairs, one per lifted square. Testing
all groups is equivalent to triviality of this presentation by
taking its own generators as labels. This calculation uses the
whole group even if points have nontrivial stabilizers in the
finite permutation image.

Conversely every passing lift with the prescribed two pair
isomorphism classes over the base is obtained this way, since
the isomorphism between the two copies of the common $H$ action
is exactly a choice of the first line.

## The cost of forgetting the blocks

Let $T$ count passing solutions $g$ at one fixed pair of lifts.
Then
$$
                    T\le 48(4km)^2 S_{8km}.                    \tag{5}
$$
Indeed a fixed action up to renaming has at most $4km$ alignments
of its first pair with $\widehat H,\widehat A$ by transitivity.
After this alignment the second involution is prescribed, and
at most $4km$ choices of $g$ can give it. Two such choices differ
by an automorphism of the transitive second pair. The square
action has at most 48 readings per unmarked output by the
[square comparison](two-commuting-involutions-and-one-long-cycle-for-every-sphere.md#from-the-permutation-to-squares).
No factorial correction for forgotten block labels is needed.

Conversely, let $B(k)$ be the number of passing balanced base
classes. For each fixed base the two lifted plane pairs have
at most exponentially many isomorphism classes separately, by
the rooted rotation count. The projection of each to its
specified base pair is determined by one image, by transitivity,
so costs at most $4k$. Now use (4). For an absolute $C$ this gives
$$
      \#\{\text{passing classes admitting such a partition}\}
                       \le C^{km} B(k)\max T,                   \tag{6}
$$
where the maximum ranges over the relevant bases and pairs of
lifts. If $m\ge\log(4k)$ the elementary bound
$B(k)\le((4k)!)^3$ absorbs into the exponential.

## One moving return of the common rotation

Here is a family on which (4) becomes the inverse problem for
a square word map. Take any passing balanced base and choose
one $Z$ edge per square so the chosen edges are a tree on
the $H$ cycles. This is possible by expanding the determinant
of (2), with its pinned column removed, into the two possible
$Z$ edge differences of each row. A nonzero term is a tree.
For each quartet write
$$
                b=A a,\qquad c=Z a,\qquad d=Z b
$$
so that $a\to c$ is the tree edge. Subscripts on $g$ below
refer to $H$ cycles.

Choose a root $H$ cycle. Set $h_i=1$ except on a single arrow
of the root cycle with transport $S=(1,\ldots,m)$. Take all
$a_i=1$. On the $Z$ tree use $z_a=1$, on the other edges
$z_b=\tau_e$, one prescribed permutation per square $e$.
Reverse arrows have inverse transports. The root makes both
pairs transitive, and $\widehat H$ and $\widehat K$ have the
required counts because each has just one return $S$ and
all others trivial. Check (3) on $J$ using these transports.

One may take $g_{\rm root}=1$ when counting up to simultaneous
renaming. At the root it necessarily commutes with $S$ and is
a power of $S$. Right multiplication of all $g_i$ by its
inverse renames all the sheets by a common shift preserving
the first pair. Other cycles have independent permutations
before the square equations. Now (4) says exactly
$$
        \boxed{\quad g_d g_c^{-1}g_a g_b^{-1}=\tau_e
                           \qquad(e=1,\ldots,k).\quad}          \tag{7}
$$
There are $k$ unknown permutations on $m$ sheets. For the
label test the root labels are one by the single pin and the
root cycle. Thus require that over each numerical solution
of (7) the only labelled solution with bare right sides and
bare root is bare. Equivalently put $X_e=g_c^{-1}g_a$. The
remaining group has $km$ variables $x_{v,s}$ at nonroot
vertices $v$ and sheets $s$, with the $km$ relations
$$
             x_{a,s}x_{c,X_e s}^{-1}=
                           x_{b,s}x_{d,X_e s}^{-1}.             \tag{8}
$$
This supplies a lower test using only permutation words and
their action on sheets. By (5) an unbounded logarithmic count
per $km$ among these solutions suffices.

## Replacing the right sides by a shortest factorization

The possible right sides in (7) have a useful explicit form.
Take as vertices the base $J$ cycles. For each edge off the
chosen $Z$ tree, join the vertices of its two ports $b,d$.
This is a tree. Indeed the full dual is connected and any cut
of it gives a nonzero circulation on the corresponding primal
edges by summing the directed $J$ cycles on one side. A cut
cannot be supported on the primal tree. The complement of
that tree has exactly $k$ edges.

In a $J$ step at $i$ the transport is $h_{Zi} z_i$. Split it
into these two steps, first $z_i$ then $h_{Zi}$. There is only
one nonidentity $h$ step. Root the dual tree at the cycle
containing it, reading that cycle starting with the $S$ step.
At each other vertex start with the $z$ step on the edge to
its parent. Order the children by this traversal.

For a nonroot vertex $v$ let $B_v$ be its first transport.
It is $\tau_e$ or $\tau_e^{-1}$ according to which port of
the parent edge is at $v$. Set $B_{\rm root}=S$. Let $r_v$
denote the return in this reading, and write the children as
$v_1,\ldots,v_s$. Then
$$
         r_v=B_{v_s}^{-1}\cdots B_{v_1}^{-1} B_v,\qquad
         B_v=B_{v_1}\cdots B_{v_s} r_v.                          \tag{9}
$$
In particular $B_v$ is the product of the $r$'s in its subtree,
in postorder with each vertex last. Thus the numerical test (3)
for $J$ says **exactly**
$$
                 \prod_{v\ {\rm in\ postorder}} r_v=S,
              \qquad \sum_v |r_v|=m-1,\quad |r|=m-c(r).          \tag{10}
$$
Conversely (9) builds the edge transports from any such shortest
factorization. The nonroot $r_v$ are related to the $\tau_e$
by an invertible word substitution, also for labelled permutations.
In particular (7) may use one prescribed factor per nonroot
vertex in place of the nested products.

## The sheets that a solution can mix

Let $\Delta=\langle \tau_e:e=1,\ldots,k\rangle$.
A passing solution of (7) must have every $g_v$ preserving
every orbit of $\Delta$ individually. Give the sheets arbitrary
values $u_s$ constant on these orbits. The labels
$x_{v,s}=u_s^{-1}u_{g_v s}$ telescope along all the words of
(7). They give identity labels on each right side and at the
root. Thus they must all be one. Once orbit preservation holds,
(8) splits as a free product over these orbits.

The orbits are precisely the cycles of the postorder product
of the nonroot factors. Indeed they generate $\Delta$ by (9)
and their product is a prefix of a shortest factorization.
Expanding into transpositions, every step joins cycles, so
every prefix has cycles exactly its joint orbits. On each orbit
the nonroot factors therefore have full product and total
length one less than its size. This reduces the search to a
transitive coefficient group. Conversely each such full product
can use an identity root factor after numbering by that product.

If the coefficient group on a transitive orbit is cyclic, at
most one solution can pass there. For orbit size $d>1$ a transitive
cyclic action is regular, so each moving factor has length at
least $d/2$. Exactly one nonroot factor moves by (10), a full
cycle. In the free group on the nonroot vertices substitute the
left sides of (7) into the nonroot words of (9). Kill all the
resulting words except the one $w$ mapping to the full cycle,
and call the quotient $G$. Let $M$ be a point stabilizer for
the given solution in $G$.

The label test is exactly $M=\langle\!\langle w^d\rangle\!\rangle_M$.
Indeed the Schreier arrows of the free generators have arbitrary
labels. The relators of $G$ have trivial labels everywhere,
and the full-cycle word is required to have bare arrows.
Equivalently normalize the first $d-1$ successive $w$ paths
by changing sheet potentials from a chosen base sheet. This
is a unique normalization since the word visits every sheet.
The closing path then imposes just $w^d$. Products on based
loops give the stated stabilizer quotient. Conversely assigning
values to these loops gives the normalized labels by accessing
each generator arrow along the powers of $w$, then returning
by the inverse access path.

Since $G=\langle w\rangle M$, all conjugates of $w^d$ in $G$
are already conjugates by elements of $M$. Thus a pass makes
$M$ normal in $G$ and the image cyclic, generated by the full
cycle. All the $g_v$ are powers of this cycle. Their exponents
are uniquely determined modulo $d$ since the exponent matrix
of (7) is unimodular. Indeed its rows agree up to sign with
the pinned square rows (2), and the base passes. For $d=1$
uniqueness is immediate.

[Checks of descent, the factorization, relabelling and the lifted words](verify_imprimitive_klein_registrations.py)
