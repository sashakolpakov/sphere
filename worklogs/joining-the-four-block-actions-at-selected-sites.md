# Joining four-block actions at selected sites

Use the [two-square action](two-squares-on-four-blocks-in-the-flag-mother.md)
of the flag mother with rightmost-first permutations. There is a
family with $12s$ sheets and cycle rank $q=2s$ for every $s\ge1$.
Thus the [free group automorphisms](a-free-group-automorphism-from-the-four-block-action.md)
can pass the normal-generation test in arbitrarily large rank.
The construction retains at least $\operatorname{Cat}_{s-1}$
distinct triples with prescribed names.

## The joining identity

On disjoint sets take permutations $a,P,D,T$ satisfying
$$
               P a^2=(Da)^2 T,\qquad P\le D\le T ,
$$
with one $T$ cycle per set. Put $c=Da$, $L=D^{-1}T$.
Choose a tree on the sets and for each edge a pair of sites
in its two sets. Use each site at most once. Require at least
one end of each pair to be fixed by $a$. For each nonfixed
selected site $i$, require that $a i$ belongs to its $L$ cycle
and that no other selected site lies on that cycle.

Write $\sigma$ for the product of the swaps at the edges,
$\tau=a\sigma a^{-1}$. Take
$$
   a'=a\sigma,\qquad T'=T\sigma,\qquad
   P'=P\tau,\qquad D'=D\tau .
$$
Then $D'a'=c$ and $P'(a')^2=P a^2\sigma=c^2T'$.
The changes on $T,P,D$ are all joins of previously distinct
cycles along the tree. Thus $T'$ is full. The difference
$(P')^{-1}D'$ is conjugate to $P^{-1}D$. Also
$$
                   (D')^{-1}T'=\tau L\sigma
$$
has the same cycle count as $L$. Indeed it is conjugate to
$L\sigma\tau$. Each pair of fixed sites cancels in $\sigma\tau$.
A nonfixed $i$ paired to a fixed $j$ contributes
$(i,j)(a i,j)$. Apply the right swap to join the two current
cycles, then the left one to split the result. This works
successively because the cycle of each later nonfixed end has
not been touched, by the isolation requirement.

These lengths prove $P'\le D'\le T'$. As
$q=|D|+|P^{-1}D|-(d-1)$ on a set of $d$ sites with full $T$,
the new cycle rank equals the sum of the old ranks.

Keep one unselected fixed point as the pin. The products at all
other sites, indexed in the **old** names, are now
$$
              x_{\sigma i}\,x_{a i}=x_{T i}\,x_{c T i}.         \tag{1}
$$
This follows by taking the row at $\sigma i$ in the new test.
Thus only the first letter of a product changes.

## Two six-sheet actions

Take $T=(0\,1\,2\,3\,4\,5)$ on each set. Arrays below are image lists.
$$
\begin{array}{c|ccc|c}
      & a & P & D & q\\ \hline
 S &(0,2,5,1,4,3)&(0,4,2,3,1,5)&(5,3,2,4,1,0)&0\\
 R &(0,5,4,1,2,3)&(1,0,5,4,3,2)&(1,2,3,4,5,0)&2
\end{array}
$$
Direct multiplication gives the equation and prefixes.
For $S$ the $L$ cycles are $(0,4),(1,2),(3),(5)$.
Use one root $S$ with site 0 pinned and just one child at 4.
Each subsequent $S$ receives its parent at 1 and has ordered
children at 4 and 0. Each $R$ is a leaf receiving its parent at 0.
These choices meet the joining hypotheses.

Denote the six letters on a set by $A,B,C,D_*,E,F$ in site
order. In each nonroot set assume the letter at the parent's
end of the incoming pair is already one. At an $R$ leaf
the rows of (1) read
$$
 A=B A,\quad B F=C F,\quad C E=D_* C,\quad
 D_* B=E D_*,\quad E C=F E,\quad F D_*=A B.
$$
The first two kill $B,C$. The third gives $E=D_*$ and the
fourth kills $E$. The last two kill $F,A$.

At a nonroot $S$ let $U,V$ be the letters at the child ends
opposite 0 and 4 respectively. Its six equations are
$$
 U A=B C,\quad C=C A,\quad C F=D_*^2,\quad
 D_* B=E B,\quad V E=F E,\quad F D_*=A F.
$$
The second kills $A$. The last then kills $D_*$, and the fourth
kills $E$. Both outgoing sites are therefore trivial, so induction
on subtree size gives all child letters trivial. Now $V=1$
kills $F$, then $C=1$ and $U=1$ gives $B=1$.
At the root replace the first row by $A=1$ and the second by
$B C=C A$. The same argument works with only the child at 4.
Thus the proof holds in every group, without a rank assumption.

## Reading the ordered tree

With $s$ leaves, there are $s-1$ nonroot $S$ sets and one root,
hence $12s$ sheets. All joins preserve $c=D'a'$. The cycle lengths
of $c$ are 5 and 1 on $S$, and 2 and 4 on $R$. Read the full $T'$
from the pin. The root visits $0,1,2,3,4$, then the entire child
and then 5. On entry to any child the next site is either 2 of an
$S$, of $c$-cycle length 5, or 1 of an $R$, of length 2. A leaf
visits $1,2,3,4,5,0$. The nonroot $S$ order is
$$
        2,3,4,\quad\text{first child},\quad
        5,0,\quad\text{second child},\quad 1 .
$$
Indeed $T\sigma$ crosses each join on the step leaving the site
at its end, resuming after it upon return. This reads the entire
ordered tree without any auxiliary names. There are exactly
$\operatorname{Cat}_{s-1}$ such trees. This particular stock is
exponential even though the cycle rank grows linearly.

[Checks](verify_square_joins.py) verify the numerical joins,
the ordered words, the group eliminations and tree recovery.
