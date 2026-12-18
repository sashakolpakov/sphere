# Triangular orbits of the second cubic transport

In the [two-transport specialization](two-cubic-transports-over-the-same-split-coefficients.md) use right actions with
$$
     s^2=1,\qquad s U s=U^{-1},\qquad U^3=B^3=C^3=1,\qquad C=U^{-1}B.
$$
With $s,B$ fixed, the second transport is determined by $U$. A necessary test in the flag mother is the following relative rigidity. Give the arrows of $U$ labels in an arbitrary group, with $s,B$ pure, meaning every arrow has identity label. Require all the displayed equations to hold with labels. Rigidity means only the trivial labelling is possible in every group. This note gives an exact criterion for **this relative test**. The full registration also has the other labels, numerical coefficients and second return of the two-transport calculation.

Call the orbits of $\langle U,B\rangle$ components. In each let $(f_U,f_B,f_C)$ count the respective fixed sites. Then relative rigidity is equivalent to all three conditions below.

1. Every component has type $(1,1,1)$ or $(3,0,0)$.
2. Draw a graph on the components with one edge per transposition of $s$ on the fixed sites of $U$, counting loops. The graph is a forest with at most one $(1,1,1)$ vertex per tree.
3. Give each $B$-cycle a free letter $v$, setting one letter per component equal to 1. Write $v_i$ for the letter at site $i$. Require
$$
                 v_{is}v_i^{-1}\quad\text{constant on each }U\text{-triple}.     \tag{1}
$$
   This presentation must give the trivial group.

There is one equation in (1) for a triple inverted by $s$, since one of its sites is fixed by $s$. There are two for each pair of triples interchanged by $s$, since applying $s$ inverts each displayed expression. The number of equations is the number $a_U$ of genuine $U$-triples. The number of letters after normalization is also $a_U$. Indeed in type $(1,1,1)$ on $3k+1$ sites both local contributions are $k$, and in type $(3,0,0)$ on $3k$ sites both are $k-1$.

## Fixed sites and a forest over the field of three elements

On a component of size $n$, the transitive cycle inequality is
$$
                 c(U)+c(B)+c(C)\le n+2 .
$$
One elementary proof writes $U,C,B^{-1}$ in order as shortest transposition products. The whole word is the identity and its edges connect the sites. At least $n-1$ steps join two components of the graph of edges seen so far, hence merge permutation cycles. The same number of splitting steps is needed. This proves the inequality. Since $3c(U)=n+2f_U$ and analogously for the other two, the sum of the three fixed counts is at most three. They are congruent modulo three, leaving only $(0,0,0),(1,1,1)$ and the three orders of $(3,0,0)$.

Let $a_C$ count the genuine $C$-triples. Use additive labels $\lambda_i$ over $\mathbb F_3$. The first label conditions are
$$
    \lambda_i+\lambda_{iU}+\lambda_{iU^2}=0,\qquad
    \lambda_{is}=-\lambda_{iU^{-1}} .
$$
A triple reversed by $s$ contributes one parameter, and a pair of interchanged triples contributes two. On the fixed sites of $U$ there is one parameter for each of the $p$ transpositions of $s$ there. Thus the dimension before imposing $C^3=1$ is $a_U+p$.

The $C$-label at $i$ is $-\lambda_{iU^{-1}}$. There are $a_C$ triple equations. On each component with $f_C=0$ replace one such equation by the sum over the component. There is at least one triple there. The sum now involves only the $p$ parameters on fixed sites of $U$. Each transposition contributes opposite signs at its two endpoints.

Write $d_0$ for the number of components with $f_C=0$. Injectivity requires
$$
                    a_U+p\le a_C-d_0+p .
$$
On each component the contribution to $a_C-d_0-a_U$ is $(f_U-f_C)/3-[f_C=0]$. Every value is nonpositive. Only the two asserted types give equality. Moreover the $d_0$ sum rows must have full rank $p$ on the transposition parameters. Their matrix is the signed incidence matrix of the graph in condition 2 with all rows of type $(1,1,1)$ deleted. A circuit gives a dependence, as does a path between two deleted vertices. In a forest with at most one deleted vertex per tree, leaf elimination proves independence.

## Recovering exact labels from potentials

Allow any group now. Use a letter $x_i$ on the arrow of $U$ at $i$. Write $[i]$ for the $B$-cycle of $i$. Make a directed graph with vertices the $B$-cycles and an edge $i$ from $[i]$ to $[iU]$. The words read along $U$-cycles use $x_i$ in the forward direction. The words along $C$-cycles use $x_{jU^{-1}}^{-1}$ at $j$ in the reverse direction, because $jC=jU^{-1}B$. Both lists are closed walks, one use per edge in each direction. For a cycle of length one the corresponding walk is a single loop. Its label is only known so far to have cube 1.

On each of the two permitted types the following holds. If every walk but possibly one has product 1, then **all** edge labels have the form
$$
                     x_i=v_i^{-1}v_{iU}.                             \tag{2}
$$
To prove it take a spanning tree of the graph on $B$-cycles. It is connected by transitivity of $\langle U,B\rangle$. Assign $v$ at its vertices by (2) along the tree, starting with 1 at a root, and change labels to $v_i x_i v_{iU}^{-1}$. The walk products just conjugate and the tree edges now have trivial labels.

Construct a second graph on the walks, joining the two walks using each edge. Before deleting the chosen tree edges this graph is connected, since on edge indices the two cyclic orders are $U$ and $B U^{-1}$. It remains connected after those deletions. Otherwise sum the signed edge counts of all walks on one side of a separation. This gives a nonzero integral circulation in the first graph supported on the tree, impossible at a leaf. Equality in the cycle inequality gives exactly $c(U)+c(C)-1$ surviving edges. Thus the second graph after deletions is a tree. Root it at the exceptional walk or any walk if none is exceptional. At a leaf, the walk equation kills its sole remaining edge. Iterating proves (2), including triviality of the exceptional product.

A fixed site of both $U$ and $s$ has label equal to its inverse, hence trivial by the cube equation. A transposition of $s$ on fixed sites of $U$ gives inverse labels. Root each tree in condition 2 at its type $(1,1,1)$ vertex if present. At a nonroot leaf of type $(3,0,0)$ all walks except possibly the one singleton for its parent edge now have product 1. Apply (2) to kill that label, hence the label at the other endpoint as well. Iterate. At the root every $U$ singleton is now trivial and at most one $C$ singleton remains, so (2) also applies there.

Finally $x_{is}=x_{iU^{-1}}^{-1}$ with (2) is exactly (1). Conversely potentials satisfying (1) give valid labels by (2) since all the walks telescope. The normalizations are unique by connectivity. This proves the equivalence over arbitrary groups.

## Where multiple choices can survive

A triple inverted by $s$ gives one edge of equality between two $B$-vertices in the same component. **All these edges form a forest** on any rigid action. In fact the number of equations after normalization equals the number of letters. A circuit of equality edges gives a dependence even over $\mathbb F_2$, which would leave a nonzero solution.

Write $e$ for the number of exchanged pairs of triples. At fixed $s,B$ the number of rigid choices of $U$ on $m$ sites with this $e$ is at most
$$
                            C_0^m (2e-1)!!
$$
for an absolute $C_0$. In particular a superexponential stock in this specialization needs an unbounded ratio of $e$ to $m/\log(2m)$.

Here is a code. First give each component as an abstract pair of permutations $(U,B)$ with no names on the sites. In either permitted type there are only exponentially many such descriptions in its size. For detail, use the two rotations $U,C$ on opposite ends of one edge per site. Their product is $B$ and equality in the cycle inequality gives a connected genus-zero rotation system. Mark a spanning tree with a root corner. Encode its rooted plane tree, the two vertex colours and the positions of the other half-edges in the contour gaps. The remaining pairing in contour order is noncrossing. Indeed after tree contraction a one-vertex rotation with $k$ loops has $k+1$ return cycles. Each new chord must split a return cycle in any chosen insertion order, which fails for the second of two interleaved chords. Thus balanced brackets suffice. Ordering components and writing their sizes as a composition also costs only exponentially many choices.
Mark which triples are inverted and which are exchanged. On each inverted triple name the fixed site. Pair the other $2e$ triples in $(2e-1)!!$ ways and give one of three reversed correspondences for each pair. This specifies all $s$-arrows on sites moved by $U$.

It remains to place these abstract data on the named $B$ and $s$. In the graph using the $B$-arrows and the just specified $s$-arrows, every component of $\langle B,U\rangle$ is contained in a connected part. Indeed give each connected part a separate potential. On each $U$-triple the increments in (1) are then trivial. Normalizing by left multiplication within each $\langle B,U\rangle$ component preserves the equality of increments, since all three targets of $s$ are in the same component. Rigidity forces the potential to be constant within each component.

Specify on the named sites the mask of sites moved by $U$. This gives the same graph with the fixed $B,s$ and the omitted $s$-arrows removed. Supply the abstract components grouped by connected part in order of the least named site of each part. One root per part matched to that least site now determines all names by following the given arrows. The product of the orders of the parts is at most $2^m$. This proves the bound, using the convention $(-1)!!=1$ for $e=0$.

In fact replace $e$ in the double factorial by **the cycle rank $r$ of the graph of exchanged pairs**. Its vertices are the $\langle U,B\rangle$ components and each exchanged pair gives one edge, possibly a loop. Choose a rooted spanning forest. At each component mark the parent triple, if any, and the child triples among the exchanged ones. List children in the local order from the abstract description. Write the component descriptions in preorder, with the roots in the same least-site order as before. This specifies the entire forest pairing at exponential cost, including the phases. Only $2r$ triples are left to pair. The connected parts used to recover the names are exactly the trees of the spanning forest, since every component lies in one part and the specified $s$-arrows are precisely what can join distinct components.

Thus even arbitrarily many exchanged pairs between different components allow only exponentially many choices if their graph has $r=O(m/\log(2m))$. The unresolved registrations in this specialization must use many independent circuits.

[Checks of the component types, forest and potential ranks](verify_triangular_orbits.py)
