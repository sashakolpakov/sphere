# Expanding four-generator actions from line libraries

Fix an integer $k\ge6$. Put $q=kb$, $n=q^3$, and

\[
 F=(2k^2-k-5)b^2-2.
\]

For every nonempty library $\mathcal C$ of full $q$-cycles having
actual registered permutation-ball cost at most $t_q$, the construction
below gives at least

\[
 \frac{|\mathcal C|^F}{(q!)^3}
 \tag{1}
\]

index-$n$ point-stabilizer conjugacy classes in $F_4$. Their monodromy
is $S_n$, their normal kernels are distinct, and their named Schreier
graphs have a uniform positive edge-expansion constant depending only
on $k$. Their native covers of $K_{3,3}$ also expand uniformly. Each
native cover has an actual triangulated sphere host of size

\[
                         C_k n+F t_q.                 \tag{2}
\]

The number in (1) is a lower bound and may be less than one for a very
small library. The construction itself is nonempty. The proof applies
for $b\ge2$; $b=1$ is a harmless fixed-size case for each fixed $k$.

For an arbitrary nonempty library $\mathcal A\subseteq S_q$, the same
statement holds with
$|\mathcal C|\ge\lceil|\mathcal A|/q\rceil$, and the extra $O(q)$
cost per free line is absorbed in $C_k n$. Thus no restriction to full
cycles needs to be imposed on the initial cheap library.

Here a library cost includes the actual three-ball, its ordered end
charts and all material strand subdivisions. The result does not assert
that arbitrary full cycles have linear cost. The remaining geometric
target is a library for which $\log|\mathcal A|/(q+t_q)$ is unbounded.

## Five full-cycle donors at every coarse size

On $b$ sites start with the numerical cycle $\gamma$ and the four
permutations of the [all-size Margulis backbone](expanding-actions-from-link-partitions.md#four-fixed-permutations-on-exactly-n-stations).
Their undirected, generator-named multigraph has an absolute expansion
constant, and all five have registered ports of cost $O(b)$.

Turn each of the four non-cyclic donors $p$ into a full cycle. Write
each cycle with its maximum first and arrange cycles by increasing
maxima $r_1<\cdots<r_s$. Put

\[
                 D=(r_1\ \cdots\ r_s)p.
\]

This is the full cycle obtained by concatenating those cycle words.
The same operation has an $O(b)$ target port: extract the representatives
stably, rotate that packet once, and restore its locations. It is also
the [geometric Foata weld](local-adjacent-pair-normalization-and-permutation-fibres.md#a-degree-preserving-foata-weld).

Expansion survives. An unchanged $p$-edge remains a $D$-edge. If an
old edge ended at $r_i$, follow its new edge to $r_{i+1}$, then follow
the numerical rim backwards to $r_i$. For each donor these rim
intervals partition the rim; each new donor edge is used once. Including
the original rim, the total congestion of this routing is at most five.
Every old cut edge therefore supplies a crossing on one of these paths,
so the new cut has at least one fifth as many edges as the old cut.
Denote the resulting five full cycles by $D_0=\gamma,D_1,\ldots,D_4$.

The order of representatives is important only for the library fibre
below: increasing **minima** still joins cycles, but does not have the
claimed $b$-to-one Foata inverse. Increasing maxima, used here, does.

## The protected coordinate lines

Write a coordinate as $ka+i$, with coarse coordinate $a\in[b]$ and
offset $i\in[k]$. The block inflation of a full $b$-cycle $D$ is

\[
 ka+i\longmapsto
 \begin{cases}
 ka+i+1,&i<k-1,\\
 kD(a),&i=k-1.
 \end{cases}                                           \tag{3}
\]

It is a full $q$-cycle. Its within-block steps are fixed, and the
between-block steps follow $D$. It has an $O(q)$ port: first rotate
within the consecutive $k$-blocks; then apply the supplied $D$-port
only to the offset-zero outputs, using stable extraction and insertion.

On $[q]^3$ define permutations $X,Y,Z$, each changing only its
named coordinate, as follows. All prescriptions repeat for every pair
of coarse transverse coordinates.

* Protect every X-line. At transverse offsets
  $(y,z)=(0,0),(1,0),\ldots,(4,0)$, use (3) with the five donors.
  On all other X-lines use the numerical donor.
* Protect the $k$ Y-lines with x-offset $1$, one for each z-offset.
  At z-offsets $0,\ldots,4$ use the five donors; on any remaining
  protected lines use the numerical donor.
* Protect the five Z-lines with transverse offsets
  $(x,y)=(1,0),(2,0),\ldots,(5,0)$, using the five donors.

All remaining Y/Z lines are free except their two origin lines. On
each free line independently choose a member of $\mathcal C$.
On the origin Y-line and origin Z-line fix zero and cycle the other
$q-1$ positions numerically. Equivalently delete zero from a fixed
full numerical cycle. Both origin lines have x-offset zero, so neither
was protected. In particular this modification touches no edge of
the protected cluster tree below.

The counts are $k^2b^2$ protected X-lines, $kb^2$ protected Y-lines,
and $5b^2$ protected Z-lines. Thus the two free-coordinate families
have exactly

\[
 (k^2-k)b^2-1+(k^2-5)b^2-1=F
\]

independent library slots. On the origin X-line the donor is numerical,
so $X(0,0,0)=(1,0,0)$. Write this latter site as $e_x$, and put
$K=(0\ e_x)$.

## Uniform expansion

A coarse cell has $k^3$ sites. Keep all within-block X paths, then
the within-block Y paths at x-offset $1$, then the within-block Z path
at offsets $(x,y)=(1,0)$. They connect the cell and have

\[
 k^2(k-1)+k(k-1)+(k-1)=k^3-1
\]

edges, hence form a tree. On contracting these cells, the between-block
edges at the five specified offsets contain the Cartesian cube of the
five-donor graph. These edges are distinct physical edges even if some
donor permutations coincide, so the quotient retains their multiplicity.

The Cartesian cube has an absolute expansion constant. One direct
argument uses the variance inequality for independent coordinates.
If $S\subseteq[b]^3$, a coordinate line containing $s$ of its $b$
sites contributes at least $h_D\min(s,b-s)$, hence at least
$h_D s(1-s/b)$, cut edges. Summing the three conditional variances
dominates the variance of the indicator of $S$. Thus its cut has at
least $h_D|S|(1-|S|/b^3)$, or at least
$(h_D/2)\min(|S|,|S^c|)$, edges.

Expanding each quotient vertex into the fixed-size cluster tree
preserves uniform expansion. Explicitly put $a=k^3$, let $h_Q$ be
the quotient expansion constant, and let $m$ clusters meet both sides
of a cut. Their tree edges give at least $m$ cut edges. Use only the chosen five donor cycles in each quotient direction. This quotient subgraph has degree at most thirty. If the smaller side has size $s$, the
edges between wholly opposite clusters contribute at least

\[
                 h_Qs/a-(30+h_Q)m.
\]

Combining the two bounds gives at least
$h_Qs/[a(31+h_Q)]$ cut edges. Free lines and $K$ only add edges.
This proves expansion for the four-generator Schreier graph uniformly
over all library choices.

## Full symmetric monodromy and the inverse

The protected graph is connected. Let $G=\langle X,Y,Z,K\rangle$,
and let $H\lhd G$ be the normal closure of $K$. Its generators are
transpositions, so its orbits are the connected components of their
edge graph. Conjugating $K$ by powers of $X$ joins the whole origin
X-line. Let $B$ be the resulting $H$-orbit containing zero. Since
$X0=e_x\in B$, $X B=B$. Both $Y,Z$ fix zero, so they also preserve
$B$; $K$ does as well. Transitivity gives $B=\Omega$. A connected
graph's edge transpositions generate its full symmetric group, proving
$H=G=S_n$.

The X-cycles are exactly its coordinate lines. The Y-cycles likewise
recover their lines except for one fixed point and one $(q-1)$-cycle;
their union restores the exceptional line. The same applies to Z.
Consequently any isomorphism of the named actions preserves the three
coordinate-line equivalence relations. Each output coordinate then
depends only on the corresponding input coordinate, so the isomorphism
is an independent permutation of each coordinate set. There are at most
$(q!)^3$ choices. This proves (1). Point stabilizers are maximal,
and equal normal kernels would differ by an automorphism of $S_n$.
Here $n\ge216$, so every such automorphism is inner; the normal kernels
therefore also distinguish these unbased actions.

## Native rank four and the actual host cost

Use base colour $j-i\pmod3$ on $B_iW_j$, and fix the rooted path
tree $B_0W_0,B_0W_1,B_1W_0,B_1W_2,B_2W_1$. All tree transports are
identity. Put Z on chord $B_0W_2$, X on $B_1W_1$, Y on $B_2W_0$,
and K on $B_2W_2$. Each is a permitted line transport of its base
colour. These are exactly the four fundamental generators, up to their
fixed naming order. Replacing each Schreier vertex by its six-vertex
tree fibre gives the native cubic cover, a bounded connected replacement;
it therefore also has uniform expansion.

Apply the actual six-box and nine-tube construction in
[the masked line-cover host](masked-line-permutations-and-rank-four-sphere-hosts.md#the-line-permutations).
Every line has its own ball socket with the two literal ordered banks.
Identity fields, protected block inflations, the two exceptional cycles,
and K all have $O(q)$ line ports, hence total $O(n)$ cost. Each of
the $F$ remaining sockets uses its supplied library ball. The shell
and bank standardizations cost $O(n)$, proving (2). This uses no
unpriced transfer between independent endpoint orderings.

For arbitrary $\mathcal A$, the Foata map above is exactly $q$-to-one
on all of $S_q$: choose a start in a full cyclic word, then cut before
each left-to-right record maximum. Restricting the map to $\mathcal A$
therefore leaves at least $\lceil|\mathcal A|/q\rceil$ full cycles.
The target-only extraction, rotation and reinsertion adds $O(q)$ to
each supplied fixed-boundary port. No cheapness is inferred from the
algebraic description of a free $q$-cycle.

The generic library bound remains $t_q=O(q\log q)$, which yields a
host budget at the same order as the logarithm of the full-library
count. The result supplies expansion, full symmetric monodromy and a
small inverse loss at no additional asymptotic geometric cost; a
superexponential sphere lower bound still requires a better local library.

## Finite verification

[The verifier](verify_expanding_line_library_actions.py) checks all donor
routes at $1\le b\le24$, including their congestion bound, and exhausts
the Foata fibres through $q=7$. It also checks the actual coordinate
permutations for $(k,b)=(6,1),(6,2),(6,3),(7,2)$: respectively
$59,242,547,342$ free lines, every cluster tree, all $15b^3$ quotient
edge witnesses, the intrinsic coordinate foliations, and the transitivity
and origin-line certificate for symmetric monodromy. All checks pass.
These are exact combinatorial checks; the expansion and sphere-host
claims use the all-size proofs above.
