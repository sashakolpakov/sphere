# From two positive returns to four relative registrations

Use **right actions**. In the universal nine-slot encoding per original index of
[the two positive returns](an-exact-commutator-test-for-positive-returns-in-the-nielsen-mother.md)
write $p=v,\ \pi=t$ for the actual successor maps. Its commutator is
$F=p^{-1}\pi p\pi^{-1}$. Write $W(b;a)$ for the group on the $a$-cycles with
one positive cyclic word per $b$-cycle in its actual order. The connected
input on $d_0=9n$ slots satisfies
$$
 c(p)=c(\pi)=q,\qquad |F|=2q-2,\qquad W(\pi;p)=1 .
$$
Here $|u|$ denotes transposition length for permutations.

**Claim.** Each such input gives an instance with $t=4$ in
[the two minimum products](registering-two-minimal-products-in-the-mother.md)
on at most $1500d_0$ slots. Its based group is trivial. Marking three subsets of
the output recovers the original pair up to simultaneous conjugacy. Thus a
uniform exponential upper bound for this fixed number of registrations gives
the unrestricted upper bound, and growth with unbounded normalized logarithm
in that chart suffices for the sphere lower bound.

## The target equations

Allow preliminary changes to $p,\pi$ preserving the hypotheses. Denote the
final size by $d$ and again use $q=c(p)$. Take three pairs with
$$
 \gamma_i=\sigma_i\beta_i\sigma_i^{-1},\qquad
 |\beta_i|=|\sigma_i|,\qquad W(\sigma_i;\beta_i)=1 .
$$
After each pair replace the current permutation $D$, initially $F$, by
$$
                  D\ \longleftarrow\ \beta_i^{-1}D\gamma_i .             \tag{1}
$$
Require length to decrease by $2|\beta_i|$ each time, ending at the
identity. In parallel join the $p$-classes along $\beta_i$, and the
$\pi$-classes along $\sigma_i$. These joins must give a single class on each
side. Thus $\sum|\beta_i|=q-1$, all joins along decompositions into minimum
transpositions merge components, and $H=p\beta_1\cdots\beta_3$ is full.
From (1),
$$
 p\beta_1\cdots\beta_3=(\pi p\pi^{-1})\gamma_1\cdots\gamma_3 .
$$

Use the four factors $p,\beta_1,\beta_2,\beta_3$ on the
target side of the minimum products, with registrations
$\pi,\sigma_1,\sigma_2,\sigma_3$. The sum of the lengths of the
registrations is $d-1$ and they generate a transitive group. Thus their
variation including the two identity endpoints is $2d-2$. Indeed it is
at most this by the triangle inequality. The successive differences
generate the same group and multiply to one. On expanding each into a
minimum transposition product, at least $d-1$ moves connect previously
disjoint components, so they merge cycles. Returning to the identity
requires at least as many splits.

The group test for factor $a$ and
registration $b$ is that $h_u h_{ub}^{-1}$ is constant along the cycles of
$bab^{-1}$. These differences telescope on $b$-cycles, giving the relations
of $W(b;bab^{-1})$, isomorphic to $W(b;a)$ by renaming by $b$. Each such
group for a nonidentity registration is trivial. Thus $h$ is invariant
under $\pi$ and every $\sigma_i$, hence constant. Pinning kills it.

In the first two pairs use disjoint ordered triples $(a,b,c)$ in each
pair. This means $\beta=(a\,b),\ \sigma=(b\,c),\ \gamma=(a\,c)$. The
$\sigma$ singleton kills the $\beta$ pair letter, and its doublet kills
the remaining letter. Unused singleton letters die too. On three consecutive
slots $a,b,c$ of $D$ this operation leaves $c$ in the circuit and splits
off $a,b$ as singletons. Giving the same cyclic triple as $(b,c,a)$ leaves
$b$ instead. These rules also apply when the triple is the entire cycle.

## Two connected rotations and a quota bound

The two plane pairs are $(p,F)$ and $(\pi,F)$. Their products have the
cycle counts of $p,\pi$, since $pF=\pi p\pi^{-1}$ and $F\pi=p^{-1}\pi p$.
Connectivity follows from the invertible intersection matrix of $p$- and
$\pi$-cycles, the abelian matrix of the presentation. Indeed a function
invariant under $p,F$ is constant on $p$ and $\pi p\pi^{-1}$ cycles. Its
translate by $\pi^{-1}$ is also $p$-constant and has the same sums on
$\pi$-cycles. Thus the two functions coincide and the original is constant
by transitivity. The argument interchanging the roles, using $F\pi$, proves
the other connectivity. Euler equality follows from $|F|=2q-2$.

Initially each plane pair has a perfect matching between the cycles of its
first permutation and the faces of the pair, using actual incidences. For
the first pair the graph joins the $p$-classes of $x$ and $x\pi$, since
the faces are the cycles of $pF$. For the second it joins the $\pi$-classes
of $x$ and $xp^{-1}$, using the faces $F\pi$ and the corresponding corner
convention. In the displayed $9n$-slot encoding in the positive-return note,
select the $X_k$ and $g_k$ slots for the first graph. The $X_k$ go from
the classes of $a_i,b_i$ to those of $Z_k$, and the $g_k$ go the other way,
each once. For the second select $g_k,Z_k$, using the transpositions
$(g_k\,Z_{\rho k})$ of $p$.

Let $S$ be any collection of $F$-cycles, also denoting their union by $S$.
Set $L(S)=\sum_{C\subset S}(\#C-1)$ over these cycles. For $l=p,\pi$,
make the graph on $l$-classes with edges joining classes of consecutive
slots around each $F$-cycle in $S$. Let $r_l(S)$ be its graphic rank. Put
$$
 B_l(S)=\#\{x\in S:xl\notin S\},\qquad
 b_l(S)=L(S)-2r_l(S).
$$
Initially $b_l(S)\le B_l(S)$. Indeed restrict the plane rotation $(l,F)$
to $S$ by deleting the other incidences. Let $a$ be the number of
first-colour vertices still incident, $h$ the number of nonempty connected
components, $f$ their total face count. Then $r_l(S)=a-h$ and Euler equality
gives $b_l(S)=f-a$. Each unchanged face injects into an incident surviving
first-colour vertex by the matching above. Each new face uses a changed
$l$-successor, of which there are at most $B_l(S)$. The same count works
with either order of the rotations.

## Making every face odd

A basic insertion at $i$ adjoins a new transposition $(x\,y)$ to $p$,
inserts $x$ after $i$ in $\pi$, and makes $y$ a singleton of $\pi$. The
new letter is killed by the singleton and drops out of the modified old row. Both cycle counts increase by one.
Extending the old permutations by the identity gives
$$
                F'=(ip\,\,y)\, F\, (i\,x).                       \tag{2}
$$
Thus $x$ enters immediately before $i$ and $y$ immediately after $ip$,
with no change in the number of $F$-cycles. If $ipF=i$ their order in this
gap is $y,x$. The new $p$-vertex is incident to the old faces of $i,ip$.
The new $\pi$-vertex is incident only to the latter. A new vertex touching
$S$ raises the rank by at least one since each selected face still has
all its old classes. On the $\pi$ side the rank rises exactly when $y$
lies in $S$, since $x$ repeats the label of $i$. Hence $b_p(S)$ never
increases and the increment in $b_\pi(S)$ is exactly
$\mathbf1_{i\in S}-\mathbf1_{ip\in S}$.
The $\pi$ boundary is unchanged and the $p$ boundary cannot decrease.

On the $F$-cycles make the two connected graphs with directed edges from
the face of $i$ to that of $il$, for $l=p,\pi$. Their indegrees equal their
outdegrees. The number of even faces is even. In a spanning tree in each
graph pair the even faces by edge-disjoint paths. Retain the tree edges
cutting off an odd number of marks and pair incident ends locally, leaving
one unpaired end at each mark. The two pairings form alternating even
circuits, allowing signs $+1,-1$ opposite at the ends of every pair in
either pairing. Put these signs at marked vertices and zero elsewhere to
give a divergence $\delta$. In either graph the paths carry a signed unit
flow of this divergence, with edge values $0,\pm1$ relative to the directed
edges. Hence $|\delta(S)|\le 2B_l(S)$.

Use the $p$ flow, adding one to every directed edge without changing
divergence. Perform (2) at the original slots with the resulting
multiplicities $0,1,2$. The added length at each face has the parity of
its divergence, so all faces are now odd. The two deficiencies are at most
$B_p(S)$ and $3B_\pi(S)$ in terms of the original boundaries.

## Paying the two quotas

Replace every occurrence $i$ by the five slots $i_0,\ldots,i_4$.
On the zeroth slots keep $p$ and on the fourth slots keep $\pi$. Use
$p$-pairs $(1,2),(3,4)$ and $\pi$-pairs $(0,1),(2,3)$ within each group
of five. The two positive doublets invert twice, so the old words are
unchanged on elimination. The new commutator follows
$$
 i_0,\ (ip^{-1})_3,\ (ip^{-1}\pi)_2,\ (iF\pi)_1,\ (iF)_4,\ (iF)_0.
$$
It lengthens each face fivefold. All faces stay odd and the total length
equality holds since $q$ increases by twice the number of old slots.

The two new $p$ pairs at $x$ join the faces of $x\pi^{-1}$ and
$x\pi^{-1}p$, and of $x$ and $xp$, respectively. The $\pi$ pairs join
those of $x$ and $x\pi^{-1}$, and of $xp$ and $x\pi^{-1}p$, the latter
slot in the same face as $xp\pi^{-1}$. Thus on either side we get twice
the old boundary edges in aggregate. Every old incidence remains.
For fixed $S$, let $m$ count incidences of new vertices in $S$ and $b$
count new vertices meeting both sides. The rank increases by at least
$(m+b)/2$, the number of new vertices touching $S$. Hence the deficiency
drops by at least $b=4B_l(S)$ and the new boundary contains the old one.

Combining these estimates gives
$$
                            2r_l(S)\ge L(S)
                 \quad(l=p,\pi;\ \text{every }S).                  \tag{3}
$$

For each side separately choose a spanning tree on its classes with
exactly $j_C=(\#C-1)/2$ edges from the consecutive steps on each face $C$.
This is the graphic independent representatives criterion applied to
$j_C$ copies of each family of candidate steps. For completeness, families
of vector sets admit independent representatives if each subfamily has
rank at least its cardinality. For a proper nonempty tight subfamily solve
first on that subfamily and then modulo its span on the rest. Otherwise
take any nonzero representative of the first family and quotient by it.
Induction proves the criterion, applied here to binary incidence vectors.
Condition (3) implies it even for partial sets of copies, and the total
quota is $q-1$.

## The subproblem on one face

To change the choices on one face $C$, contract all current tree edges
from other faces separately on each side. Label the slots by the resulting
classes $P_i,Q_i$. There are $j_C+1$ classes on each side, all represented
in $C$ since the current tree is spanning. When $j_C>0$ each partition
has at least $j_C+1$ slots in nonsingleton classes. Thus a common slot can
be numbered $0$ in cyclic order with both classes nonsingleton.

Use the [interval construction](quarter_route.md) on these two lists of
labels. It inserts one consecutive interval immediately before $0$,
supplied by the next section. Its new slots are paired by a noncrossing
matching. Each pair receives a distinct fresh $P$-class common to its two
ends. One endpoint is given the old $Q_0$ class, the other a distinct fresh
$Q$-class. For $m=2j_C$ the augmented length is $N=12m+1$. Number the old slots first
starting at $0$. Use
$$
               \beta(i)=-i,\qquad \sigma(i)=(N+1)/2-i\pmod N .
$$
Their commutator is the forward order. Both are involutions with one fixed
point, and their union is a path, since their product has square a full
cycle. The positive words of $W(\sigma;\beta)$ kill the variables along
that path from the fixed point of $\sigma$. The interval construction
ensures both sets of joins are spanning trees on the respective classes,
including the fresh ones. At a singleton face take both permutations
trivial and insert nothing.

Use this change one face at a time. Replacing the old edges of one face
preserves both spanning trees and includes all fresh vertices. New vertices
used on a face occur only there, so contracting the already changed edges
for the next face still leaves all required classes represented on that
next face. The local construction permits arbitrary input partitions and
requires no compatibility of these successive contractions. The choices
give one final pair of permutations on disjoint enlarged faces. It remains
to realize all insertions simultaneously in the positive system, using two
preliminary pairs.

## Realizing the intervals

We describe exact local changes of the two positive returns. Besides
(2), denoted $I(i)=(x,y)$, use $J(i)=(z,w)$, inserting $z$ immediately
before $i$ in $p$, making $w$ a $p$ singleton, and adding $(z\,w)$ to
$\pi$. The new doublet relator eliminates the new singleton letter as
the inverse of the letter of $i$. In $F$ the new $z$ follows $i$ and $w$
precedes $i\pi^{-1}$. This is (2) for $\pi^{-1},p^{-1}$, whose commutator
in our convention is $F^{-1}$. In both operations $q$ increases by one
and $|F|$ by two. Use fresh symbols for every insertion.

### One available gap per old slot

At each old $i$ perform $I(i)=(x_i,y_i)$ and $J(x_i)=(z_i,w_i)$.
The old $i$ in the cyclic order has been replaced by
$$
                 x_i,\ z_i,\ w_i,\ i,\ y_{ip^{-1}},
$$
using the pre-insertion successor maps in old subscripts. In particular, $z_i p=x_i$ in the new action. We shall insert the prescribed interval
between $x_i,z_i$, with the $\pi$-class of $z_i$ as its common class.

The following operations will be checked first in serial order and
then combined into two simultaneous phases. After reducing the interval
helpers, apply these two triples in succession, each over all old slots:
$$
      (x_{iF},i,y_{ip^{-1}}),\qquad (w_i,i,z_i).
$$
The first acts on the consecutive triple $i,y_{ip^{-1}},x_{iF}$ and
retains $i$. The second acts on $z_i,w_i,i$ and retains $w_i$. Thus
the active order is exactly the required enlargement with $w_i$ standing
for $i$. On the $p$ side the first pairs attach each new class of
$x_{iF}$ to the old class of $i$, and the second attach the singleton
$w_i$. On the $\pi$ side the first attach each singleton $y_{ip^{-1}}$
to the class of $i$, and the second attach the class of $z_i,w_i$.
No old classes are merged by these operations.

### Inserting one pair and reversing its choice

Work at consecutive slots locally named $0,1$ with $1p=0$. An ordinary
pair is $I(1)=(2,3)$, producing order $0,3,2,1$. Its new ends $3,2$ have
a common fresh $p$-class. The first has a fresh $\pi$-class and the
second the class of $1$. The gap between them is ready for children,
since $2p=3$.

For the reverse choice also perform
$$
              J(3)=(4,5),\quad J(5)=(6,7),\quad J(6)=(8,9).
$$
The order and classes on the inserted positions are
$$
\begin{array}{c|rrrrrrrr}
 &5&6&8&3&9&7&4&2\\ \hline
 p&U&U&U&T&R&S&T&T\\
 \pi&D&E&L&K&L&E&D&H
\end{array}
$$
where $H$ is the class of $1$ and the other displayed names are fresh
within each row. Use these two phases, after the sibling operations below:
$$
          (8,3,9),\ (7,4,2)\quad\text{together},\qquad
          (9,2,6)\quad\text{next}.
$$
They retain $5,9$. Their $p$ joins merge $U,T,R,S$, and their $\pi$
joins give $L=K,\ D=H,\ E=H$. Thus $5$ carries the common class and
$9$ the new one. Children can be inserted between $5,6$ before the
reductions, since $6p=5$ and the class of $6$ will be $H$. The three
triples still act on consecutive slots and leave those children between
$5,9$.

### Siblings of arbitrary multiplicity

Read an arbitrary noncrossing matching on an interval as ordered pairs
nested inside ordered sibling lists. To insert a list of $s+1$ pairs in
a gap ending at $Z$, place the first pair there. At each pair except the
last, use its local site $2$, still the last inserted site of that pair.
If the current gap ends at $t$, then $t\pi=2$. Perform
$J(2)=(A_j,B_j)$. This places $A_j$ immediately after $2$ and $B_j$
immediately before $t$, with $A_jp=2$. Insert the next pair in this new
gap ending at $A_j$. Insert children at the indicated internal gaps by
the same procedure. These rules operate on the actual permutations
before any contractions.

The extra suffix for the sibling list is
$$
               A_s,B_s,\ldots,A_1,B_1,Z .
$$
Here $B_j$ is a fresh $p$ singleton and $A_j$ belongs to the preceding
pair's $p$-class. On the other side $A_j,B_j$ are together in a new
$\pi$-class, which serves as the common class for the next pair. We need
to join each $B_j$ to its $A_j$ on the first side and join these new
$\pi$-classes to the class of $Z$ on the other.

Number the suffix cyclically as $X_0=Z,X_1,Y_1,\ldots,X_s,Y_s$ with
$X_i,Y_i$ the successive $A,B$ pairs in displayed order. On indices
modulo $s+1$ the two involutions $i\mapsto 1-i$ and $i\mapsto-i$,
ignoring fixed points, give an alternating path since their product is
the backward shift. Root at zero and for each nonroot index $i$ with
parent $b$ use the triple $(X_i,Y_i,X_b)$ in the phase of that edge.
Within a phase these triples are disjoint. The first-side joins are
exactly the prescribed pairs and the second-side joins follow the path.

To verify (1), put $B=\beta_1\beta_2$ and $G=\gamma_1\gamma_2$ for these
two phases. Then $B$ exchanges each $X_i,Y_i$ for $i>0$ and $G$ is the
backward shift on the $X$ indices fixing all $Y$. Hence $BG^{-1}$ is
the displayed full cycle on the suffix alone. In the actual order the
suffix starts with $X_1$. Factoring its isolated cycle on the left leaves
the rest of the order with just $X_1$ in place of the suffix. The two
updates conjugate this latter permutation by $G^{-1}$ on the left and
$G$ on the right, leaving $X_1G=Z$ at that position. This includes a
suffix consisting only of $Z$ by taking empty operations.

All suffixes, including those of nested lists, are disjoint. A pair's
closing position may end its children's suffix, but is not in its own
sibling suffix. Thus all suffixes use two phases in total. Perform these
first, then the two reversal phases, then the two phases for the old
slots. No reversal uses the first or last external site of its gap.
In particular all reverse choices at all depths work simultaneously,
and the equality of each child's common class with that of its parent
propagates to the original slot. These descriptions show each new
helper class attaches exactly once without joining previously distinct
active classes. Every update has the stated length decrease, also when
several suffixes or triples are in one circuit, by replacing disjoint
consecutive intervals as above.

### Combining all six helper steps into two

Call the two suffix steps $U_1,U_2$, the two reversal steps $V_1,V_2$ and
the two old-slot steps $W_1,W_2$. Reorder the serial verification above as
$$
       (U_1,V_1,W_1),\qquad (U_2,V_2,W_2).
$$
The root $Z$ of a suffix occurs only in $U_1$ since the second index
involution fixes zero. Its only possible other use is as an old $z_i$
in $W_2$ or as a reversing position $6$ in $V_2$. Neither occurs in a
first step. The reversal and old-slot operations have disjoint supports.
Thus the supports within each parenthesis are disjoint and every change
of order crossed only disjoint supports. On disjoint supports the two
updates commute and combine into the update for the disjoint union of
triples, since conjugating also acts separately on each support.

The final permutation of the active cycles is unchanged by this
regrouping. Each step decreases length by at most twice the length of
its first permutation. Since the total decrease attains the sum of those
bounds, equality holds for both simultaneous steps. Appending the final
reflection pair gives the promised three pairs for (1).

## Cost and recovery

The parity step gives at most $5d_0$ slots, the subdivision at most
$25d_0$. Call this size $d_1$. All available gaps together cost four new
slots per slot. A pair costs at most eight inserted slots and at most two
more for its sibling connection. The interval construction adds $11m/2$
pairs on a face of length $m+1$, so the sum is at most $11d_1/2$ pairs.
Thus $d\le60d_1\le1500d_0$.

The first factor and its registration recover the final positive pair.
Marking the $d_1$ old sites and taking first returns in both permutations
undoes all interval operations. The fivefold paths can be read after
marking the zeroth positions and taking the other four positions in order
by the consecutive $\pi,p,\pi,p$ pair steps. Read $p$ on the zeroth and
$\pi$ on the fourth positions. Marking the original sites then undoes
(2) by first return. These constantly many masks cost exponentially many
choices. No ordering of the preliminary operations is required.

[Permutation checks](verify_positive_to_four.py)

## A converse on four arbitrary shortest lists

The constructed lists have an extra equality. Their four conjugators
themselves have total transposition length $d-1$. It is useful to
impose this directly on the unknowns, and it gives an exact
factorization over arbitrary groups. The following works for any
fixed number $t$ of factors.

Use the notation of the
[registration equations](registering-two-minimal-products-in-the-mother.md).
Fix $H$ numerically, and take
$$
           \prod_i p_i=\prod_i r_i=H,\qquad r_i=f_i p_i f_i^{-1},
         \qquad \sum_i |p_i|=\sum_i |f_i|=d-1 .
$$
A pass requires that the $f_i$ generate a transitive group, since
a binary label constant on their orbits solves every difference
equation. Under transitivity their successive variation is exactly
$2d-2$ by the argument at the start. Conversely, under transitivity
the entire based group of the difference equations is
$$
                            *_{i=1}^t W(f_i;p_i).                  \tag{4}
$$
In fact cut one arrow per cycle in the $f_i$. All remaining arrows
together form a tree. The variables $h_u h_{uf_i}^{-1}$ on its arrows
are therefore a free basis in place of the based $h$ values. Restore
the cut arrows by imposing that the ordered product on each cycle is
one. The difference equations identify the variables for $f_i$ on
each $r_i$ cycle, independently for each $i$. This gives exactly (4)
after a renaming by $f_i$.

Let $T_d$ count passing lists with these extra equalities for $t=4$.
Then $T_d\le768d S_{32d}$. In the other direction the universal
positive inputs of size $d_0$ up to renaming inject, after choosing
one output and its marks per input, into at most
$\sum_{d\le1500d_0}8^d T_d$ records. In particular this smaller count
still suffices for either unrestricted bound.

### Localizing the unknowns before choosing a conjugator

On any pass, each orbit $C$ of $p_i,f_i$ has the same number $q_C$
of cycles of $p_i$ and of $f_i$. Indeed the presentation on $C$
has one letter per cycle of $p_i$ and one row per cycle of $f_i$.
Full binary rank requires at least as many rows as letters, and the
totals agree by the two length sums. The incidence matrix of their
cycles on $C$ is therefore invertible over the binary field.

In fact these very sets $C$ are the joint orbits of $p_i,r_i$,
which can be supplied in advance. A function constant on both
permutations on $C$ stays $p_i$-constant after translating its
argument by $f_i^{-1}$. Its sums on $f_i$ cycles do not change.
Invertibility therefore makes it $f_i$-constant and hence constant
on $C$. As $p_i,r_i$ are both prefixes of $H$, their incidence
graph with rotations $p_i,r_i^{-1}$ is plane on every orbit.
To see the prefix assertion move the desired factor to the start
of its shortest product by conjugating crossed factors. The two
noncrossing orders on opposite sides of $H$ give the asserted
rotation equality. It follows on $C$ of size $s_C$ that
$$
        c((p_i^{-1}r_i)|_C)=s_C+2-2q_C .
$$
Thus each local problem is itself a connected positive commutator
test, with the relative permutation already prescribed.

### A bound by excess incidences

For a prescribed list of the two shortest products put
$$
      e_C=s_C+1-2q_C,\qquad w_C=s_C-q_C,\qquad
      h_C=\min(q_C-1,e_C).
$$
The number of passing conjugators with the extra length equality
is bounded by
$$
           C_t^d\prod_{i,C} h_C!
              \ \le\ C_t^d\lfloor (d-1)/2\rfloor! .             \tag{5}
$$
Indeed the connected bipartite letter-row incidence graph on $C$
has $2q_C$ vertices and $s_C$ edges, so its cycle rank is $e_C$.
Choose an actual perfect matching by the determinant expansion.
Contract the matching and direct every other occurrence from its
row's matched letter to the occurring letter. Keep a spanning tree
of the underlying multigraph. Supply the letters at the heads of
the other $e_C$ arcs. On unsupplied letters the remaining directed
graph is a forest. A sink can therefore be recovered from its own
row, which uses no other unknown letter. Iterate. Alternatively
supply all but one of the letters.

The [marked-edge decoder](recovering-positive-letter-mates-from-marked-return-edges.md)
therefore gives at most $C^{s_C} h_C!$ possibilities up to
conjugation. To put this back on the prescribed $p_i,r_i$ orbit
costs at most $s_C$ by joint transitivity. The parameters satisfy
$e_C+q_C-1=w_C$, and $\sum_{i,C}w_C=d-1$. This proves (5).
Summing over the two shortest products costs at most $4^{2td}$,
so the final factorial also bounds the total up to a change of $C_t$.

More precisely a uniform exponential bound holds on any collection
satisfying
$$
                 \sum_{i,C} h_C\log(1+h_C)=O(d).
$$
Thus for this universal test any superexponential construction
must retain many choices within the local positive presentations
after both the letter count and the excess-incidence bound.
