# Two known forests for the three-block action

In the [three-block comparison](three-equal-cycle-types-in-the-imprimitive-mother.md)
use the version with a forest and the common projected list. Write
$R_0=1,R_1=A,R_2=B$ and $P_j=Q R_j$ on $\Omega$ of size $d=7k+1$.
Fix the coefficients. Supply the following masks, at cost $C^d$.

* $E,O$ are the two classes of the forest, with every external
  occurrence (singleton or triangle) on $E$.
* $L_j$ gives the external sites in list $j$. Mark the singleton
  in each list.

Every $y\in O$ has a transposition in each of the three lists.
Thus $|O|=2k$, $|E|=5k+1$. Put $T_j=E\setminus L_j$.
In particular $Q$ exchanges $T_0$ and $O$ involutively.

## Recovering two copies before matching them

The two graphs below are **known on named sites**. The sides
are indicated by the order of the two sets. Each row specifies
one edge of colour $j$ for each vertex on the second side.
$$
\begin{array}{c|cc|c}
 &\text{first}&\text{second}&\text{edge}\\\hline
 F & E & T_0 & (R_j^{-1}t,t) \quad (t\in T_0)\\
 G & \Omega\setminus T_0 & O & (R_j y,y) \quad (y\in O).
\end{array}
$$
Take disjoint copies of the sides, even where their names overlap.
In $F$ the vertex $t$ stands for $Qt$. Indeed $P_j^{-1}Qt=R_j^{-1}t$
is its neighbour. In $G$ the first vertex $z$ stands for $Qz$.
Both graphs copy the entire forest including isolated vertices.
The identification from $F$ to $G$ is
$$
                e\longmapsto Q^{-1}e,\qquad t\longmapsto Qt.       \tag{1}
$$
It preserves the sides and the colours. Conversely (1) specifies
$Q$ everywhere, since $Q:O\to T_0$ is the inverse of $Q:T_0\to O$.
Any image of one vertex determines the images in its component,
by following the colours.

A component with $u$ vertices on the second side has $2u+1$
on the first side, by counting edges. There are exactly $u+1$
external occurrences in each list on this component. Call
this number its degree in the projected list.

## What must be matched

Registering a component means giving its image and the image of
one of its vertices. This reveals the inverse arrows
$$
                    P_j^{-1}e=R_j^{-1}Q^{-1}e
$$
for all its first-side vertices, in all three lists. If two
inverse arrows of a triangle are known, they are consecutive in
some order and force the third, registering that entire component.
The marked singletons also register their components. All operations
can be done without knowing the projected words beforehand.

**Only degrees at least three need be supplied.** After registering
them, close under these operations. Suppose $r>0$ components are
still unknown. In a common projected exponent matrix restrict to
their $r$ rows. These rows are independent over $\mathbb F_2$ by
the quotient condition. There are at most $2r$ occurrences. A
column with just one occurrence registers its component by the
preceding rule. Thus each occupied column contains at least two,
and there must be at least $r$ occupied columns by rank. Equality
forces two occurrences in every occupied column, contradicting
independence by summing the $r$ rows. This proof counts multiplicities
even when a letter occurs twice in a triangle.

For each isomorphism type $T$ of a component with sides and colours,
let $n_T$ be its multiplicity and $u_T$ its second-side size.
The number of $Q$ for the given masks is at most
$$
                 2^d\prod_{T:\,u_T\ge2} n_T! .                    \tag{2}
$$
Indeed the internal choices of root images cost at most the
product of component sizes. The factorials can further be
replaced by $\prod_T s_T!$ at cost $4^d$ if some choice of
$s_T$ initial matches of each type suffices for closure. Mark
the two sets of components and specify the bijections by type.
This argument applies solution by solution, with the same
upper bound if the product is bounded uniformly. The decoder
does not need the order of forced matches.

Consequently only **repeated** coloured trees of projected degree
at least three can contribute superlinear log count. For instance
one has an exponential bound whenever
$\sum_{u_T\ge2} n_T\log n_T=O(k)$, with any multiplicities in
the first two degrees. The same criterion using $s_T$ works.
The hypotheses are sufficient. The comparison does not give
this entropy estimate for every action.

[Checks of both forests and matching recovery](verify_two_known_forests.py)
