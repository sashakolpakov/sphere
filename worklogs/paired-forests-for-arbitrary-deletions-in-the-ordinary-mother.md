# Paired forests after arbitrary deletions in the ordinary mother

Use the [ordinary list](one-ordinary-permutation-and-cyclic-products-in-the-mother.md),
with fixed cyclic numbering $t$, and write $H=tp$. Reveal $H$ on an
arbitrary specified set, leaving $r$ rows unknown. In the coefficient
Schreier graph, each revealed value supplies the following two arrows,
in the notation of the [run calculation](erasing-the-order-of-runs-in-the-ordinary-cubic-list.md).
$$
            A_i:t i\longrightarrow H i,\qquad
            B_i:t^{-1}i\longrightarrow t^{-1}H i.                 \tag{1}
$$
Write $b$ for the number of connected components of these revealed
arrows on all sites, including isolated sites.

**Completion bound.** When $r>0$ and a completion exists,
$b\le r$. The number of completions is at most
$$
                       C^r\left\lfloor\frac{b-1}{2}\right\rfloor !. \tag{2}
$$
This holds with just binary triviality and the cycle equality.
More precisely, in each completed graph contract the revealed
components and choose **any inclusion-maximal** collection of missing
rows whose pairs of edges together form a forest. Loops and
two-edge circuits are forbidden. Among completions admitting such a
maximal collection of at most $j$ rows, the bound improves to
$C^r j!$, including $j=0$. The cost is in missing rows even when
the revealed part is large and has labelled sites.

## An integral circuit

Write $P_g f(i)=f(gi)$ and use head minus tail for incidence columns.
Let $M$ have columns the incidence of $A_i$ minus the incidence
of $B_i$ on the full graph. Then
$$
 M^\top=(I+P_t-P_H)(P_{t^{-1}}-I).
$$
Indeed the row on $f$ reads $f(Hi)-f(ti)-f(t^{-1}Hi)+f(t^{-1}i)$.
The first factor is the exponent matrix after cyclic reindexing,
up to sign. The second has kernel the constants and image the
vectors summing to zero over the integers, by cyclic summation.
The first factor preserves the sum, is invertible over the binary
field on a binary pass, and is unimodular for an actual pass.

Thus $M$ and its transpose have both kernels spanned by the all-ones
vector over the binary field. Every deletion of one row and one
column gives a nonsingular minor. For actual passes every such
minor has absolute determinant one, since the transpose induces an
integral isomorphism from potentials modulo constants to vectors
summing to zero. Deleting one input and one output just chooses a
zero reference and drops a redundant coordinate.

For $r>0$ the revealed columns are a proper subset, hence
independent. They lie in the incidence space of the revealed graph,
so $n-r\le n-b$. More generally after **any** contraction into $a$
classes the projected columns span the entire binary even-sum space
of dimension $a-1$, by projecting the original span.

## A reconstruction in two rounds

After the initial contraction let the chosen maximal forest contain
$j'$ pairs. Specify their row set and their target set among the $r$
missing rows and $r$ unused targets. This costs at most $4^r$
choices. Give the bijection at cost $j'!$. Insert the two arrows of
each such row. Their known graph now has $a=b-2j'$ components.

In this quotient every remaining pair has a loop or is parallel
between two distinct vertices. Otherwise the pair would enlarge
the forest. Parallel pairs contribute zero to the projected column
over the binary field, even if their orientations differ. Two loops
also contribute zero. Consequently the edges **opposite a loop**
span the even-sum space on the $a$ components. In particular they
connect all these components.

It remains to see why these connecting edges cost only exponentially
many choices. At each site use the cyclic order of slots
$A$ out, $A$ in, $B$ out, $B$ in. This is a plane rotation for
the completed graph by the cycle equality, as in the run calculation.
For each component of the known graph choose a deterministic
spanning tree. Mark the slots of **all** missing edges internal
to this component. There are at most $4r$ slots to mark in total.
Contract the chosen tree and keep just the marked pairs on its
single cyclic order. They are noncrossing, since the tree and these
pairs were a connected subgraph of a plane rotation. Hence they
can be given with at most $2^{4r}$ choices over all components,
using parentheses from a deterministic origin in each. This works
with isolated sites as well.

An internal arrow of either kind determines the entire row by
(1), including the other arrow. Inserting these rows therefore
connects the graph, by the projected rank. Contract a deterministic
spanning tree of this connected graph and give all remaining
missing edges by parentheses once more. The slot counts again
cost $O(r)$ bits. This proves (2) since $2j'\le b-1$.

[Checks of the cofactors, partial graphs and two rounds of
reconstruction](verify_paired_forest_mother.py)
