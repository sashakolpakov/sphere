# Erasing common returns by the remaining flow rank

In the [two actions on the same return](aligning-two-actions-on-the-same-return-in-the-cubic-mother.md)
fix $Y,Z$ on one set of $n$ names and $J_0,V$ on another. Use
rightmost-first composition. An alignment is a bijection $p$ with
$$
 pW=V^{-1}p,\quad W=Y^{-1}Z,\quad J=p^{-1}J_0p,\quad K=ZJ .
$$
Assume $Y,J_0$ are involutions, $\langle W,J\rangle$ is transitive
and
$$
 K^2=YKZ,\qquad (T_K x)_i=x_i+x_{Ki}+x_{Zi}
     \quad\text{is invertible over }\mathbb F_2 .
$$
The latter holds on a full pass. Put $A=Z^{-1}YZ$, so $Z=WA$,
$JZJ=AJZ$ and $WJK=KZ$.

Fix $p$ outside any union $U$ of $W$ cycles. The following
conditional count uses a graph on the $Z$ cycles. Internal edges
of $A$ and $J$ in $U$ are allowed. No length bound is needed
until the last section.

## The six crossings

Starting at $i$ in the first action, alternate a crossing with a
fixed step in this order, read from left to right.
$$
\begin{array}{c|cccccc}
\text{crossing}&p&p^{-1}&p&p^{-1}&p&p^{-1}\\
\text{next step}&J_0&Z&J_0&A&J_0&Z^{-1}
\end{array}
$$
The first-action ends of the crossings are
$$
               i,\ j,\ Zj,\ JZj,\ JZi,\ Zi,\qquad j=Ji .        \tag{1}
$$
Indeed $AJZj=JZi$, and the walk ends at $i$. Treat every position
as a separate occurrence even for loops, repeated names and
parallel steps. Starting at any one position gives the same
closed-walk identity in cyclic order, since each prefix is
bijective on the corresponding set of names.

Installing one crossing installs the entire $W$ cycle by
$pW=V^{-1}p$. Whenever just one crossing of a walk is missing,
start immediately after that crossing and follow the rest of the
walk. Its endpoints give the missing pair. This can be done by
scanning every starting name and every cyclic position, skipping
attempts requiring an unavailable crossing. No list of the actual
rows is needed. Iterate to exhaustion and let $L$ be the union
of the remaining uninstalled cycles.

Make a graph $B$ on the cycles in $L$. For each row with exactly
two occurrences in $L$, join the cycles of the two occurrences.
If they are distinct, installing either one leaves exactly one
missing crossing in that row and recovers the other. If they
coincide the edge is a loop, giving no transfer. Include isolated
vertices. One supplied crossing per component therefore finishes
recovery by the same scans.

## Counting the needed components

Form a multigraph $H$ on **all** $Z$ cycles. For each transposition
$i\leftrightarrow j$ of $J$ keep one edge between the $Z$ cycles of
$i,j$ if (1) visits $L$ at least three times. The rows for $i,j$
have the same multiset of occurrences. A sharper version keeps
the edge only if some component of $B$ occurs oddly often.
Count loops and parallel edges separately. Write
$$
        \beta(H)=|E(H)|-|V(H)|+\#\operatorname{components}(H).
$$

**Bound.** If $b$ bounds $\beta(H)$ throughout a family with
the prescribed outside alignment, its size is at most
$$
                   2^{O(n)} (b+\mathbf 1_{U=\Omega})! ,
$$
where $\Omega$ is the first name set. Thus $b=O(n/\log(2n))$
suffices for an exponential conditional count.

Choose a binary function $h$ constant on each component of $B$
and zero off $L$. Put $x_i=h_i+h_{Ji}$. Its kernel as a map
of $h$ consists only of constants by transitivity of $W,J$,
so is zero if there is an outside name. The entry $(T_K x)_i$
is the sum of $h$ at the six occurrences in (1). It vanishes
on omitted rows, since no row has just one remaining occurrence
and the two-occurrence rows cancel. It agrees at $i,j$ and is
zero when $Ji=i$.

The values on the retained edges are a binary flow. In fact
$x_{Ki}=h_{Ki}+h_{KZi}$ by $WJK=KZ$, so the sum of $T_Kx$
on any $Z$ cycle is zero. A loop contributes twice. The flow
space has dimension $\beta(H)$ by eliminating a spanning forest.
Invertibility now bounds the component count of $B$ by
$\beta(H)+\mathbf 1_{U=\Omega}$. Mark a set of seed names and
its image by two bitmaps and send their bijection. This proves
the bound without encoding $B,H$ or a recovery order.

## The alternating part for $Z$ cycles of lengths two and three

Retain just the edges of $H$ on which membership in $L$ alternates
around (1). Choose $i\in L$ on each such pair and orient the
edge from the $Z$ cycle of $i$ to that of $j=Ji$. We have
$Zi,j,JZj\notin L$ and $Zj=Ki,JZi\in L$. Thus the tail uses
a transition out of $L$ and the head a transition into $L$.
Each $Z$ cycle has at most one of each. The resulting graph
consists of directed paths and cycles, allowing a one-edge loop
and a two-edge cycle.

For consecutive oriented edges with chosen names $i,i'$, the
next exit after $j\to Zj$ has source $i'=Ki$ or $i'=ZKi$.
In the latter case both internal incidences
$$
       Ki\ \longleftrightarrow\ A Ki=W^{-1}i',
       \qquad K^2i\ \longleftrightarrow\ J K^2i=W^{-1}K i'
$$
lie in $L$. Indeed $K^2i=WJZi\in L$, and $Ki'\in L$ by the
next edge. Distinct such steps use distinct first names in
each display. Therefore if $a$ edges of $H$ are nonalternating,
and $k_L$ counts complete $K$ cycles in $L$, then
$$
      \beta(H)\le a+k_L+\min\{|L\cap AL|,|L\cap JL|\}.
$$
Each alternating cycle using only the first kind of step is
a whole $K$ cycle. Every other one uses at least one of the
displayed steps, and restoring each nonalternating edge adds
at most one to the flow rank. For [independent cycles](cubes-and-binary-rank-on-independent-return-cycles.md)
the cube argument gives a further saving. In general, separate
forests inside $U$ do not give a sublinear bound on their numbers
of internal incidences by this estimate alone.

## An unconditional use of the conditional count

For each solution one may choose the erased set $U$ separately.
For a fixed choice of the two action types, denote by $r_\ell$
the number of cycles of length $\ell$ *outside* $U$. The following
bound counts the whole family of alignments,
$$
          2^{O(n)}\max_p\min_U
                 \left((\beta(H)+\mathbf 1_{U=\Omega})!
                          \prod_\ell r_\ell!\right).
$$
Indeed mark the retained lists on both sides and record their
bijections within lengths and their cyclic offsets. The offsets
cost at most $2^n$ choices. The erased part now requires the
component seeds described above. Recording the sets of seed
ends, too, still uses only linearly many bits. With these bitmaps
the decoder knows all permutation sizes. This also allows a
further minimum with the other erasure bounds whenever their
hypotheses hold and the family used by a decoder is specified
by its outside data. A uniform linear bound on the logarithm
of the displayed minimum would suffice for the exponential
bound in the universal action.

[Recovery checks with independently renamed actions](verify_common_return_erasure.py)
