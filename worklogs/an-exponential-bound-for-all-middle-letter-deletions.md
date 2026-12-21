# An exponential bound for all middle-letter deletions

Use the [middle-letter deletion in the free mother](deleting-middle-letters-in-the-five-turn-mother.md).
For every $n$ the number of simultaneous conjugacy classes
$(\pi,\sigma,D)$ satisfying the two coefficient requirements and
having **full binary rank** is at most $C^n$ for an absolute
constant $C$. This includes all orders of $\pi$ and arbitrary
numbers and placements of fixed sites in the five-turn construction.
In particular it counts every pass of the full label test there.

We prove a stronger result directly on the permutations. Put
$E=[n]\setminus D$ and
$$
 \mu=\sigma^{-1}\pi,\quad
 \alpha=\pi\sigma,\quad
 \gamma=\pi\mu,\quad
 J=\pi^3,\qquad \pi\alpha\pi^{-1}=J\gamma^{-1}.
$$
Permutations compose rightmost first. Write $c$ for cycle count,
$o$ for joint orbit count and $|\rho|=n-c(\rho)$ for transposition
length. Let $v_i,u_i,w_i$ be three copies of the sites, $t_i=u_{\sigma i}$,
and put
$$
 Wv_i=w_{\mu i},\quad Ww_i=v_{\pi i},\quad Wt_i=t_{\alpha i},
 \qquad
 Q=\left(\prod_{i\in E}(v_i\ w_i\ t_i)\right)W .
$$
It suffices to assume the following.
* $\langle\pi,\sigma\rangle$ acts transitively.
* $c(W)+c(Q)\ge 2n+2$.
* The $n$ equations over $\mathbf F_2$
$$
                   x_i+x_{\pi i}+[\,\mu i\in D\,]x_{\mu i}=0         \tag{1}
$$
have only the zero solution.

The original coefficient transitivity implies the first condition,
since no move can leave the three copies of a joint orbit.
In fact the second inequality must be equality.

## Closing the partial permutation

Keep just the arrows of $\sigma$ out of $D$. This preserves (1).
It also fixes $Q$. To see this put
$C_B=\prod_{i\in B}(v_i\ w_i\ t_i)$. Then
$Q=C_D^{-1} Q_{\rm all}$, where $Q_{\rm all}=C_{[n]}W$ acts by
$$
         v_i\mapsto u_{\pi i},\qquad u_i\mapsto v_{\pi i},
         \qquad w_i\mapsto w_{\pi i}.
$$

In the partial $\alpha$ close each directed path separately,
including isolated vertices, giving $\alpha_0$. It has at most
one $E$ site per cycle. Write $\sigma_0=\pi^{-1}\alpha_0$ and
use subscript zero for the resulting data. Each of the $b$ joint
orbits of $\pi,\sigma_0$ is a union of $\gamma_0$ and $\alpha_0$
cycles. We have
$$
               c(W_0)\ge c(W)+2(b-1).                            \tag{2}
$$
Indeed $c(W)=c(\alpha)+c(\gamma)$ by first return. For a permutation
$\tau$ supported on $E$ we have
$$
 \alpha=\alpha_0\tau,\qquad
 \gamma=\pi\tau^{-1}\pi^{-1}\gamma_0 .
$$
Every shortest factorization of $\tau$ joins distinct cycles at
each step when applied to $\alpha_0$, since its marked sites
are in distinct cycles. Thus $c(\alpha)=c(\alpha_0)-|\tau|$.
On the $\gamma_0$ side at least $b-1$ steps must join, since the
transpositions have to connect the original $b$ orbits. More
explicitly, a step joining two previously disconnected groups
of orbits joins distinct current cycles. This proves (2).

Starting at $W_0$, first transpose $v_i,w_i$ on the left for each
$i\in E$, and let $\nu$ count the joins. Next transpose
$v_i,u_{\sigma_0 i}$ on the left for the same indices.
These last $|E|$ steps are all joins since the $t$ sites used
are in distinct, previously untouched $\alpha_0$ cycles. The two
sets of steps give $Q$. Thus $c(Q)=c(W_0)-2\nu$, and
$$
                c(W_0)\ge n+b+\nu.                               \tag{3}
$$

## Ranks on the cycles of the cube

Let $p=c(\pi)$ and $k=c(J)$. Join the sites along $J$ and along
$i\longleftrightarrow\pi i$ for $i\in E$. Call the resulting
components cells, and write their number as $p+h$. A cycle of
$\pi$ has either one cell or, if its length is a multiple of
three, up to three cells from its three residue classes.
Put $s=o(J,\gamma_0)$.

**Rank inequality.** We have
$$
                          h\le k-s.                              \tag{4}
$$
Indeed take the matrix $L$ in (1) for the closed data. Form
$L_*$ by replacing $x_{\mu_0 i}$ in the retained term by
$x_{\pi^2 i}$ with retention tested at the new site. In columns,
$$
 \begin{aligned}
 (L_*)_j&=e_j+e_{\pi^{-1}j}+[j\in D]e_{\pi^{-2}j},\\
 (L-L_*)_j&=[j\in D](e_{\gamma_0^{-1}\pi j}-e_{\pi^{-2}j}).
 \end{aligned}
$$
There are at least $h$ independent vectors in the left kernel of
$L_*$ constant along $J$. A cycle with three cells has no $E$
sites, so all three-periodic vectors with one period summing to zero
give two dimensions. On a cycle with two cells, number the residues
so that $E$ occurs only in residue zero. The periodic list $(1,0,1)$
works, giving one dimension. These vectors on different cycles have
disjoint supports.

Because $L$ is nonsingular their images under left multiplication
against $L-L_*$ retain all $h$ dimensions. But on the $k$-dimensional
space of $J$-constant vectors this map vanishes on the $s$-dimensional
space of joint constants for $J,\gamma_0$. Indeed
$\pi^{-2}j$ and $\gamma_0^{-1}\pi j$ are joined by one $J$ step
and one inverse $\gamma_0$ step. This proves (4).

## Equality throughout

Enlarge the cells by joining along $\gamma_0$ as well, obtaining
$P$ parts. The incidence graph with the $p$ cycles of $\pi$ on
one side, the $P$ parts on the other, and one edge per cell,
has $b$ components. Hence $P\le h+b$.

Also $\nu\ge s-P$. In the first transpositions in (3), the site
$w_i$ immediately precedes $v_{\pi i}$ under $W_0$. Thus the
transpositions connect the $s$ joint orbits of $J,\gamma_0$
precisely into the $P$ parts. At least $s-P$ steps join distinct
cycles as in (2). Finally
$$
         c(W_0)=c(\gamma_0)+c(J\gamma_0^{-1})\le n+2s-k
$$
by the permutation rotation inequality. For clarity, in each
joint orbit concatenate shortest transposition words for
$J,\gamma_0^{-1},(J\gamma_0^{-1})^{-1}$. The product is one, so
there are equally many joins and splits, and an orbit of size
$l$ needs at least $l-1$ joins.

Combining with (3) gives
$$
       n+b+s-P \le n+b+\nu \le c(W_0)\le n+2s-k .
$$
It follows that
$$
                   h\le k-s\le P-b\le h .
$$
We have equality throughout, including in (2) and in the original
cycle test. In particular

* $J,\gamma_0^{-1}$ have the rotation equality on every joint orbit,
* exactly $s-P$ of the transpositions $(v_i\ w_i)$ are joins,
* the incidence graph of the $\pi$ cycles and the parts is a forest,
* restoring $\tau$ on the $\gamma_0$ side uses exactly $b-1$ joins.

## Reconstructing the action up to renaming

We describe a recursive record costing $O(n)$ bits. At all levels
components are sent without names and in traversal order. A rooted
ordered tree costs only parentheses. If its incident places are
distinguished in a local record, mark the parent place and order
children by the local order of the marked places. A representative
and a local order can always be chosen deterministically for a
finite anonymous record. This charges only bounded marks per place,
even with many isomorphic components. The sizes at each level
can be given in unary.

First record the connected rotation pairs $J,\gamma_0^{-1}$.
For the exponential count, take a rooted spanning tree in the
bipartite incidence graph of the cycles, and give its ordered
tree with the remaining ends marked in the vertex orders. On
contracting the tree there is a single vertex. All remaining
ends pair noncrossingly in its cyclic order, since every pair
must split a circuit to attain the rotation equality. Thus the
pairing costs only parentheses. Retain both types of vertex.

Next recover all arrows $i\longmapsto\pi i$ for $i\in E$. From
each $\gamma_0$ cycle form the corresponding $W_0$ cycle on the
$v,w$ sites with an anonymous $w$ just before each $v$. Mark the
$v$ and $w$ sites used in the first transpositions of (3).
They pair one $v$ with one $w$, and the $v$ just after the latter
in the original order gives the desired $\pi i$.

Choose a spanning tree of these pairs between the joint orbits
inside each part. Encode the tree and its places as above. Apply
its transpositions first. They are joins, and the total join
count is independent of order since the transpositions are disjoint.
All remaining pairs therefore split and are noncrossing on the
resulting cycles. Encode them by parentheses. This recovers each
part and its cells, since $J$ is already known.

Use the incidence forest to assemble parts into the $b$ orbits.
At a part the incident places are exactly its cells. At a $\pi$
vertex there are at most three such places. Together they contain
either one or three $J$ cycles. Record the induced permutation
on these cycles and one cyclic offset for each of them. These
determine $\pi$ since it commutes with $J$. The offsets cost at
most $\sum_{C\in\operatorname{Cyc}(J)}\log_2(2|C|)$ bits. This
recovers $\pi,\gamma_0,E$, hence $\sigma_0$.

Finally put $\lambda=\pi\tau^{-1}\pi^{-1}$. Write each nontrivial
cycle of $\lambda$ as a product of transpositions of consecutive
elements along a directed list of its sites, dropping the closing
edge. Select a subset of these edges giving a spanning tree on
the $b$ orbits. The selected edges are disjoint directed paths
on individual sites. Record the tree by marking the incoming
and outgoing places used at each site in its orbit. This also
records the direction of each edge. Their product $\eta$ in the
order inherited from the lists is known, since disjoint paths
commute and each path is read in its directed order.

Move the selected factors to the right, keeping them unchanged
by conjugating the other transpositions as necessary. Thus
$\lambda=\xi\eta$ with $|\xi|+|\eta|=|\lambda|$. Acting on
$\gamma_0$, all selected steps join, so the remaining steps
must all split. For a known permutation $H=\eta\gamma_0$ this
means
$$
                     |\xi|+|\xi H|=|H|.
$$
Hence $\xi^{-1}$ is a shortest prefix of $H$. On each cycle
of $H$ its cycles are a noncrossing partition in the given order,
by reversing a sequence of splits into cyclic intervals. The
Catalan bound gives at most $4^n$ choices. This recovers
$\tau$, then $\alpha,\sigma$. All four levels cost linearly
many bits in total, proving the exponential bound.

[Direct comparison with the five-turn words and the component
identities](verify_quintic_drop.py).
