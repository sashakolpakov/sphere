# A cubic commutator suffices in the two-generator mother

Use right actions and words in traversal order. Take
$$
       \Lambda=\langle p,t \mid f^3=1\rangle,\qquad
                        f=p^{-1}tpt^{-1}.
$$
On the right cosets of an index-$m$ subgroup $H$, write $P,T,F$ for
the three permutations. Require the following conditions.

* $c(P)=c(T)=r$ and $F$ has exactly $r-1$ triples. Every other
  coset is fixed by $F$.
* The based first returns of $p,t,f$ at all cosets normally generate
  $H$.
* Every $T$ cycle has length at most $126$. All but at most four
  $P$ cycles have length at most $12$.

Write $D_m$ for the number of **conjugacy classes** of these subgroups.
For absolute constants $C,K$,
$$
           D_m\le 96 S_{4m},\qquad
           S_N\le C^N\max_{m\le K N} D_m.                         \tag{1}
$$
Thus the superexponential lower bound is equivalent to unbounded
$\log(1+D_m)/m$. The same equivalence holds for the exponential
upper bounds. The orders of $F$ and $T$ in the mother can both
be bounded in advance by adding $t^{\operatorname{lcm}(1,\ldots,126)}=1$.
This extra relation is already a consequence of the first returns
in every stabilizer under consideration.

## Which group the returns present

For permutations $p,t$ on $n$ names write $W(t;p)$ for the group
with one letter per $p$ cycle and one positive cyclic word per
$t$ cycle in traversal order. Under the first condition above,
normal generation is equivalent to $W(T;P)=1$ for transitive inputs.

In fact one may first work in the free mother. Every conjugate
of $f^3$ is already a power of a based first return. The pure
$p$ returns allow all $p$ arrows to be labelled by the identity
after a change of coordinates. We use the
[commutator calculation](individual-cycle-thinning-in-the-commutator-mother.md#the-return-words).
Here are the connectivity details needed for this application.
Use the split graph on vertices $O_C,I_C$ for $P$ cycles $C$,
one edge $i$ from $O_{[i]}$ to $I_{[iT]}$ and one extra edge from
$I_C$ to $O_C$ per $C$. Contracting the extra edges gives the
graph after the $p$ contractions. The mixed returns use only
the first set of edges. If their split graph has $o$ components,
the mixed rows have at least $o$ dependencies since in each component they use each
ordinary edge once in each direction in total. The contracted graph
has cycle rank $m-r+1$. All the rows combined have rank at most
$$
                r+c(F)-o=m-r+2-o .
$$
Normal generation therefore forces $o=1$.

Conversely at $W(T;P)=1$ give the components arbitrary integer
values and label each extra edge by the difference of its endpoint
values. The positive words vanish by telescoping. Thus the extra
edges also stay in components, which gives $o=1$ by transitivity.
With $o=1$ the $c(F)=m-2r+2$ mixed returns kill the entire path
group of the split graph by the two-tree argument of the cited
calculation. The extra edges are now free generators and the
pure $t$ returns are exactly $W(T;P)$.

Connectivity of the split graph says that $P,T^{-1}PT$ are
transitive together, and $2r+c(F)=m+2$ is their plane equality.
Take a [common full upper cycle](two-noncrossing-orders-and-a-conjugator-in-the-free-mother.md#what-the-two-orders-give-for-free).
In the [five-return count](five-returns-for-directed-walks-in-the-free-mother.md#one-negative-edge)
use this cycle as $C$, with $M=P,J=T$ as successor maps. The
conjugate in that note uses function composition, so it is exactly
$T^{-1}PT$ in right actions. The directed quotient gives $W(T;P)$
again. Forgetting $C$ recovers the original simultaneous class.
This proves the first inequality of (1).

## Four intermediate copies

Use the [universal two-registration construction](two-registrations-for-the-unrestricted-mother.md#uniform-cycle-lengths).
On $n\ge5$ names its permutations $p,t,b,s$ (there $P,\Pi,B,S$)
satisfy
$$
 \begin{gathered}
 c(p)=c(t)=q,\quad W(t;p)=1,\quad z=pb\text{ full},\quad |b|=q-1,\\
 p^{-1}tpt^{-1}=b c,\qquad c=s b^{-1}s^{-1},\qquad |b c|=2q-2,
 \end{gathered}                                                   \tag{2}
$$
where length is transposition length. The last equality also follows
from the [incidence rank bound](an-exact-commutator-test-for-positive-returns-in-the-nielsen-mother.md#an-incidence-rank-bound-purely-from-permutation-matrices)
and the triangle inequality. Cycle lengths for $p,t,b$ are bounded
by $12,18,3$. In the universal direction $p,t$ alone recover the
earlier input with subset marks, as shown in the five-slot lift.
We use $b,s$ to construct the action and need no record of them
in the inverse.

Use slots $(i,j)$ in rows $j=0,\ldots,4$, with $i$ one of the
$n$ names. Temporarily use $P=p$ in row zero and $P=z$ in the
four other rows. Set
$$
            (i,j)T=(i,j+1)\quad(j<4),\qquad (i,4)T=(it,0).
$$
Then $F=P^{-1}TPT^{-1}$ acts by $b$ in row zero, by $c$ in row
four, and by identity in rows one through three. Indeed the
outer actions are $p^{-1}z$ and $z^{-1}tpt^{-1}$.

Choose $h_1$ fixed by $b$ and $h_4$ fixed by $c$. They exist
since each support size is at most $2|b|=|b c|\le n-1$.
Choose $h_2$ adjacent to $h_1$ on $z$, and $h_3$ adjacent to
$h_4$ but different from $h_2$. For $1\le j\le4$ insert a fresh $T$ singleton $e_j$
immediately before $(h_j,j)$ in its $P$ cycle. This kills the
four new generators, so the old words are unchanged upon
elimination. Exactly three formerly fixed slots, counting the
fresh singleton, now form an $F$ cycle for each insertion,
$$
                   ((h_j,j), (h_j,j-1), e_j).
$$
This follows by applying the four arrows defining $F$. The
four triples are disjoint since consecutive $h$'s differ.
We now have $5n+4$ slots and both cycle counts are $q+4$.
The only unwanted $F$ cycles are the transpositions in $b,c$,
in equal numbers $a$.

## Selecting the arrows

Remove the two columns $h_1,h_2$ from the $z$ order in row one.
The remaining $n-2$ sites form a directed path of $P$ arrows,
all fixed by $F$. Do the same in row three removing $h_3,h_4$.
For each transposition in row zero choose a member whose column
is available on the row-one path. This is possible because
$h_1$ is fixed. Select the vertical $T$ arrow from that member
to the path. Likewise select one vertical arrow from the
row-three path to each transposition in row four.

If $a$ is odd, list the $a$ vertical ends on each path in
path order, numbering from one. Choose a column $w$ outside
$h_1,\ldots,h_4$ which is not an **even-numbered** end on
either path. At most $a-1$ further columns are excluded. This
works since $a\le(n-1)/2$ and $n\ge5$ (at $n=5$ odd $a$ is one).
Also select the two vertical $T$ arrows through column $w$ from
row one to row three. The middle slot is fixed.
On either path the set of vertices incident to an odd number
of selected vertical arrows now has even size. Take these vertices
in path order and pair consecutive members of the list. Select
all horizontal $P$ arrows in the intervening subpaths.

Thus on each unwanted transposition the total number of selected
ends is one. Every other touched slot is fixed by $F$ and has
exactly two selected ends. Indeed a path vertex with two vertical
ends can occur only at $w$ when $a$ is odd. In this case it was an odd-numbered end,
so the number of odd vertices preceding it is even. No selected
subpath traverses it.addressed below.

## Replacing each selected arrow

Use the two [elementary insertions](four-registrations-for-the-unrestricted-mother.md#realizing-the-intervals).
For clarity their effects are as follows.

* For a horizontal $u\to uP$, adjoin a fresh $P$ pair $(x,y)$.
  Insert $x$ after $u$ in $T$ and fix $y$ by $T$. Extending the
  old $F$ by fixed points, the new commutator is
  $(uP\,\,y) F (u\,\,x)$. Thus the two ends each receive one
  new slot in their respective $F$ cycles. The new letter dies
  by its singleton word.
* For a vertical $vT^{-1}\to v$, insert $x$ just before $v$ in
  $P$, fix $y$ by $P$ and adjoin $(x,y)$ to $T$. The new $F$
  inserts $x$ after $v$ and $y$ before $vT^{-1}$. This is also
  the first formula applied with the roles $T^{-1},P^{-1}$
  and the inverse commutator. The new letter occurs only in
  the doublet and is eliminated as the inverse of the letter at $v$.

Work downwards from row four to row one, doing the selected
horizontal arrows in each row before the vertical arrows **entering**
that row. A horizontal insertion changes the $T$ arrow leaving its
site, whose turn for vertical processing has passed. A vertical
insertion changes the $P$ arrow entering its target, after that
row's horizontal processing. Thus each step finds the required
original arrow intact. In particular the eliminations apply over
arbitrary groups by undoing the insertions in reverse.

Both operations increase both cycle counts by one and increase
$|F|$ by two. All changes lengthen existing cycles by the number
of selected ends, so the final $F$ has only fixed points and
triples. Its length is $2(r-1)$ as required. The actions stay
transitive since the old action is recovered by first returns
and every new slot connects to it.

There are at most $2(n-3)$ horizontal and $2a+2\le n+1$
vertical insertions. The final degree is at most $11n$. The
original $P$ cycles in row zero are untouched and only the
four $z$ cycles can become long. Each old $t$ visit accounts
for five slots and at most two horizontal insertions in its
$T$ word, proving the bound $7\cdot18=126$. Finally a single
subset specifying the original row zero recovers both $p,t$ by
first returns. Its $2^m$ cost, the earlier subset marks and the
linear range of sizes are absorbed into $C^N$ in (1).

[Checks of the commutator, both parity cases, word elimination
and first returns](verify_cubic_commutator_padding.py).
