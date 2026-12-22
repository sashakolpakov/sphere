# Primitive tree actions and a four-block lift

Use rightmost-first permutation products in
$\Gamma=\langle x,y,t\mid x^3=y^3=t^2=1\rangle$.
There are two different assertions about systems of blocks.

* In the [tree test](one-bijection-in-the-cubic-involution-mother.md),
  already the fixed subgroup $\Delta=\langle x,y\rangle$ acts
  primitively, for **every** tree, before choosing the involution.
* The entire growth problem also occurs over the fixed four-point
  quotient $(x,y,t)=((0\,3\,2),(0\,1\,2),(0\,3))$.
  One can fix every transport except the involution within block
  1. Allowing the transport between blocks 0 and 3 to vary gives
  an exact product of Catalan numbers per successful inner action.

## A bridge test before choosing the involution

Let $X,R$ be the tree action of $y,x$ on $3n+1$ sites.
Suppose there is a proper nontrivial block system. As in the
[block projection](block-masses-in-the-cubic-involution-mother.md#projecting-the-action),
the common block size is $1\bmod 3$ and at least four. Both
$\bar X,\bar R$ have a single fixed block. These blocks are
different by transitivity.

Make the bipartite graph of the quotient. Vertices are cycles of
$\bar X$ and $\bar R$, and each block gives one edge joining its
two cycles. This is a connected multigraph, with two leaves and
all remaining vertices trivalent. **Every bridge separates the
two leaves.** Indeed on a side containing neither leaf, all the
original degrees are three. The difference of their sums across
the two shores must be $\pm1$, by cancelling internal edges and
counting the cut edge. This is impossible modulo three.

Let $B$ be the fixed block of $\bar X$. Take any binary circulation
on this graph, assigning a bit $z_C$ to each block-edge with even
sum at every vertex. Pull the bits back to the sites. These bits
sum to zero on each cycle of $X,R$, since on a fixed block the bit
is zero. By [the list equalities (5)](one-bijection-in-the-cubic-involution-mother.md#why-the-fixed-subgroup-is-transitive)
each site has the same bit as its $P$ successor.

There is a full $X$ triple $(s_e,a_e,b_e)$ within $B$. But
$R s_e=P a_e$ and $R^2 s_e=P b_e$. Consequently
$$
                 z_{\bar R B}=z_{\bar R^2 B}=z_B=0
$$
on **every** circulation. All three edges incident at the $\bar R$
vertex through $B$ must be bridges, since any nonbridge belongs
to a cycle. Deleting that vertex would leave three separate
branches, at least one without a leaf. This contradicts the
bridge test.

Thus the fixed action is primitive. The
[majority and index restrictions](block-masses-in-the-cubic-involution-mother.md)
apply to a larger family with a selected transversal, in which
the real lists need not give a tree.

## The primitive image is nonaffine for $n>1$

Here are two short permutation checks. In the tree construction
$R X$ is fixed-point-free and $R X^{-1}$ has one fixed site per
nonroot leaf. To see the first, a fixed $s_e$ would
require $P b_e=a_e$, and a fixed $b_e$ would require $P a_e=b_e$,
both impossible. A fixed $a_e$
would require $R b_e=a_e$, thus $b_e=P a_f$ and $a_e=P b_f$,
giving reversed parallel edges. The singleton $o$ cannot be
fixed by $R$. For the second check, $X i=R i$ at $s_e$ requires
$P a_e=a_e$, and at $b_e$ requires $P b_e=b_e$. At $a_e$ it
would require $a_e=P a_f$ and $b_e=P b_f$, forcing $e=f$ and
both ends singleton, impossible with the root symbol.
Finally $Xo\ne Ro$.

Suppose the action is affine on some vector space over a prime
field, with linear parts $x_0,r_0$. Both matrices satisfy
$T^2+T+1=0$ since each affine permutation has exactly one fixed
point and cube one. As $RX$ has no fixed point, $r_0 x_0-1$
is singular. Hence there is a nonzero subspace
$W=\ker(r_0-x_0^{-1})$. For $v\in W$,
$r_0 x_0^{-1}v=r_0^2v=-v-r_0v=x_0^{-2}v$. Thus $W$ is invariant
under both linear parts. Its cosets form blocks, so $W$ is
the whole space. Now $R X^{-1}$ has linear part $x_0$, hence
exactly one fixed site and order three.

The tree must therefore be a path with the root at one end.
Recall the bipartite forest for $P,X P X^{-1}$ from the tree
test. Its component sizes in edges are the cycle lengths of
$R X^{-1}$. If both edges enter an internal vertex, its second
copy has just two incident leaf edges, giving a two-cycle.
If both leave, use its first copy. For a coherently directed
path of length at least two the component of $o$ has four
edges. In the outward direction these are $o,a_1,b_1,a_2$
with edges numbered from the root. Inward they are
$o,s_1,b_1,s_2$. This excludes order three.

## The same count in four blocks

Now use the balanced five-return test **without imposing a
selected transversal on the larger action**. Take $d=3n+1$
and fix transitive $\rho,\tau$ on $d$ indices of type $3^n1$ with
$c(\rho\tau^{-1})=n+1$. Use four blocks $S,A,B,O$, numbered
$0,1,2,3$. The $S$ here is a block name. Write
$$
\begin{array}{c|cc}
  &\text{triples between blocks}&\text{action on the remaining block}\\
 y\mapsto X &(S_i\, A_i\, B_i)&O_i\mapsto O_{\rho i}\\
 x\mapsto R &(S_i\, O_i\, B_i)&A_i\mapsto A_{\tau i}.
\end{array}
$$
The involution $t\mapsto L$ exchanges $S_i,O_{\pi i}$, fixes every
$B_i$, and acts by $U$ of type $2^n1^{n+1}$ on $A$.
Here $\pi$ is an arbitrary permutation of the $d$ indices.

These are actions on $4d=3h+1$ sites with $h=4n+1$. The
fixed pair $X,R$ is transitive since it includes all changes of
block at a common index and both index moves. Its common
centralizer fixes the singleton of $X$, hence is trivial. Each
cubic generator has one fixed site and $h$ triples, and $L$ has
$h$ transpositions. The product $R X^{-1}$ fixes every $S_i$
and has first return $\tau\rho^{-1}$ on $A$ through $O,B$.
It has $d+n+1=h+1$ cycles.

Give one letter per $L$ cycle and impose positive products on
all cubic cycles. With lower-case letters for their values,
$$
                  s_i a_i b_i=s_i o_i b_i=1 .
$$
Hence $a_i=o_i$, $s_i=a_{\pi i}$ and
$b_i=(a_{\pi i}a_i)^{-1}$. The remaining group is exactly the
positive group of $\rho,\tau$ with one letter per $U$ cycle.
In particular it is independent of $\pi$. When this group is
trivial the switched pairs at **both** sizes are transitive by
the row-dependence argument of the tree test. At the smaller
size the argument uses only $c(U)=2n+1$ and the positive words.

For the other product $L R L X^{-1}$, the moves are
$$
  S_i\to O_{\pi i},\quad O_i\to S_{\pi^{-2}\rho^{-1}i},
  \qquad A_i\to B_{\pi i},\quad B_i\to A_{U\tau U i}.
$$
Thus the required $h+1$ cycles are equivalent to
$$
             |\rho\pi|+|U\tau U\pi|=2n,                           \tag{1}
$$
where $|g|=d-c(g)$ is transposition length. Put
$Q=\rho U\tau^{-1}U$. At a group pass, transitivity of
$\rho,U\tau U$ gives $c(Q)\le n+1$, or $|Q|\ge2n$. The left side
of (1) is at least $|Q|$ and equals it precisely when
$\rho\pi$ is a prefix of $Q$ in transposition length. Thus
$$
 \boxed{\quad c(Q)=n+1,\qquad
             \pi=\rho^{-1}Z,\qquad |Z|+|Z^{-1}Q|=|Q|.\quad}      \tag{2}
$$
The first equality is the inner switched cycle test. Prefixes
are independent noncrossing partitions in the separate cycles
of $Q$, in their cyclic order. Indeed cutting down from $Q$ by
successive splits gives exactly those partitions. Equivalently
one can cut off successive interval blocks of each noncrossing
partition. The number of choices for $\pi$ is therefore
$$
            \prod_{D\text{ cycle of }Q}\operatorname{Cat}_{|D|}.
$$

In particular $\pi=\rho^{-1}$ always works at an inner pass.
Let $J_n$ be the maximum number of passing $U$ at this fixed
transport, over the prescribed $\rho,\tau$. By the
[five-return bound](five-returns-for-directed-walks-in-the-free-mother.md)
and the trivial centralizer, with $D_n$ from the tree test,
$$
              D_n\le J_n\le96 S_{16d}.
$$
In fact the inner test itself gives $J_n\le96 S_{4d}$.
Thus the unrestricted upper bound would follow from exponential
control of this imprimitive family, and an unbounded rate here
would transfer to the unrestricted lower bound. Freeing $\pi$
alone costs at most $4^d$.

## Asking for a selected transversal on the lift

There is also an exact test if we want the extra condition of
the [block-count calculation](block-masses-in-the-cubic-involution-mother.md).
Suppose the inner action passes. It must have a selected
transversal $J$ for the lift to have one. Indeed no $B_i$ may
be selected since $L$ fixes it. The two triples at $S_i$ then
require the selections at $A_i$ and $O_i$ to be identical and
opposite to the selection at $S_i$. Thus the common index set
$J$ on $A,O$ must be a transversal for $\rho,\tau,U$.
The exchanges between $S,O$ give exactly $\pi J=J$. These
conditions are sufficient too.

For given $J$, at least one transport in (2) qualifies if and
only if every cycle $D$ of $Q$ satisfies
$$
                         |J\cap D|=|\rho J\cap D| .
$$
Indeed we need a prefix $Z$ sending $J$ onto $\rho J$.
The counts are necessary since it preserves the cycles of $Q$.
For sufficiency fix the intersection and everything outside
the union. In each cycle the two remaining differences have
equal sizes. Pair adjacent opposite types in their restricted
cyclic order and continue after removal. This gives noncrossing
transpositions and hence the required prefix.

[Checks of primitive actions, the four-block count and the transversal test](verify_primitive_tree_lift.py).
