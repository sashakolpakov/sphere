# Two unequal positive runs at a common prefix in the Nielsen mother

Compose rightmost first. Write $R\le L$ when $|R|+|R^{-1}L|=|L|$,
with $|R|=n-c(R)$ on $n$ names. Use the positive pair criterion in
[the Nielsen mother](an-exact-commutator-test-for-positive-returns-in-the-nielsen-mother.md),
including its version for several joint orbits.

## A column construction

On $s=2q-1$ names choose $U,P,A$ with
$$
 c(U)=q,\qquad G=PUP^{-1},\qquad U^{-1}G\text{ full},\qquad
 U^{-1}A\le U^{-1}G.
$$
Choose positive integers $d_i$ constant on cycles of $P$, allowing one.
Let $R i=P^{d_i} i$ and require $c(V)=q$ for $V=A R$.
Take letters $y_i=y_{V i}$, one per $V$ cycle. For each $U$ cycle take
the concatenation in its cyclic order of the words
$$
      y_i y_{P^{-1} i}\cdots y_{P^{1-d_i} i}.                 \tag{1}
$$
If the group is trivial, this input contributes to the sphere count
at size $30M$, where $M=\sum_i d_i$. The inverse multiplicity on
inputs up to simultaneous conjugacy is at most $48 C^M$ for an absolute
constant $C$. The extra step for height-one columns is given below.

Use $M$ sites $(i,j)$, where $0\le j<d_i$. Let $t$ increase the level,
wrapping to $(U i,0)$ at the top. Let $v$ apply $P$ and increase the
level, wrapping to $(A P i,0)$ at the top. These are permutations.
The $t$ and $v$ returns at the bottom are $U,V$.
The letter at $(i,j)$ is the $V$-cycle containing $P^{-j}i$.
The positive words of this pair are precisely (1).
Conversely after marking all bottom sites the $t$ columns, their
heights and $U$ are known. On the columns of height at least two,
reading the first $v$ step gives $P$ there.

## The commutator at the two ends

Write $I=\{i:d_i=1\}$ and put
$$
 K_0=G A^{-1},\qquad K_1=U^{-1}A.
$$
Then $c(K_0)+c(K_1)=s+1$ by the prefix condition. Let
$K=t^{-1}vtv^{-1}$. The intermediate sites strictly between bottom
and top are fixed by $K$. If all heights exceed one, $K$ acts on
the bottom and top by $K_0,K_1$ respectively.

In general take both abstract seam levels of size $s$, with these
same permutations. At each $i\in I$ cross the two continuations.
At a crossed index keep the site incoming from $K_1$ and going
out by $K_0$. Suppress the other site, incoming from $K_0$ and
going out by $K_1$. This gives precisely
the permutation $K$ on the actual bottom and top sites. To see it
without assuming any intermediate levels, from a bottom $AP j$
the first two steps $v^{-1},t$ reach the bottom $Uj$. The last
two steps $v,t^{-1}$ reach the bottom $P Uj$ when $Uj\notin I$
and the top $U^{-1}A P Uj$ otherwise. Thus the bottom $i$ goes
by $K_0$ to a bottom with index $K_0 i$ unless $K_0 i\in I$,
in which case it goes to the top at $K_1K_0 i$. On a genuine
top of height at least two the rule is $K_1$. Labelling a remaining seam site by its physical index gives the
indicated actual permutation.

For the count use incoming copies on the double seam,
before suppressing any sites. Form the bipartite graph $D$ on cycles of
$K_0,K_1$ with one edge $i$ between the corresponding cycles for
every $i\in I$. Allow isolated vertices. Let $\beta$ be its cycle
rank and $h$ the number of joint orbits of $t,v$.

Every orbit-constant real function on the whole table restricts
to a list $f$ on the bottom. Each actual site has value $f_i$ by
the vertical $t$ steps. Thus $fU=f$, $fP=f$ off $I$, and
$fAP=f$, the last equality following from the top $v$ steps.
Consequently
$$
 a=f P^{-1},\quad b=f,\qquad aK_0=b,\qquad bK_1=a.
$$
The difference $b-a$ is supported on $I$ and sums to zero on
every $K_0$ and every $K_1$ cycle. It is a circulation on $D$.
The kernel of $f\mapsto b-a$ consists of constants since $U,P$
generate a transitive action. Thus $\beta\ge h-1$.

Moreover a list on the incoming copies of the two abstract seams
gives a function constant on the spliced circuits exactly when its
two parts $a,b$ satisfy
$$
 (a K_0,b K_1)=(a,b)\text{ off }I,\qquad
 (a K_0,b K_1)=(b,a)\text{ on }I .
$$
An incoming copy $j$ at $i$
continues on its own cycle off $I$, and at $i\in I$ sends its
value to the next incoming copy of $1-j$. The dimension
of this space of functions is the spliced circuit count $c_*$.
Its subspace with $a=b$ on $I$ has dimension
$c(K_0)+c(K_1)-|I|+\beta$, since the two lists are then constant
on the corresponding cycles and agree along the graph edges.
The orbit-constant lists above supply at least $h-1$ further
dimensions, by their differences. Including the fixed middle sites gives
$$
 \begin{aligned}
 c(K)&=M-2s+|I|+c_*\\
     &\ge M-2s+c(K_0)+c(K_1)+\beta+h-1\\
     &\ge M-2q+2h .
 \end{aligned}
$$
If (1) presents the trivial group, the incidence rank of the two
positive systems is $q$. The positive commutator inequality bounds
$c(K)$ from above by $M-2q+2h$. Equality gives the required criterion,
with $\beta=h-1$. Only full rational rank is needed for this numerical
conclusion.

## Recovering the columns of height one

The $P$ arrows on $I$ need not be separately visible. The following
argument accounts for their cost. It also accounts for the case of
unboundedly many joint orbits.

The entire permutation $AP$ is read on tops. Temporarily extend
$P$ from the complement of $I$ by the identity on $I$, obtaining
$P^0$. With $\delta=P(P^0)^{-1}$ put
$$
 K_0^0=P^0U(AP)^{-1},\quad K_1^0=U^{-1}(AP)(P^0)^{-1}.
$$
Then $K_0=\delta K_0^0$ and $K_1=K_1^0\delta^{-1}$. First returns
to $I$, denoted by $R_j$ and $R_j^0$, satisfy the identical formulas
$R_0=\delta R_0^0, R_1=R_1^0\delta^{-1}$. This follows by skipping
the points outside the support of $\delta$. In particular
$$
                   \Psi=R_1R_0=R_1^0R_0^0
$$
is known, and $R_0$ suffices to determine $P$.

Each nonisolated component of $D$ has the two rotations $R_0,R_1$
on its edges. The circuits of the spliced seams meeting $I$ are
exactly the cycles of $\Psi$. Indeed a trajectory on the two copies
switches at every visit to $I$, and two successive returns starting
on the outgoing $K_0$ copy give $R_1R_0$. All other circuits are
the isolated vertices of $D$. Let $d$ be the number of nonisolated
components. The equality for $c_*$ above gives
$$
                    c(\Psi)=d+\beta=d+h-1.
$$
This is the maximum circuit count on these components, since on
each connected component with $j$ edges the sum of the two cycle
counts and their product cycle count is at most $j+2$. Hence each
pair of rotations is plane.

Each $\Psi$ cycle belongs to one known joint orbit of the positive
table. Indeed $bR_1=a, aR_0=b$ on $I$ for every orbit function above,
by following the cycles outside $I$, so $b\Psi=b$. Join the $d$
nonisolated components of $D$ to the $h$ joint orbits, with an edge
for each $\Psi$ cycle. This graph is connected. Otherwise choose
nonconstant values on the joint orbits constant within its components.
Then $b$ is constant on the $I$ slots in each nonisolated component
of $D$, whence $a=bR_1=b$ on $I$. This contradicts injectivity modulo
constants of the difference map. Every nonisolated component meets
some $\Psi$ cycle. With the stated edge count this incidence is a tree.
When $I$ is empty this just says $h=1$.

Use the freedom of the Nielsen joining construction to specify a
cyclic order of the $h$ joint orbits. Namely use independent matched
adjacent joins in each orbit, reserve one in each, and reassign the
reserved second ends in the desired cyclic order as in the positive
criterion. Mark each reserved join and one starting orbit. Reading
the positive pair and the controlled joins in the resulting table
therefore recovers this linear order at exponential marking cost.
No naming of the other orbits is needed.

Here is a choice of the order that makes the remaining registration
cost linear in bits. Root the incidence tree at a joint orbit.
At an orbit process the incident $\Psi$ cycles other than its parent
cycle in any fixed order from the bottom-marked positive table.
At the component reached by each such cycle, supply the anonymous
rooted plane pair of rotations with an edge on its parent circuit
marked as root. The plane pair costs $O(j)$ bits on $j$ edges by
the ordinary plane tree and noncrossing cotree code. Use any
deterministic order of its other circuits. Visit the orbit children
in this order, finishing each subtree before the next. The resulting
first visit order of the orbits is the order specified by the
reserved joins. At a newly visited orbit indicate the slot on its
parent cycle matching the indicated anonymous circuit start. This
costs at most $O(1+\log M_H)$ bits for an orbit of $M_H$ positive
sites. In the direction from orbit to child plane pair one may root
the anonymous circuit at the preimage of a deterministic known
slot. Propagating along each $\Psi$ cycle matches every edge name
to its anonymous counterpart. This reconstructs $R_0$ and thus
the input. Orders within the numbered positive table can for
example use the least slot by any fixed canonical labelling after
the bottom and orbit marks. Equivalently root each individual orbit
at one site, order its sites by generator traversal, and choose
these roots in advance at total cost $O(M)$ bits. This latter
convention makes the orbit-side orders independent of the later
choice of the joining order.

All the marked subsets, starting positions, traversal roots, and
anonymous graphs together use $O(M)$ bits, since the anonymous
graphs have $|I|$ edges altogether and the orbit sizes sum to $M$.
The positive criterion bounds the flag readings over a sphere by
48. This proves the claimed multiplicity.

## A single full order and two unequal powers

On $n$ names with a distinguished $*$ choose $Y,\pi,F$ with
$$
  S=Y\pi^{-1}\text{ full},\qquad \pi *=F*=*,\qquad
                  F\le S,\quad\pi F^{-1}\pi^{-1}\le S .
$$
Choose $a_i\ge1$ constant on $Y$ cycles and congruent to $-1$
modulo their lengths. Choose $b_i\ge1$ on nonstar $\pi$ cycles
constant on each and congruent to $1$ modulo its length. Test the
positive presentation
$$
 \left(\prod_{j=1}^{a_i}x_{Y^{-j}i}\right)
 \left(\prod_{j=0}^{b_i-1}x_{F\pi^{-j}i}\right)=1
                       \quad(i\text{ any name}),                \tag{2}
$$
where the second product is absent at $*$. A pass gives the
preceding construction with $q=n$ and $M=\sum a_i+\sum_{i\ne *}b_i$.
There is no lower bound of two on either run length.

Indeed take names $e_i,o_i$ omitting $o_*$. Let $U$ exchange the
two names at each index other than $*$, fixing $e_*$. Use
$P=(Y,\pi)$ on the two banks. Then $G$ pairs $o_i$ with $e_{Si}$,
fixing $e_{S*}$. Put $D=YF\pi^{-1}$ and
$$
 A e_i=o_{F^{-1}i}\ (i\ne *),\qquad
 A o_i=e_{D i},\qquad A e_*=e_{Y*}.
$$
The full order $U^{-1}G$ starts at $e_*$, continues through the
other first-bank names in reverse $S$ order, and returns by the
second-bank names in forward $S$ order starting at $o_{S*}$.
The order $U^{-1}A$ acts on the first-bank nonstar names by
$F^{-1}$ and on the second bank completed by $e_*$ by $D$. These
two sets are cyclic intervals. The first restriction is a prefix by
$F\le S$, the second by $D=S\pi F\pi^{-1}$ and the other prefix
hypothesis. This proves the geodesic condition.

The heights are $a_i$ on $e_i$ and $b_i$ on $o_i$. Thus $V=AR$
pairs $o_i$ to $e_{Y F i}$ and fixes $e_{Y*}$. Call the letter of
$e_{Y i}$ by $x_i$. Reading (1) gives exactly (2). Marking the two
banks costs linearly many bits. From $U$ the bank identification
and $*$ are recovered, and from $P,A$ the permutations are then
known. Fixing $S$ as the numerical order starting at $*$ removes
simultaneous renaming entirely.

## A numerical stock and its group limitation

For even $r$ put four sites in a $Y$-cycle at each of the $r$
stations of a path. Use $\pi$ transpositions along the path.
At each end station fix one site by $\pi$, using one as $*$.
The remaining two sites per station are adjacent in its $Y$ cycle,
called $a_i,b_i$ in order. Choose any matching of the stations.
Across each matched pair $(i,j)$ pair $a_i,a_j$ and $b_i,b_j$ by
$\pi$. Then $S$ is full. Before the two extra positions per station
are inserted the path gives a single circuit by leaf removal.
Inserting just one of each matched pair of parallel connections
splits the circuit. The other connection rejoins it since its gaps
follow the first inserted positions at the two ends. Induct over
the matched pairs.

In particular $S(a_i)=b_j$, $S(a_j)=b_i$. Any subset of the swaps
$(a_i,b_j),(a_j,b_i)$ over these pairs may be used as $F$, since
they are disjoint adjacent swaps on $S$ and conjugating by $\pi$
just exchanges the two options. With $a=b=3$ the numerical column
criterion holds and all heights exceed one. The free matching
gives $(r-1)!!$ choices up to exponential marks, by marking the
path, root station and the two parallel roles. But this does not
give the lower bound for passes. Assign additive values $+1$
to $a_i,b_j$ and $-1$ to $a_j,b_i$ at one matched pair, zero
elsewhere. Every $Y$ sum and $\pi$ sum vanishes and $F$ preserves
the assignment. Equation (2) reads zero on every row, including at
$*$, so a nontrivial character remains even for arbitrary allowed
heights. The unrestricted location of the common prefix is thus
important in this approach.

## Checks at height one

For an explicit passing family with $h$ arbitrarily large, use $2h$
indices from zero, $S$ numerical, $Y=(0\,1)(2\,3)\cdots$ and
$\pi=Y S$. Take $*=0,F=1$, all $a_i=1$ and $b_i=1$ on odd
indices, $2$ at positive even indices. This works because $\pi$
fixes every even index. Equation (2) at zero is $x_1=1$, and the
odd equation gives $x_0=1$. On each other pair $u,u+1$ the equations
are $x_{u+1}x_u^2=1$ and $x_u x_{u+1}=1$, so the whole group is
trivial. The table has $h$ joint orbits since the bottom returns
$U,V$ connect just the names over each pair and $P$ is the identity
on every tall column.

The script [for the column construction](verify_positive_shear.py) checks the actual
commutator arrows, word readings, incidence and recovery identities,
including this family and a strict nonpassing example with $h=2$
and $\beta=3$.
