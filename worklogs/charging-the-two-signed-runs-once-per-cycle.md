# Charging the two signed runs once per cycle

Use the permutations and words of
[the variable power construction](variable-powers-in-two-signed-runs-of-the-free-mother.md).
Write $fg=L$ with $L$ the fixed numerical successor on $m$ sites.
For each cycle $J$ of $g$ choose $r_J\ge1$ and for each cycle $K$ of
$f$ choose $s_K\ge1$. At a site use the length of its containing
cycle. For prefixes $A,B$ of $L$ impose the permutation equation and
the words
$$
 \begin{aligned}
 FgA^{-1}g^{-1}G&=B,\qquad F(i)=f^{s_i+1}i,\quad G(i)=g^{r_i+1}i,\\
 u_{gi}\cdots u_{g^{r_i}i}&=u_{f^{-1}Bi}\cdots u_{f^{-s_{Bi}}Bi}.
 \end{aligned}
$$
A pass means these words present the trivial group. Define
$$
        h=\sum_{J\text{ of }g}r_J+\sum_{K\text{ of }f}s_K.
$$
Each length is counted **once per cycle**, even if it exceeds the
cycle size. Let $D(m,h)$ count all passing choices of $A,B,f$ and
both length assignments. There is an absolute $C$ with
$$
 D(m,h)\ \le\ C^{m+h} \sum_{j=1}^{24m+h} S_{4j}.               \tag{1}
$$
For lengths at least two, $24m$ may be replaced by $16m$.
In particular one can use runs of length up to the cycle size
plus one at linear cost in $m$, for arbitrary cycle types.
A count with $\log D(m,h)/(m+h)$ unbounded would give the desired
superexponential bound, even with the sum in (1).

## A substitution on the ordered occurrences

Recall the [one-vertex walk calculation](a-single-walk-group-in-the-three-layer-action.md#arbitrary-words-and-triangles)
in the free mother with returns $t,p,q,pt,qt,qp^{-1}$. Each
generator has a source and target with opposite cyclic orders of
its occurrences. Turns join consecutive ends of signed letters.
A connected plane graph of these turns and a trivial group suffice.
The cost is four times the total word length with at most 48
readings of the system per output before additional marks.

Suppose a positive subword $xy$ is used at a specified set of
disjoint places, allowing inverse readings. Use distinct generators
$x,y$. Require the corresponding turns to be consecutive at the
target of $x$ and the source of $y$, in opposite linear orders.
Introduce a fresh $z$, replace these copies by $z$ and add
$xy z^{-1}$. This is reversible over groups. On the turn graph
replace the whole indicated parallel set by one link. At the
source of $x$ move the consecutive block of occurrences to the
source of $z$, leaving a link between the two sources. At the
target of $y$ move its block to the target of $z$, leaving a
link between the two targets. The two new rotations are opposite
since those on the parallel set were opposite. Splitting a
consecutive block this way preserves connectivity and the plane
cycle equality. Indeed the new link contracts back to the original
rotation. Removing consecutive parallel links discards one
two-step circuit per removed link. All unsubstituted occurrences
keep their relative orders.


## Completing missing neighbours

The turns in (4) of the variable power calculation run between
ends $V_i,R_i$ in this alternating order around the clock. The
source of $u_i$ is $V_{fi}$ and its target is $R_i$. The source
rotation is
$$
                    P_{r_i},\ldots,P_1,N_1,\ldots,N_{s_i}
$$
where $P_j$ and $N_j$ mean the $j$-th letter of a left or a
right side in its positive reading. Each occurs once at this
letter. The target rotation is reversed. The two end orders
give a plane graph possibly with missing links between neighbours.

Where $r_i=1$ insert a double link from $R_i$ to $V_{Li}$.
Where $s_i=1$ insert a double link from $V_i$ to $R_i$.
Use one freely trivial word $x x^{-1}y y^{-1}$ per addition,
choosing the signed letters $x,y$ to start at the indicated
ends. Thus the first type has $x=u_i^{-1},y=u_{gi}$ and
the second $x=u_{f^{-1}i},y=u_i^{-1}$. These are the two
missing bundles of neighbour links in (4). They fit into the
same gaps as those bundles. At a target end use the gap after $N_1$ and before $P_1$
in its target rotation. At a source end use the gap after the last
$N$ and before the highest $P$ in its source rotation. If both
neighbour bundles are missing at one end, insert the second type
before the first in that end's rotation. Indeed in both lists
one encounters the links indexed by $N$ before those indexed
by $P$ when traversing the neighbour gap from $N$ to $P$.

Each addition also gives a loop on the other end of each of the
two letters. These use adjacent pairs of ports in the opposite
orders. To specify them, at each letter place two consecutive
ports per incident addition in its prescribed gap, taking any
order of these pairs in the same gap at one end and the reverse
at the other. For each addition put the two new links in opposite
orders at the two intended ends by assigning their two occurrences
accordingly. The remaining loops can be deleted first when checking
the rotations. This works even when $x$ and $y$ use opposite ends
of the same variable. The other neighbour bundles and the two
noncrossing lists are unchanged. The graph is now connected.
No added ports separate two consecutive $P$ positions or two
consecutive $N$ positions in their linear lists.


## Two sweeps on each cycle

Fix a $g$-cycle of length $l$ and write $r$ for its run length.
The positive sides on this cycle are all $l$ windows of length
$r$ in the periodic list of its letters. Start a period at any
letter. Cut the period into consecutive blocks of size $r$, with
a possibly shorter last block. For $r\ge l$ there is one block.
Repeat the cuts periodically. Each window meets a block in a
prefix, a proper suffix or the whole block, and we count a whole
block as a prefix. This follows since the window length is at
least each block length. Take separate visits to the same block
separately.

In a block of length $b$ number the letters $1,\ldots,b$.
For $k=2,\ldots,b$ compress the prefix through $k$ by adjoining
letter $k$ to the prefix through $k-1$. At letter $k$ these
are exactly positions $P_j$ with $k\le j\le r$. On the shorter
prefix they are positions $k-1$ through $r-1$ in its list of
uses, indexed by window position at its last letter. They omit
only the final index $r$ and, for a new prefix letter, the
defining occurrence. Thus the paired turns are consecutive in
opposite orders, and the substitution preserves the indicated
linear order on the new prefix. This proves the rule inductively.

The untouched block visits at letter $k$ have $1\le j<k$.
They belong to proper suffixes. For $k=b-1,\ldots,2$ adjoin
letter $k$ in front of the suffix starting at $k+1$. On that
suffix, indexed at its first letter, the uses are $2\le j\le k$.
They omit index one and any defining occurrence. On letter $k$
they use all positions $1\le j<k$. Again the orders match in
reverse and the substitutions apply. This leaves one letter per
piece. There are fewer than $2l$ new definitions. The same
procedure on each $f^{-1}$-cycle applies to the positive readings
of the right sides, with $N$ in place of $P$. This is valid
because a row can be read backwards for a substitution and then
restored. The two sets of substitutions use disjoint linear lists
at every original variable.

If $r\le l$, a window meets at most three pieces since at most one
shorter block can be strictly between its ends. A bound of
$2l+r$ on the total number of pieces follows more precisely by
counting crossed cuts. There are $\lceil l/r\rceil$ cuts in a
period, each crossed inside exactly $r-1$ windows counted with
multiplicity. Hence the total is
$l+\lceil l/r\rceil(r-1)\le 2l+r$. This calculation also holds
for $r>l$. Across both sides we use at most $4m+h$ letters after
substitution, at most $12m$ occurrences for the defining triples
and at most $8m$ for missing neighbours.

## Reading the permutations

Mark the orientations of the variables, the roles and directions
of the words, and the starting position in each. Mark the defined
letter of each definition. The number of choices is exponential
in the printed length, since the product of the lengths is at
most two to their sum. Definitions only refer to earlier letters.
Expanding them in the main rows recovers both original runs of
every row. No expansion history is needed.

At each original letter $u_t$ there is one left run starting there.
Its second letter identifies $g t$ if present. Otherwise read the
first type of added word for $t$. Similarly the right run starting
at $u_t$ gives $f^{-1}t$ if there is a second letter. Otherwise
the second type of added word ending its pair of signed letters
at $u_t^{-1}$ identifies $f^{-1}t$. Thus one origin names every
letter by the full cycle $fg$. The lengths are read from the runs.
The row with left start $u_{gi}$ has right start $u_{f^{-1}Bi}$,
so we recover $B$ and then $A$ by the permutation equation.
This proves (1).

[Ordered substitution and inverse checks](verify_signed_run_compression.py)
