# Iterating signed tree paths in the four-block mother

Use $\Pi=C_2*\mathbb Z*C_2$ and the [four-block quotient](a-universal-four-block-quotient-with-one-full-return.md).
Here is an equivalent count in which the only unknown is a signed
permutation on $k$ objects. The group test uses an endomorphism
of a free group. In particular it can certify cancellation across
arbitrarily long paths.

## The data to fix

Use $4k$ darts with a permutation $X$ whose $k+1$ cycles have
length at most four. Vertices mean these cycles. Take a matching
$Q$ on $2k$ of the darts forming a spanning tree $T$ on the vertices.
It fixes all other darts. Run products from left to right.
In the full cycle $QX$ take a noncrossing matching $C$ of the
other $2k$ darts, fixing the tree darts. Its edges on the vertices
may include loops, multiple edges and nested pairs. Unlike the
[consecutive pairs](tree-path-equations-at-one-full-private-first-return.md),
the ends of a pair need not be consecutive among the other darts.

For a bijection of tree edges to $C$ edges with an independent
choice of the end correspondence on each edge, let $P$ interchange
corresponding darts. Thus $PQP=C$. Require the numerical test
$$
                         c(PX)=k+1 .                               \tag{1}
$$
For an oriented tree edge $e:v\to w$ denote the corresponding
oriented edge of $C$ by $a_e\to b_e$. On the free group with
basis the $k$ oriented tree edges form the endomorphism
$$
                    \Phi(e)=[a_e,b_e]_T,                            \tag{2}
$$
where brackets denote the signed path in the tree, using inverses
for backwards steps. Require
$$
             D(\Phi)=\langle e\ (e\in T)\mid e=\Phi(e)\rangle=1.    \tag{3}
$$

Let $N_k$ be the maximum number of the $2^k k!$ signed permutations
satisfying (1) and (3) for one fixed named $X,Q,C$. For $k\ge1$,
$$
              N_k\le 768k S_{32k},\qquad
              M_{k+1}\le \exp(O(k)) N_k ,                           \tag{4}
$$
where $M_r$ is the [unrestricted matching count](two-free-involutions-and-one-shift-in-the-mother.md).
Consequently an unbounded $\log N_k/k$ is both sufficient and
necessary for the growth question. In particular no division by
$k!$ is due.

To prove (4) introduce a potential $g_v$ per vertex with the
root potential one. The tree substitution $e=g_v^{-1}g_w$ is an
invertible change of free basis. On an edge the two equalities
$$
       g_v g_{a_e}^{-1}=g_w g_{b_e}^{-1},\qquad
       g_v^{-1}g_w=g_{a_e}^{-1}g_{b_e}
$$
are equivalent. These are exactly the four-block test and (3),
respectively. A pass forces $(P,X)$ connected, since distinct
constant values on distinct components would solve all equations.
Now (1) makes this pair plane. The tree gives $c(Q)+c(X)=4k+1$
and the noncrossing pairs give $c(CQX)=k+1$.
The general lift there on $4k$ fibre letters therefore applies.
It gives at most four projections per fine action and 48 readings
per unmarked output. For fixed $X,Q,C$, an isomorphism is determined
by one dart image since it commutes with the full cycle $QX$.
This proves the first inequality.

For the other direction start with a triple counted by $L_{k+1}$
in that proof. Delete the four darts used by neither $Q$ nor $PQP$,
which form two $P$ pairs. Every vertex has a tree dart so the number
of vertices stays unchanged. Read $X$ by first return and restrict
the matchings. This deletes two edges in the plane pair $(P,X)$.
The presentation is unchanged since neither edge was used.
Consequently the pair stays connected and plane. The tree contour
on the remaining darts is unchanged up to suppression, so the
remaining pairs are still noncrossing. Reversing the deletion
costs at most $3(4k+4)^4$ choices, by specifying insertion positions
successively and a pairing of the four new darts.

The fixed data have exponential anonymous inventory. Record a rooted
ordered tree with the additional dart positions in its corners,
then a noncrossing pairing in contour order. There are only $O(k)$
bits for these records. Apply $M_{k+1}\le4(k+1)L_{k+1}$ to finish (4).

## Reduction to the image and the power test

For any homomorphisms $A:F\to G$ and $B:G\to F$, using function
composition here, one has
$$
                       D(B\circ A)\simeq D(A\circ B).
$$
Define $D$ on an arbitrary group by quotienting by the normal
closure of $h^{-1}\Phi(h)$ for all $h$. Relations on a generating
set suffice. The maps $A,B$ induce inverse homomorphisms because
their composites act as the identity on the two quotients.

Choose a spanning forest $J$ of the graph of $C$, with the same
vertex set. Let $A$ send a tree edge to the $J$ path between
its paired ends, and let $B$ send a $J$ edge to the $T$ path
between its ends. Then $B\circ A=\Phi$ and $D(\Phi)$ has the
smaller presentation $D(A\circ B)$ on
$$
                 \rho=k+1-\#\text{components}(C)
$$
letters. This is the exact rank of the first image. In fact $A$
is onto since each forest edge occurs, and $B$ is injective since
$J$ extends to a spanning tree and the path changes between two
spanning trees are inverse free basis changes. The generators of
the reduced presentation correspond to actual paired edges.

More generally put $F_j=\Phi^j(F_0)$ for the original free group
$F_0$. By applying this observation to the inclusion of $F_j$ and
the map onto it, (3) is equivalent to $D(\Phi|_{F_j})=1$ for
every $j$. If $F_j=1$ this proves the pass. If $F_j$ is cyclic,
(3) holds exactly when $\det(I-\Phi_{\rm ab})=\pm1$ on the
original free abelian group. Indeed the quotient is then cyclic
and the determinant condition makes its abelianization zero.
A cyclic image means that all iterated words are powers of one
word. Small rank after abelianization alone does not imply this.

The first image must still be large for the proposed lower bound.
Even varying the fixed data, there are at most
$\exp(O(k))(k+1)^{2\rho}$ anonymous passes of given first rank.
Record $(P,X)$ as a connected plane pair and mark the $C$ darts.
The graph of $C$ with the inherited rotations is plane because
the union with the tree is plane. Its positive-degree vertices
incident to nonloop edges number at most $2\rho$. Record the
components containing those vertices as anonymous rooted plane
maps with loops included, then specify which $X$ vertex receives
each vertex. The cyclic phases cost $O(k)$ bits in total since
each degree is at most four. All other $C$ darts pair locally.
This recovers $C$, hence $Q=PCP$. The same bound up to a factor
$4k$ holds on fixed named data. Thus a saving from iterates would
need $\rho\log(k+1)/k$ unbounded at the first step.

## Testing the second power without writing the paths

Use independent free letters $z_v$ at the vertices. Compute a word
$W_v$ at each vertex by starting the root at the empty word and
setting
$$
                      W_w=W_v z_{a_e}^{-1}z_{b_e}
$$
along each outward tree edge. The injection sending an edge $vw$
to $z_v^{-1}z_w$ sends $\Phi^2(e)$ to $W_{a_e}^{-1}W_{b_e}$.
It is injective because setting the root letter to one gives
the earlier basis change. Thus $\Phi^2$ is trivial exactly when
every $C$ pair has equal words at its ends. A stack of reduced
words with equal prefixes shared needs only two pushes or pops
per tree edge. Store the identifier of a nonempty word by its
prefix identifier and last signed letter, reusing existing
identifiers. A balanced search tree gives $O(k\log(k+1))$ time
and $O(k)$ space even when (2) would expand to quadratic length.

[Checks of the two presentations, the power test and the lift](verify_four_block_tree_paths.py)
