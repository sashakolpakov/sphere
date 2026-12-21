# Protected pivots over arbitrary fields

Let $H$ have index $12N$ in the flag mother $\Gamma=A_4*_{C_3}S_3$,
with both factors acting freely. Take the normal closure $R_H$
of the first returns of $b^{-1}t$ in $H$. For any field $k$ put
$$
             d_k(H)=\dim_k((H/R_H)_{\rm ab}\otimes k).
$$
Then the [protected pivot bound](protecting-the-next-pivot-in-the-flag-mother.md)
holds in the same form,
$$
 \log\#\{[H]:d_k(H)\le h\}
       \le \frac{319N+1685h}{1938}\log(N+1)+O(N).
$$
In particular the unmarked rational homology sphere count satisfies
$$
                   \log H_N\le\frac{319}{1938}N\log(N+1)+O(N).
$$
All constants can be taken independent of the field. The
[short return estimate](used-turns-and-batches-of-short-returns-in-the-flag-mother.md)
already works with signed columns. We prove the same $11/57$
seed bound for every nonsingular matrix of order $n$ with at most
three nonzeros in each row, and justify the linear overhead for
signed return matrices.

## Low components over a field

Use the [two-order algorithm](one-fifth-by-propagating-two-entry-returns.md#two-orders-of-recovery).
The support of a column means its nonzero entries after addition
in the field. In particular all three occurrences of a row can
be in the same column without making that column zero in the row.

Use the binary proof with the following changes. Keep the free
degree-one and degree-two operations, the high rule and its
one postponement. Drop the pre-emption using sums along one-
and two-edge paths. Instead use the next rules.

* The two-entry columns give a multigraph whose components have
  at most as many edges as vertices, by independence. A cycle of
  length at most four, including two parallel edges, gives a free
  forward step. Its columns are supported on the cycle rows and
  are independent, hence span every unit there. Use a participating
  column of largest mass as pivot.
* For a large component select the connected subtree of size five
  through nine in a spanning tree, rooted at a leaf. Each vertex
  has at most two children. If it is impossible to find a distant
  pivot, the same bounded-support argument applies. An extra edge
  entirely inside a selected subtree could not survive a successful
  distant deletion since its column would become zero.
* At a matching, before the other matching choices, test whether
  any cubic column contains both ends of an edge $U$. If so,
  take $U$, allowing all distant cubic and high columns. Call this
  test A*. All other matching choices are used only when the two
  ends have no common cubic column.

In the inverse fallback for exclusions, the only two-row sum
needed is a linear combination cancelling their low column.
Both multipliers are nonzero. In particular if only one other
participating column meets the pair, and does so just once, the
sum cannot vanish. This is the one-contact test outside A*.
More generally a collection of participating low columns with no
other participating column or target row meeting its component
would be a dependence. This justifies the fallback on bounded
components even without any sign restrictions.

## The loss estimates

The estimate of one possible low-column loss per reverse step
continues to hold. Two columns of degree at most two sharing the
row being cleared have at most two other rows altogether. In a
free high inverse block the other columns form a connected
graph on at most as many columns as pivot rows, as in the
[field-independent algorithm](one-fifth-by-propagating-two-entry-returns.md#the-high-degree-rounds).
The degree-five column is not low. Hence this step costs at
most the number of rows removed.

In an A* five the cubic column becomes a singleton and is
protected from the distant reverse steps. It replaces the deleted
low edge in the count $\ell$. Thus at most three low columns are
lost. Pre-empt next with a free singleton step, losing at most
one more. This exceptional five and the following positive step
therefore cost at most four. In the backwards count for the last $t$ runs one
can consequently charge the two together, or just charge the
singleton if starting between them. This keeps the earlier
bound $5(t+D)+2t$ even though A* alone can lose three.
At $\ell\le200$ the five itself
loses nothing. An A* five can also take the place of the last A
after B or C, with the same bound of two exceptional fives in a run.

On other fives all contacts initially have distinct owners at their
low rows. All the [four-contact arguments](forcing-four-contacts-in-the-binary-return-matrix.md)
use only this condition and the fact that another nonexceptional
five requires the same matching conditions. A newly repeated
incidence across a low edge now forces A* or a higher priority,
and any nonmatching low component precludes a nonexceptional
five. Thus the same gain holds. An A3 five makes a component of
at least four rows as before. In the A2 calculation with a
following distant six, the tree has exactly three vertices.
Two new edges at the other owner would give either a fourth
vertex or a small cycle. A surviving second contact meeting
the three-row tree twice now just becomes a singleton, counted
in $\ell$. Meeting the tree three times would give a zero
column after deletion, which is impossible. These observations
give the same joint loss bound of $5a$.

## Why a cubic restart still takes credit

In the small range a distant cubic column $j$ has three neighbours.
After discarding $j$ they have two remaining entries each, in
columns originally of degree three. Make a graph with these
remaining columns as vertices and the three rows as edges.
Those rows are independent after the seed and tree deletions.
Every component is a tree or has equally many edges and vertices.

Suppose no surviving row on this side loses support. A component
with $b$ vertices and $b$ edges would remove all its columns by
reverse elimination, but they have $3b-2b=b$ external incidences.
Those rows would lose support. A tree with $b$ vertices leaves
one column, the combination killing its edges. Every coefficient
is nonzero by propagation. No two external incidences of the tree
can be in the same row since that row would lose support regardless
of the resulting coefficient. The resulting column has degree
$$
                         3b-2(b-1)=b+2.
$$
Thus a distant cubic deletion either creates a row of support
at most two, or leaves a column of degree at least four. In
particular a distant six cannot be the last step before a four
or the empty matrix. This argument also controls the first two
fives after a four. If a five follows a four immediately, the
preceding distant operations cannot have lowered a surviving
row degree or made a new low edge. The three low columns
created at the seed are surrounded by cubic columns. The same
holds around the possible new low edges after one more five.

The only change to either initial gain of three is A*. In this
case the four cubic incidences on the two rows give at least two
distinct columns, both becoming low, so the gain is at least one.
The next positive is free of cost in seeds and loses at most one.

Here are the details for the short intervals in the
[binary balance](protecting-the-next-pivot-in-the-flag-mother.md#balancing-the-gains).
Retain its notation $F,P,r,D,G,s$. The large-interval calculations
and the cases $r=0$ and $(D,r)=(1,2)$ are unchanged.

* Suppose $D=0$, $F=1$ and $P\le4$. If the first five is A*,
  the first run consists of just that five and the first positive
  is free. At $P=1$ the initial four alone contradicts this loss
  bound. For $P\ge2$ the losses are at most $1+2(P-2)+1=2P-2$,
  whereas the initial four and A* gain at least four. Thus
  $P\ge3$ and $G\le2P-6$. Then
  $s\le1+G+1+2(P-1)+(P-1)\le 11(P-1)/2$.
  If the first five is ordinary in the sense of not being A*,
  the initial gain is at least six, forcing $P=4$. An immediate
  second A* would bring this to seven, with the positive after
  the first run now free. Total losses would be at most six.
  Thus the same first-run bound as in the binary proof holds.
* Suppose $D=r=F=1$. Only a run immediately after the four
  can change the argument. An initial A* makes the run length
  one. If the second five is A*, the initial gain is at least
  seven, against at most $1+5$ lost by its free singleton step
  and the only remaining positive unit. Thus the run again has
  at most one five.

This completes the seed estimate.

## Linear reconstruction cost

Use the port model and the signed flow convention of
[connected stars](connected-stars-for-large-return-kernels.md).
Retain disjoint circuit histories. The current columns can be
scaled and added in the field, with the original coordinates kept
for the proof. Count all links of their histories toward mass.

Install the seeds. Read the forward witnesses in chronological
order, which can be implemented without giving that order.
A forward witness uses a bounded number of histories and discards
a largest of them. The entire participating mass summed over
such steps is therefore linear. The flow of each such witness
balances every still missing site except the two target sites,
whose net inflows are nonzero and opposite. Indeed earlier reverse
steps cleared their rows on all surviving columns. Other active
rows vanish by the forward equation. Join the witness ports at
each missing site locally and follow the crossings of installed
pairs. The two target sites must lie in the same component, since
inflow sums to zero on each component. Give a simple path in this
component as literal instructions at one target, including the
choice of local port or installed crossing. A missing required
crossing makes the instruction wait. Extra installations do not
disable local instructions. This proves a linear record bound
and successful reconstruction by repeated scans.

For reverse steps use the connected-star decoder on just these
batches, all other registrations now installed. In the calculation
of histories a forward or seed deletion merely retires a column.
It does not divide a surviving history. At a reverse step of row
degree one retire its column. At degree two merge the two columns
after choosing their nonzero coefficients to clear the row.
Use the smaller child for the witness. For a free inverse block
of $s\le5$ rows, the degree-five column retires. The other columns
either all retire or their one-dimensional kernel combines them
with all coefficients nonzero. In the latter case omit a largest
child of that combination from the witness basis. Any column
with zero restriction to a batch remains a separate group.

All remaining reverse witnesses use whole groups at earlier reverse
steps or avoid them. Thus the connected-star hypotheses hold, with
bounded batch sizes and a largest input omitted from each retained
group. The resulting overhead is linear, regardless of the field
or magnitudes of the coefficients.

[Checks of the exceptional and restart cases](verify_protected_signed_pivots.py)
· [Signed linear operations](verify_low_column_propagation.py)
· [Star decoder](verify_connected_stars.py)
