# A full numerical cycle and two noncrossing orders for the positive words

Use rightmost-first products. On an even number $d$ of names let
$D=(1\,2\,\cdots\,d)$. Choose four partial matchings
$h_0,h_1,p_0,p_1$, treated as permutations fixing unused names.
Each of $h=h_0h_1$ and $p=p_0p_1$ is a perfect matching made of
two disjoint parts. Ask that for each $j=0,1$
$$
          |p_j h_j D|=d-1-|p_j|-|h_j|,                           \tag{1}
$$
where length counts transpositions. Thus one can start from $D$
and apply all edges of $h_j$, then all of $p_j$, with every step a
split. In particular, at fixed $j$ no two edges with distinct ends
interlace in $D$. Shared ends have the order specified by (1).

For these fixed data count permutations $A$ such that

* $A p_j A^{-1}=h_j$ for $j=0,1$,
* $A$ and $B_0=A D^{-1}$ have all cycles of length at most six,
* with one generator per pair of $h$, the positive words around
  all cycles of $A,B_0$ present the trivial group. Each word
  reads the generator of each successive name in forward order.

Let $J_d^{\rm full}$ be the maximum over the fixed data, zero at
odd sizes. Then for absolute constants
$$
  S_N\le C^N\max_{d\le1536N}(1+J_d^{\rm full}),\qquad
  J_d^{\rm full}\le 1152\,d\,S_{48d}.                              \tag{2}
$$
The full cycle uses an alignment of the two lists depending on
the conjugator. The proof retains the entire positive quotient.

## The fixed matching test in both directions

Use the [one-conjugator criterion](one-conjugator-and-two-positive-words-in-the-commuting-mother.md).
For a perfect matching $h$ write
$$
       p=A^{-1}h A,\qquad K=B^{-1}A,\qquad L=p h K .
$$
The required permutation conditions are transitivity of $h,p,K$
and
$$
                       c(K)+c(L)=d+2.                            \tag{3}
$$
In the count before aligning the lists we may start with $A,B$
of cycle lengths at most three. Indeed apply the
[uniform four-cycle comparison](uniform-four-cycles-in-the-positive-return-mother.md)
and [read the two blocks](free-mother-actions-with-one-list-of-positive-returns.md#doubling-a-conjugator).
For $n$ sites this gives $d=n/2$ names, $h$ a perfect matching
because all $U$ cycles have length four, and $A,B$ are the
restrictions of the second generator. The ordered blocks and
the triple up to names recover the original action. For the
reverse inequality from triples to spheres there is no length
restriction by (2) in the latter reference.

Given data satisfying (1) with the stated conjugation write
$F=h_0$, $P=p_0$ and undo the alignment by taking $B=F B_0 F$.
It has the same positive words as $B_0$ since $F$ preserves every
pair of $h$. Now
$$
        D=F K P,\qquad P K P=P F D,\qquad P L P=p_1 h_1 D.          \tag{4}
$$
Indeed $A P=F A$ and $P$ commutes with $p$, while $F$ commutes
with $h$. The two split counts give (3). Any orbit of $h,p,K$
is preserved by the submatchings $F,P$ and hence by $D$.
So the required transitivity holds. For fixed matching data
distinct $A$ give different named triples. Any renaming between
two such triples centralizes $h,p,K$ since $K=F D P$ is fixed.
There are at most $d$ of these by transitivity. This proves the
second inequality of (2).

## A spanning tree using whole pairs of edges

Start from (3) before aligning. Use the graph on $K$ cycles with
an edge $[i]_K$ to $[j]_K$ for each transposition $(i\,j)$ of
$h$ or $p$, retaining both copies of a repeated edge. The graph
is connected. Pair the edges $(a\,b)$ of $h$ and $(x\,y)$ of $p$
whenever $Ax=a,Ay=b$. Take an arbitrary spanning tree.

If a pair has exactly one edge in the tree, add two new names
$z,w$. Add $(z\,w)$ to $h$. In $A$ insert $z$ just before $a$
and $w$ just before $b$. In $B$ insert $z$ just before $a$ and
give $w$ a singleton cycle. Carry this out simultaneously on
all such pairs, denoting the new permutations by primes.
All insertions are before distinct old targets on each list,
so each list's maximum cycle length at most doubles. The letter
of the new pair is killed by the singleton in $B'$. Erasing
these new letters recovers exactly the old words.

On this pair $p'$ now contains $(x\,y)$ paired to $(z\,w)$
of $h'$, and $(z\,w)$ paired to $(a\,b)$ of $h'$. Thus $p'h'$
acts as $p h$ on old names and fixes the new ones. Moreover
$K'$ fixes $z$ and inserts $w$ just after $y$ in $K$. This is
immediate from
$$
     A'x=z,\quad A'z=a,\quad A'y=w,\quad A'w=b,\qquad
     (B')^{-1}z=B^{-1}a,\quad (B')^{-1}a=z,\quad
     (B')^{-1}w=w .
$$
Consequently $L'$ fixes $z$ and inserts $w$ just after $y$
in $L$ as well. This raises $c(K)+c(L)$ by two per insertion,
as required by (3). The graph retains all old edges on the old
vertices and gains two parallel edges from the new vertex
$\{z\}$ to the old vertex through $y$. Of those edges take just
the one paired to the old tree edge. This extends the tree and
all edge pairs are now either entirely inside or entirely outside.
Each insertion used a different original pair, so $d'\le 2d$.

## Reading the full cycle

Drop primes and take $F,P$ to be the selected edges of $h,p$
respectively. Then $A P=F A$. Starting at $K$, applying the
edges of $F$ and then of $P$ joins cycles at every step by
the spanning tree property. Hence $P F K$ is full and so is its
conjugate $D=F K P$. Relabel it in numerical order and take
$B_0=F B F=A D^{-1}$. Equations (4) hold again. On the first
side $c(K)=1+|P|+|F|$ by the tree, giving (1) for $j=0$.
On the second side (3) gives (1) for $j=1$.

There are only exponentially many possible matching data at each
size. Indeed within each partial matching its edges cannot cross,
since one could process its two crossing edges first within that
list, or equivalently use the following general observation.
Starting from a single cycle, each split restricts the current
cyclic order to two complementary intervals. Once two pending
edges have separated into different cycles they cannot alternate
in the original order, and if they remain in a common cycle
their relative order is unchanged. Interlaced edges therefore
cannot both split. Each partial matching is recorded by left
end, right end or unused at every position of the numerical
cycle, using nested parentheses.

To recover the original triple from the final data, undo the
alignment by (4), mark the old names with one bit per position,
and take first returns of $A,B$ to the old names and restrict
$h$. This inverts the insertion up to names. The uniform
comparison started at $n\le1536N$ and the final size is at
most $2(n/2)=n$. Summing the marking and matching counts over
the possible sizes proves the first inequality of (2).

[Permutation, word, tree and recovery checks](verify_full_positive_cycle.py)


## If singleton letters are permitted

Instead allow fixed sites in $h,p$, meaning a singleton letter
of $h$ occurs once in each list. Require $h,p$ to be involutions
made of disjoint partial matchings as before, with the same
conjugation equations. Keep (1) and the full numerical cycle.
The first inequality of (2) then holds with $384N$ replacing
$1536N$ for this enlarged maximum, and the second still holds.
Indeed start from the
[short-list comparison](two-involutions-and-short-positive-words-for-the-unrestricted-count.md)
at $d\le192N$ with no doubling before the tree construction.
Replace (3) by
$$
                       c(K)+c(L)=|h|+|p|+2 .
$$
The graph and its tree use only actual transpositions. Each
insertion raises both sides by two and leaves all previously
fixed sites of $h,p$ fixed. The remaining arguments are unchanged.
