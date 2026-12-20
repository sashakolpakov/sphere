# Interlacement and signed interval assignments in the Klein mother

Use the [fixed path and the depth-two interval list](depth-two-intervals-on-a-fixed-path-in-the-klein-mother.md).
Here is the **exact number** of compatible conjugators on
every fixed assignment. It only uses equality and inequality
constraints on bits.

Keep the names of the spacers and of each pair of positions.
For a pair $s<t$, keep which steps get the product
$d_s\cdots d_{t-1}$ and which get its inverse, forgetting
which identical copy went where. Keep the order of the two
free ends at the deletion. Write $f$ for this data. Give a
spacer no sign. Use the directed graph with arrows named by
their arrival slots. At a step $k$ getting the product in
orientation $(s,t)$ the two arrows are
$$
                         s\to k,\quad t\to k+1
$$
with names $R_k,L_{k+1}$. At an empty step use the spacer
as both sources. Include the two free ends. Let $u$ exchange
the two arrivals at each position. Work on connected assignments,
since every choice for the same $f$ has the same orbits under
$u,\sigma$.

Choose any bijection of copies, hence any reference
$\sigma_0$ compatible with $f$. Its value on an arrival gives
the next arrow taken from that vertex. Take **any** directed
Euler tour $E$ and use the same letter for its permutation on
the $2m$ arrows. It exists by connectedness and balance.
Write
$$
            E=\sigma_0 u_T,\qquad
            u_T=\prod_{i\in T}(L_i\,R_i)
$$
for the subset of positions where the two transitions differ.
Form a graph on the $m$ positions, giving its vertices bits
$x_i$ with these conditions, where $t_i$ denotes membership in $T$.

1. If the visits to $i,j$ alternate in $E$, require $x_i+x_j=1$.
2. On each undeleted pair $s,t$ require $x_s+x_t=t_s+t_t$.
3. At both ends $i$ of the pair with a deleted copy, fix $x_i=t_i$.

No extra equations are needed at spacers. Addition is in
$\mathbb F_2$. Inconsistent constraints give zero conjugators.
Otherwise let $k(f)$ count the components in rules 1 and 2
containing no fixed bit. Then there are exactly
$$
                              2^{k(f)}                            \tag{1}
$$
compatible conjugators satisfying the required cycle count.
Read each as $\sigma=E u_{\{i:x_i=1\}}$.


Indeed changing a transition at a vertex exchanges the
two outputs there. An exchange is free at a spacer, forced to
be simultaneous at the two ends of an undeleted pair and
forbidden at the deletion. Thus the last two rules are exact.
For $J=\{i:x_i=1\}$,
$$
             c(\sigma)=c(Eu_J),\qquad
             c(u\sigma)=c(Eu_{J^c}).
$$
The second identity uses conjugation by $u$. Starting with
one cycle, a transposition can add at most one cycle. The sum
is $m+2$ precisely when each sublist achieves the maximum.
Two alternating pairs in the same sublist would permit doing
them first, splitting once and joining once. Conversely in
the absence of alternation, splitting at the first pair
keeps every remaining pair in one of the two new cycles,
and induction gives the maximum. This proves rule 1.
Each component has one free bit unless pinned, proving (1).

## The group on the surviving intervals

Give a symbol $b_{s,t}$ to each pair of positions $s<t$,
including the pair at the deletion. Set $w_k$ equal to the
signed symbol assigned to step $k$, and to one at a spacer
assignment. The exact group has just the relations
$$
              b_{s,t}=w_s w_{s+1}\cdots w_{t-1}.                  \tag{2}
$$
Indeed define each $b_{s,t}=d_s\cdots d_{t-1}$ first and
then eliminate all $d_k=w_k$. In (2) a one-step interior
pair points to another pair with a sign, or to one. A directed
cycle of such interior assignments makes a sum of distinct
rows zero over $\mathbb F_2$, precluding triviality since (2)
is square. Otherwise follow the arrows, multiplying signs.
Eliminate the interior letters in reverse dependency order.
Only one letter per run remains. In each run use its original
steps in order with those signed substitutions and free reduction.

For example a sufficient condition on $f$ is that there be
no interior circuit and that all these substituted words
freely reduce to the empty word. More generally let $\Psi$
be the endomorphism of the free group on runs defined by the
substituted words. If some iterate of $\Psi$ is trivial,
then the group is trivial, since every element equals all its
iterates in the quotient.

Let $D_m$ be the maximum over masks and deletions of the number
of connected assignments satisfying the bit test and giving the
trivial group in (2). For the conjugator maximum $B_m$ of the
linked reduction we now have
$$
            D_m\le B_m\le 2^m D_m,\qquad
            D_m\le 288m\,S_{12m}.
$$
In fact for a fixed mask and deletion the exact count is the sum
of (1) over those assignments. This removes all constraints on
orders of the slots from the search except the bit test. No
enumeration of choices of bits is needed.

[Comparison with direct cycle counts and the original group on path differences](verify_interval_interlacement.py)
