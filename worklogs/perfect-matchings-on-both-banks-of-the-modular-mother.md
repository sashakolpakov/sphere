# Perfect matchings on both banks of the modular mother

Use the [two active roles](two-active-roles-and-two-positive-word-lists-in-the-modular-mother.md)
on $2m$ sites in numerical order $Y$. A perfect matching is a
fixed-point-free involution. Take $P,Q,R$ all perfect matchings, with
$Q,R$ noncrossing in $Y$ and $PR=QP$. Put
$$
              W=YQ,\qquad T=WP.
$$
As before use one letter per $R$ pair and impose the forward positive
cycle lists of $P,T$. Write $\mathcal W(C;t)$ for the cycle products
of $C$ on the list of letters $t_i$.

For fixed $Q,R$ count passing $P$ (trivial presented group). Define
$H_m$ as the maximum of this count requiring in addition that $W$
has all cycles of length at most three. Define $K_m$ by requiring
instead that $W$ is an involution. It then has exactly two fixed sites
since $c(W)=m+1$. For $g=N+1$ the unrestricted sphere counts satisfy
$$
 \begin{aligned}
          S_N &\le 4^{12g} H_{6g},\\
          S_N &\le 2\cdot4^{12g} K_{12g},\\
       H_m,\ K_m &\le 144m\cdot2880\, S_{17280m}.
 \end{aligned}                                                     \tag{1}
$$
In the first two inequalities,
the $Q,R$ components may even be required to have six sites and
twelve sites respectively. The last line is the two-role transfer.
In particular even when
**all four of $P,Q,R,W$ are involutions**, with the first three
fixed-point-free, an exponential upper bound in this model suffices
for the unrestricted one. Equivalently one may require $T,Q,R,W$
to be involutions with $T,Q,R$ fixed-point-free and $P$ arbitrary.

## The two banks

Write the consecutive sites as $X_i,Y_i$ with $i$ following the
successor $S$ on $m$ names. Each noncrossing perfect matching pairs
opposite banks since the open interval between its endpoints is
matched internally. For **any** conjugator $P$ a pass forces it to
preserve the banks. Indeed the binary change of bank from $j$ to
$Pj$ is the same at $Rj$ by conjugacy. It telescopes on $P$ and
also on $T$ because $W$ preserves banks. It must therefore be zero.

For a bank-preserving $P=(A,B)$ put
$$
 QY_i=X_{a i},\quad RY_i=X_{\rho i},\qquad ab=S.
$$
Rightmost permutations act first. The $W$ permutations on the banks
are $a b a^{-1},a$. Thus noncrossing of $Q$ means
$c(a)+c(b)=m+1$. Similarly $\rho$ must be a prefix of $S$, that is
$c(\rho)+c(\rho^{-1}S)=m+1$. Conjugacy means $\rho=A^{-1}a B$.

Now require $A^2=B^2=1$. The following calculation also works
with fixed sites allowed for $P$. Write
$$
 U=B,\qquad V=a^{-1}A a,\qquad \lambda=V U,\qquad
 \rho=a\lambda .
$$
In particular $U\lambda U=\lambda^{-1}$. If $t_i$ is the letter
at $Y_i$, the letter at $X_j$ is $t_{\rho^{-1}j}$. The exact group
test on the banks is
$$
 \begin{gathered}
   t_{\lambda i}=t_i,\qquad t_{Ui}=t_i^{-1},\qquad
   t_i=1\text{ on every }\lambda\text{ cycle preserved by }U,\\
   \mathcal W(a U;t)=\mathcal W(b^{-1} V;t)=1.                     \tag{2}
 \end{gathered}
$$
In fact the $P$ lists give the products of $U$ and
$\rho^{-1}A\rho=U V U$. The first makes the letters anti-invariant
by $U$, killing letters at fixed sites. The second then does the same
for $V$. Together these are precisely the first line of (2).
On a cycle preserved by $U$ its action in $\lambda$ coordinates
is $j\mapsto d-j$ and that of $V$ is $j\mapsto d+1-j$. At least one
has a fixed site. On exchanged cycles neither has one.
The $Y_i$ list of $T$ gives $aU$. The $X_i$ list after renaming by
$\rho$ gives
$$
     \rho^{-1}(a b a^{-1})A\rho=U V b U.
$$
Conjugating by $U$ gives $Vb$ with inverted letters. Inverting
each cyclic word gives the second list in (2).

## Two graphs and the free factors

With $ab=S$ and $c(a)+c(b)=m+1$, the prefix condition on $\rho$
is precisely the following pair of conditions.

* The pairs $(a,\lambda)$ and $(b^{-1},\lambda)$ are plane on all
  their joint orbits, in the product convention.
* The bipartite incidence graph $\mathcal T$ of these two orbit
  families with an edge per $\lambda$ cycle is a tree.

Indeed $\mathcal T$ is connected by $ab=S$. If its two shores have
$u,v$ vertices, the two permutation Euler inequalities give
$$
 c(a\lambda)+c(\lambda^{-1}b)
       \le m-1+2(u+v-c(\lambda))\le m+1,
$$
with exactly these equality conditions.

For each pair of edges $e,e'$ of $\mathcal T$ exchanged by $U$,
join their endpoints on each shore by a new directed edge, from
the endpoint of $e$ to that of $e'$. Loops are allowed. Call these
two edges the sides of the pair. Keep the isolated vertices in
the graph of all sides. Make a quotient graph $\Theta$ with one
vertex per component of the side graph and one edge per $U$ orbit
of edges of $\mathcal T$. At each vertex of $\Theta$ use the group
of its side graph component, pinning any tree and imposing the
walks from the corresponding list in (2). A step at $i$ crosses the
side from the component vertex of the cycle of $i$ to that of its
mate, in the indicated direction or in reverse. On a preserved
cycle it stays put with trivial label. These are closed walks since
$a$ or $b^{-1}$ stays in its respective original orbit, and $V$
interchanges the same cycles as $U$.

**The group in (2) is the free product of these local groups and a
free group of rank $|E(\Theta)|-|V(\Theta)|+1$.** In particular
$\Theta$ must still be a tree for a pass.

To prove this, keep all edges of $\mathcal T$ as well as the sides.
Add one square word for each pair of sides by traversing them in
opposite directions, using $e,e'$ to connect them. Pinning the tree
$\mathcal T$ identifies the two side labels of each pair, giving
(2) exactly. Alternatively eliminate $e'$ by its square, where it
occurs once and nowhere else. The remaining edges between the side
components are exactly those of $\Theta$. Pin trees inside the side
components and a tree of $\Theta$. There are no words using the
remaining edges of $\Theta$. This proves the assertion by the two
tree choices in the same connected labelled graph.

## Putting a single signed system on the first bank

Take a connected plane pair $(a,\lambda)$ on $m$ slots, where
$a$ is a perfect matching. A permutation $U$ exchanges the poles
(cycles of $\lambda$) in pairs, is involutive and reverses their
orders. Read a signed system with $t_i$ constant at each pole and
$t_{Ui}=t_i^{-1}$. A signed walk goes from slot $i$ to the other
pole by $U$, then to the next entry by the turn $a$. Thus its words
are exactly $\mathcal W(aU;t)$, with both orientations of each
walk present.

Choose a prefix $b$ of $\lambda$ with
$$
             |b|=c(a)-1,\qquad ab\text{ full},                   \tag{3}
$$
using $|b|=m-c(b)$. To do this take a shortest factorization of
$\lambda$ into transpositions within its cycles, for instance one
star per cycle. Starting with the $a$ pairs connected, retain just
the transpositions that join different current components. Use their
product in the original order. Exactly $c(a)-1$ are retained since
$a,\lambda$ are transitive. Each joins two current cycles of the
running product starting at $a$. The subword is a prefix because
the skipped transpositions can be moved to the end by conjugating
only the skipped ones, leaving the length of the factorization
unchanged.

Set $S=ab$, $V=\lambda U$, $P=(a V a^{-1},U)$, $\rho=a\lambda$
and use the bank formulas. Both $U,V$ are perfect matchings since
they exchange the paired poles. Both required prefixes hold, as
$$
 c(a\lambda)+c(\lambda^{-1}b)
   =m+2-c(a)-c(\lambda)+c(\lambda)+|b|=m+1 .
$$
The second list of (2) now alternates opposite letters since $b$
preserves each pole and $V$ exchanges paired poles. Thus the group
is **precisely the signed input group**, also for a failure. The
first bank and the second recover $a,\rho,\lambda=a^{-1}\rho,U$
in that order from the named action. Numerically start the full
cycle $S$ anywhere. Forgetting the old names costs nothing for
inputs considered up to simultaneous renaming.

For trivalent poles this gives $W$ of maximum cycle length three.
The input includes the [signed cubic system](three-occurrences-on-both-sides-in-at-most-seven-times-the-size.md).
There is no restriction on the lengths of its words here.

## Forcing the fourth involution

For poles all of even degree one can take $b$ in (3) to be a
matching with exactly two fixed sites. First pair consecutive slots
inside each pole, giving a noncrossing perfect matching there. Its
union with $a$ consists of alternating circuits, including possible
double edges. If there is more than one circuit, connectedness of
$(a,\lambda)$ gives a pole incident to two circuits. Take two
consecutive slots at that pole in different circuits. Replace their
two current matching edges by the pair of these slots and the pair
of their former mates. This merges the two circuits. It preserves
noncrossing because the two chosen slots were consecutive and their
former mates were joined to them without crossings. Equivalently
in cyclic order $x,y,y',x'$ the change is
$(x,x'),(y,y')\to(x,y),(y',x')$. The other pairs lie within the
three open gaps. Continue to a single circuit and delete one
matching edge, fixing its two sites. The remaining graph with $a$
is a path and the matching is still a prefix of $\lambda$. Its
$m/2-1$ transpositions all join distinct components starting from
$a$, proving (3).

Use the [parallel-copy rule](two-perfect-involutions-and-three-active-roles-in-the-free-fibre.md#signed-slots-and-even-multiplicities)
to make every degree even. Replace each slot $i$ by consecutive
slots $(i,0),(i,1)$ in its pole cycle and put
$$
       a'(i,s)=(a i,1-s),\qquad U'(i,s)=(Ui,1-s).
$$
This reverses the new pole rotations across $U'$. The new pair is
connected and plane. With $\lambda'$ the doubled rotation,
$\lambda'a'$ acts as $\lambda a$ on slots with bit zero and as
$a$ on slots with bit one, giving exactly the required face count.
The permutation $a'U'$ reads the original words independently on
both bits, so the group is unchanged. For the inverse mark the two
bits and compress consecutive pairs. This costs at most **one bit in
total**, since both
$\lambda'$ and $a'$ interchange bits and their joint action is
transitive. Once one bit is given, restrict
$(\lambda')^2,(\lambda')^{-1}a',(\lambda')^{-1}U'$ to bit zero.

Finally the switch
$$
      (Y,Q,R,P)\longmapsto (Y^{-1}, WQW^{-1},R,T)
$$
gives $W'=W^{-1}$ and $T'=P$. Both new matchings are noncrossing
since $R$ is an involution and $c(W')=c(W)$. Conjugacy holds since
$TR=WQP$. The positive lists just exchange places. This is an
involution of the data, using a fixed reversal of numerical names
to restore $Y$ if desired. At fixed $Q,R$ it gives a bijection onto
the dual sector claimed after (1).

## Counting original inputs

Use the [native signed lists](../sphere-whitehead-presentations.md#the-stacked-ball-and-the-whitehead-graph)
with the full set of edge words retained. The needed direction
works at every vertex count. In the dual graph pin a spanning
tree. The $g=N+1$ other edges supply the letter pairs and the
edge words give the trivial group on sphere inputs. There are
$2g$ poles of degree three with a connected plane turn matching,
thus $m=6g$ slots.

For clarity the combinatorial opening and inverse do not need a
square presentation. Before tree contraction each tetrahedron
supplies a plane $K_4$ on four poles. The three slots at a pole
record its three sides, and a face pairing reverses the orders.
Contracting a tree edge deletes the two paired poles and splices
their three turns according to the pairing. Growing the tree by
one tetrahedron therefore replaces a single pole by a triangle
with the same external cyclic order. This preserves connectedness
and plane equality. It leaves the occurrence transport on all
other poles. The dual of the resulting rotation starts at a $K_4$
and each step adds a vertex joined to the three corners of one
triangular face. The four-cliques are precisely the input
tetrahedra by induction. Their shared triangles give the pinned
edges and the other triangles are paired with side bijections
by $U$. This recovers the input up to isomorphism. The argument
uses no condition on the number of word cycles.

On $2m$ numerically ordered sites there are at most $4^{2m}$
choices of the pair $Q,R$ by the Catalan bound. With the unsigned
turns retained in the signed system, (3) and the recovery give
the first line of (1). On doubling to $12g$ slots
$W$ becomes an involution. Hence $QYQ=Y^{-1}$, so $Q$ is a
reflection of the numerical circle. Start the numbering at an
$X$ site fixed by $W$, which exists by (3) with the broken circuit.
Then $Q(0)=Y^{-1}(0)$ determines $Q$. There are at most $4^{12g}$
choices of $R$ and the single inverse bit gives the second line.

## The size of the involution coset

On $Y_i$ the permutation $QR$ induces $a^{-1}\rho=\lambda$.
Each $\lambda$ cycle is exactly one bank of a $Q,R$ component.
So these components have the stated lengths six or twelve.

In general take $2g$ components all of length $2d$ and impose
only conjugacy, perfect $P$ and preservation of the banks. There
are exactly
$$
                    d^g (2g-1)!!
$$
choices. Indeed $U$ must pair the $2g$ cycles of $\lambda$ and
there are $d$ reversing bijections at each pair. The reverse
bijection is forced, as are $V$ and $A$. Conversely each of these
choices gives perfect $P$ with the required conjugacy.

In the doubled construction, at fixed $Q,R$ **every pass**
preserves the old pairs of duplicate slots. This is the
[bit argument on the alternating path](four-involutions-on-one-fixed-alternating-path-in-the-modular-mother.md#a-second-forced-bit-for-the-doubled-list)
with no prescribed mate. Indeed use the old bits, fixed by the data
up to simultaneous reversal, and consider any new $U'$ reversing
the doubled rotations. On a matched pair of poles it either preserves
or reverses bits throughout. Send its letter to one in $C_2$ for
preservation and zero for reversal. This gives the change of bit
under $a'U'$, and the second list of (2) is automatic for all
pairings since the chosen $b$ acts within poles. The character
must vanish, so $U'$ reverses bits. Reversing order and bits
takes each original pair to another such pair in reverse order.
The group is again exactly the one on collapsed slots. Thus the
remaining choices in either construction are the same
$3^g(2g-1)!!$ signed cubic registrations before the group test.

[Bank, tree, signed word and doubling checks](verify_perfect_banks_modular.py)
