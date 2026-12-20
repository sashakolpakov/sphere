# Positive word charts in the six-letter mother

Consider the [eight returns](eight-returns-without-full-cycles-in-the-free-mother.md)
in
$$
 \Gamma=\langle a,b,c,d,e,f\mid a=e c^{-1} f b^{-1}d\rangle ,
 \qquad a,\ c,\ ba,\ bc,\ d,\ f,\ fe,\ ed .
$$
Write $G$ for the point stabilizer modulo the normal closure of
all their based first returns. Compose permutations rightmost first,
read group products in traversal order, and write $\nu$ for the
number of cycles. We study the sector
$$
         s=c b a=1,\qquad t=f e d=d,\qquad d\text{ full}.        \tag{1}
$$
There is no transitivity assumption on $a,c$. This allows a
surplus of positive words in the following equivalence.

A **positive word chart** on $m$ sites has two permutations $a,V$.
The cycles of $V$ are the letters, the cycles of $a$ the cyclic
words. At $i$ read the letter $p_i$ of that site, imposing
$$
      p_i=p_{V i},\qquad
      p_i p_{a i}\cdots p_{a^{l-1}i}=1
                    \quad(l\text{ the length at }i).              \tag{2}
$$
Set $R=a V a^{-1}$. Require the incidence graph of $V,R$ to be
connected and plane in the sense
$$
     \langle V,R\rangle\text{ transitive},\qquad
     2\nu(V)+\nu(V R^{-1})=m+2 .                                \tag{3}
$$
This is the one-vertex positive case of the
[signed word transfer](a-single-walk-group-in-the-three-layer-action.md#arbitrary-words-and-triangles).
A turn from $a^{-1}i$ to $i$ joins the $R$ cycle at $i$ to the
$V$ cycle there, using opposite letter orders. The two-graph
argument below gives an exact realization inside (1).

* Every action in (1) with finite $G$ reduces to a disjoint list
  of such charts with free product of the groups (2).
* Every chart with full column rank of its word-by-letter
  incidence matrix over the rationals gives an action in (1)
  with exactly its group (2). The degree is
  $n=2m+1-2\nu(V)\le 2m-1$. The permutation $f$ can even be
  an involution.

In particular let $P_m$ count charts with trivial group and $D_n$
count actions in (1) with trivial $G$, both up to simultaneous
renaming. For an absolute $K$,
$$
 \begin{aligned}
    P_m&\le\sum_{m\le n<2m} 2^n D_n,\\
    D_n&\le K^n\max_{\sum m_i=n}\prod_i P_{m_i},\qquad
    D_n\le384 S_{16n}.                                          \tag{4}
 \end{aligned}
$$
Thus unbounded log count per site for the positive charts is
equivalent to that for this sector, and either gives the desired
superexponential lower bound. The direct signed transfer already
counts charts at four tetrahedra per site, with at most an
exponential cost to mark the orientations. Here the point is to
identify precisely the sector and the role of its separate trees.

## Numerical tests and the exact group

For a full permutation $d$, a prefix $u\preceq d$ means
$\nu(u)+\nu(u^{-1}d)=n+1$. Equivalently the cycles are
noncrossing in the full order with their induced orders.
Put $V=c d$ and $W=f a$. Equation (1) gives $b=c^{-1}a^{-1}$
and $e=f^{-1}$, and the mother relation is exactly
$$
                       W V W^{-1}=c .                           \tag{5}
$$

Finiteness of $G$ implies
$$
 \begin{gathered}
     (a,c)\text{ has an incidence forest},\qquad
     f\preceq d,\qquad c^{-1}\preceq d,\qquad
     \nu(c)=\nu(V)=(n+1)/2 .                                    \tag{6}
 \end{gathered}
$$
Here and below an incidence graph has a vertex for each cycle
of either given permutation and one edge per name between the
corresponding cycles.

For clarity use the three pair equalities in
[the eight-slot calculation](eight-returns-without-full-cycles-in-the-free-mother.md#what-the-return-count-forces).
Its rank argument applies over the rationals. For a cycle
indicator $z$ the row is $z-Mz$ or $z-Nz$ with the indicated
matching acting on columns. At a joint orbit of the two return
permutations subtract the second sums from the first. These
give the same dependence count because a linear combination
vanishing on all rows requires the three coefficients at a slot
to agree up to the fixed signs. Finiteness gives full rational
rank. Equivalently for just a trivial $G$ one may use the
binary version directly.

The first pair has one orbit per joint orbit of $a,b,c$, hence
of $a,c$. If their number is $i$, the return count is
$2\nu(a)+2\nu(c)=2n+2i$ since $ba=c^{-1}$ and
$bc=c^{-1}a^{-1}c$. This proves the forest condition. The
second pair has one orbit since $d$ is full. It gives
$1+\nu(f)+n+\nu(f^{-1}d)=2n+2$. On the $4n$ outgoing slots the
two return permutations are jointly transitive, since the four
base roles are connected and the return $d$ fixes one role
and traverses all names there. Their cycle counts are
$2\nu(c)$ and $1+n$. The relative permutation has $2n$
cycles there by the two alternating components of the base
lifted without any sheet change around each. Thus the third
pair gives $2\nu(c)+1+n+2n=4n+2$. Equation (5) now proves (6).

Conversely assume just (1), (5), (6) with the indicated choices
of $b,e$. Normalize labels on $a,b,c$ to one component by
component as in the [two-tree proof](two-pairs-of-incidence-trees-in-the-six-letter-mother.md#from-the-eight-returns-to-the-commuting-labels).
Indeed pure returns of $a,c$ allow both to be made bare
on their forest. The $b$ labels left in the other two returns
are then killed by leaf removal in the conjugate forest
$(a c a^{-1},a)$.

The $fe$ returns give $e=f^{-1}$ also on labels. Since $d$ is
full and $f\preceq d$, the $f,d$ labels are simultaneously
differences of potentials $z_i$. To see this, temporarily make
$d$ bare along its cycle. Then the $f$ labels satisfy products
on the $f$ cycles and inverse products on the $f^{-1}d$ cycles.
These two permutations have an incidence tree by the prefix
condition and transitivity, so leaf removal kills the labels.
Undoing the temporary change gives labels $z_i^{-1}z_{f i}$
and $z_i^{-1}z_{d i}$ with one $z$ pinned.

In coordinates making $f,d$ bare, write
$$
                p_i=z_i z_{a i}^{-1},\qquad
                q_i=z_i z_{c^{-1}i}^{-1}.
$$
These are the labels of $a,c^{-1}$ respectively. They are
arbitrary subject to the separate cycle products being one.
Indeed they recover the $z_i$ by integration on each $(a,c)$
component up to a right factor per component. Those factors
are precisely the remaining coordinate choices there, fixing
the one in the base component. This can also be done directly
by first pinning the full $d$ cycle, then integrating the
$a,c$ labels on their forest.

The labelled identity $c^{-1}W=W V^{-1}$ becomes
$$
                 p_i q_{W i}=q_i p_{V^{-1}i}.                    \tag{7}
$$
Multiplying $q_i=p_i q_{W i}p_{V^{-1}i}^{-1}$ around a
$V^{-1}$ cycle telescopes. The middle factors are a
$c^{-1}$ cycle product by (5). Thus $q$ has pure products on
both $V^{-1}$ and $c^{-1}$. The pair has an incidence tree
since $d=c^{-1} V$ is full and (6) holds. Removing its leaves
gives $q=1$, and the remaining group is exactly (2).

## The chart and its components

Equation (5) says $R=f^{-1} c f$. Use two copies of the names
in the full order $+i,-i,+d i,-d i,\ldots$. On them let $H$
act by $c^{-1}$ on plus and $V$ on minus. Let $M$ match $-i$
to $+f i$. Both $H$ and $M$ are prefixes of this order. For
$H$, its inverse times the order is a matching since $c d=V$,
and $\nu(H)=n+1$. For $M$, the complementary permutation has
the cycles of $f$ and $f^{-1}d$.

Thus $H,M$ are plane on each component, by restricting the
common order to that component and using the
[common-prefix criterion](two-plane-matchings-on-one-slot-rotation.md#how-much-information-is-lost-by-forgetting-two-orders).
The return of $H M$ to minus sites is $V R^{-1}$. Consequently
the components are precisely the joint orbits of $V,R$, and
each satisfies (3) with the size of that component.

If $G$ is finite, $a$ must preserve each such orbit. In fact
for any array $h$ constant on the orbits,
$p_i=h_i-h_{a i}$ solves (2) additively, since $aV=R a$.
Over the rationals every such solution must vanish. Therefore
(2) splits into the claimed free product.

This also proves the second inequality of (4). Fix $d$ in
numbered cyclic order. Specifying $f,c^{-1}$ as two prefixes
costs at most $16^n$. The permutations $V,R$ are then fixed.
On each component of size $m_i$, transporting the named chart
back from an isomorphism class costs at most $m_i$ choices
since the centralizer of its transitive pair $V,R$ acts freely.
This determines $a$, then $b,e$, and the product of the extra
factors is at most exponential. The last bound of (4) is the
eight-return transfer.

## One tree which is a forest in the other graph

Start now from a connected chart on $m$ sites with
$k=\nu(a)$ words and $h=\nu(V)$ letters. Its incidence matrix
has entry $|O\cap P|$ at word cycle $O$ and letter cycle $P$.
Assume rank $h$, as is necessary for a finite group.
The two graphs
$$
                     L=(V,R),\qquad J=(a,R)
$$
are connected since $\langle a,R\rangle=\langle a,V\rangle$
contains $\langle V,R\rangle$. We claim that some set of sites
forms a spanning tree in $L$ and a forest in $J$.

For either graph its cycle space over the reals consists of
arrays summing to zero on every cycle of both permutations.
This uses the orientation from the first side to the second.
Let $Z$ be the cycle space of $L$, of dimension
$r=m+1-2h$. The permutation matrix $A$ of $a$ sends the
coordinate at $i$ to the coordinate at $a i$. Then $(1-A)Z$
lies in the cycle space of $J$, since $a$ sends $V$ cycles
to $R$ cycles. The kernel on $Z$ consists of arrays constant
on the $a$ cycles with zero $V$ sums. Their $R$ sums then vanish
automatically. Thus this kernel has dimension $k-h$, and
$(1-A)Z$ has dimension $m+1-k-h$, the entire cycle dimension
of $J$.

Choose columns $B$ forming a basis of a complement of this
kernel in $Z$. The matrix $B^t(1-A)B$ is nonsingular since
$$
                       v^t(1-A)v=\tfrac12\|(1-A)v\|^2 .
$$
By Cauchy–Binet some set of sites $I$ gives nonsingular square
row minors of both $B$ and $(1-A)B$. The empty minor is allowed.
Thus on deleting $I$ no nonzero cycle vector of $J$ survives.
The restrictions at $I$ are independent on $Z$, so extend
them to a coordinate basis of $Z$ by adding sites to $I$.
Deleting the enlarged set leaves a forest in each graph and
exactly $2h-1$ edges in $L$. This proves the claim.

## Inserting singleton words

Use such a tree and add a new site $i'$ for each of its $r$
omitted sites $i$. Extend $a,V,R$ by fixing the new sites.
This adds one singleton word killing its own fresh letter per
new site. Put
$$
       f=\prod_i(i\ i'),\qquad c=f R f,\qquad
       d=c^{-1} V,\qquad b=c^{-1}a^{-1},\qquad e=f^{-1}.
$$
The products in $f$ run over omitted sites. In each incidence
graph $(V,c)$ and $(a,c)$ the retained edges are unchanged.
Each omitted edge has become two leaves, one at each of its
old ends. Thus $(V,c)$ is a tree and $(a,c)$ a forest.
The product $d$ is full by the permutation pair inequality,
$c^{-1}\preceq d$, and (5) holds.

Moreover $f^{-1}d=R^{-1} f V$ has the count of $f V R^{-1}$.
Each transposition of $f$ absorbs a distinct new singleton
into an old cycle. Hence
$$
              \nu(f^{-1}d)=m+2-2h=r+1
$$
by (3) on the old sites. As $\nu(f)=m$, this proves
$f\preceq d$ and verifies all of (6). The resulting action has
degree $m+r$ and its exact group is the original chart group
by (7). Mark the inserted sites. Deleting them from the recovered
$a,V$ recovers the original chart. This proves the first
inequality of (4).

## Universality by splitting the signs

In fact both growth tests in (4) are universal. They remain so
with the following restrictions.

* In the positive chart require equally many words and letters,
  with words of length two and three only.
* In (1) require both incidence graphs $(a,c)$ and $(V,c)$ to
  be trees, $f$ involutive and the lengths in $a$ at most three.

Here are the conversion and its counting cost. Start from a
passing [fixed-rotation system](fixed-rotation-and-an-exact-free-hexagon-lower-test.md)
on $6q$ ports with $q$ star pairs and $q$ triangular words.
These are signed words at a single vertex. Each matched pair
of stars gives a directed letter with its two ends. The reversing
identification of slots matches the two occurrences of each
traversal at its ends, one head to one tail. Thus the order
of occurrences at one end is the reverse of that at the other.
The turn from one traversal to the next is exactly a fixed
link, so the turn graph is connected and plane.

Take the cyclic list of occurrences of a letter at its source,
marked by traversal signs. Divide into maximal constant-sign
runs, taking just one run for a constant list. Cut the cyclic
list of runs once. Replace the occurrences in each run by a
new letter, all positive, and for consecutive runs in this
linear order add a length-two word on their two letters.
Along the path these words identify successive letters as
inverses. Choosing the first as the old letter or its inverse
according to the first sign recovers the entire signed
presentation, over arbitrary groups.

At each original end replace its vertex by a path of new ends,
one per run. On a positive run its source stays at the original
source, and on a negative run its target lies at that source.
Consecutive runs have opposite signs. Hence the two turns of
the added word give exactly the path links, one at each
original end. At the old source use the order preceding link,
external occurrences in run order, following link, omitting
absent links. At the other old end reverse this order. This
gives opposite orders at paired ends. Contracting the path
links concatenates the old cyclic lists. Each contraction
of a link with distinct ends preserves connectivity and the
number of rotation circuits, as one simply skips its two ports
in the circuits. The expansion therefore preserves the plane
equality. Taking $V$ to be the new source orders and $a$ to
be word succession gives exactly (3).

If there were $j$ extra runs beyond one per letter, the new
chart has $m=3q+2j$ sites, $h=q+j$ letters and $q+j$ words,
with $0\le j\le2q$. Mark the paths and signs to recover the
original signed system. The length-two words already distinguish
the added rows, and contraction recovers the original turns,
orders and pairing of occurrences. Under the fixed-rotation
count the initial fixed link and star data have transitive
joint action, so transporting the recovered system back to
the named data costs at most $6q$ additional choices. All
other marks cost at most exponentially many choices in $q$.

The singleton extension now has $q+1$ omitted sites,
$n=4q+2j+1\le8q+1$ and both graphs are trees, since the two
old graphs have the same number of vertices. The added words
are singletons. Thus, writing $D_n^*$ for this restricted sector,
the fixed-rotation count on $6q$ ports satisfies
$$
               B_q\le K_1^q\max_{4q+1\le n\le8q+1} D_n^*
$$
for an absolute $K_1$. The same argument before inserting
singletons bounds $B_q$ by an exponential factor times the
maximum restricted positive count for $3q\le m\le7q$.
The reverse comparison to the sphere count follows from (4).
Finally the fixed-rotation product bound shows that if these
restricted counts are at most exponential then so is $S_N$.

[Verification of the common tree, extension, labelled equations and sign splitting](verify_positive_word_charts.py)
