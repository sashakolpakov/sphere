# Dropping the full-cycle test by splitting the action over two blocks

Here is a lower-bound test with **no full-cycle condition**.
All permutations compose rightmost first. Call $P,Q$ on $n$ names
a plane pair when they generate a transitive action and
$c(P)+c(Q)+c(P Q^{-1})=n+2$. Fix any such pair. Vary $E$ with

1. $c(E)=c(P)+c(Q)-1$,
2. $P,E Q E^{-1}$ a plane pair,
3. the forward products on the $P,Q$ cycles, in one letter per
   $E$ cycle, presenting the trivial group.

Let $D_n$ maximize this count at fixed $P,Q$. For the
[three-bank maximum](three-banks-of-the-twisted-square-from-one-positive-conjugator.md)
$B_n$ we have
$$
                    B_n\le D_n\le B_{2n}\le384n\,S_{16n}.         \tag{1}
$$
Consequently it suffices for the superexponential lower bound
to find any family of this kind with unbounded log count per name.
In particular neither $P E Q^{-1}$ nor $P E^{-1} Q^{-1}$ needs
to be full. The first inequality follows from the three-bank
comparison and the last from the
[Hamiltonian path](one-hamiltonian-cycle-in-the-dihedral-and-cubic-mother.md#the-tree-may-always-be-a-path).
The middle one uses an imprimitive action. The key is a way of
splitting each $E$ cycle into two permutations without losing
the required connectivity.

## Alternating slots

On an alternating cyclic list of $2k$ slots
$$
                       x_1,y_1,x_2,y_2,\ldots,x_k,y_k
$$
mark each slot by one of $k$ vertices. Join any two vertices
occurring at $x$ slots and likewise any two occurring at $y$
slots. Assume the resulting graph on the $k$ vertices is connected.

**Lemma.** There is a noncrossing partition of the slots, each
part entirely on one side, such that joining the slots within
parts by trees gives a tree on the marked vertices. There are
$k-1$ joins altogether.

For $k=1$ take two singletons. Otherwise try two consecutive $x$
slots in their own order, with distinct marks. If erasing the
intervening $y$ slot leaves the graph connected, record the join,
identify the two vertices everywhere and replace the three slots
by one $x$ slot on the merged vertex. The remaining graph is
connected on $k-1$ vertices. Apply induction. On restoring the
list, put the two $x$ slots in the part of their replacement
and leave the erased $y$ slot singleton. No crossing is created
and the projected joins give a tree by contraction. The same step
works with the sides interchanged.

Some step always works. At least one consecutive pair on a side
has distinct marks. If every such pair is blocked, the intervening
slot must be the only occurrence of its mark on its own side.
Otherwise removing it changes no adjacency. Both consecutive pairs
at that intervening slot on its side now have distinct marks.
Their intervening slots on the first side must in turn be unique
there. Continuing around the list makes every mark on each side
unique on that side. But then each side alone connects all
vertices and no step was blocked. This proves the lemma.

Let $C=(1\,\cdots\,k)$ and rotate the parts in order by $S$ on
the $x$ indices and $V$ on the $y$ indices. Then
$$
                         S V=C,\qquad |S|+|V|=k-1,               \tag{2}
$$
where $|U|$ denotes transposition length. Indeed the length sum
counts the joins. For the alternating order $A$ on all slots,
the combined partition permutation $Z$ is a prefix of $A$,
so $c(Z^{-1}A)=k$. This product exchanges sides. Its square on
$x$ indices is $S^{-1} C V^{-1}$, which therefore fixes every
index. This proves (2).

## The two-block split

Use $R=Q^{-1}P$ and take the cycles of $R$ as vertices.
For any permutation $E$ satisfying condition 1 and the binary
rank consequence of condition 3 there exist $S,T$ such that
$$
             E=S T^{-1},\qquad |E|=|S|+|T|,\qquad
                         P S Q^{-1} T\text{ full}.               \tag{3}
$$
This assertion does not require condition 2.

Write $h$ for a binary function on the vertices, pulled back
to the names, and set $w_i=h_i-h_{Q^{-1} i}$. Then also
$w_i=h_i-h_{P^{-1}i}$ since $R P^{-1}=Q^{-1}$. The $P,Q$
cycle sums vanish. If $w$ is $E$-constant it must vanish by
rank, so $h$ is constant by transitivity. Thus the equations
making $w$ constant have full rank after one vertex is pinned.
Take differences along any tree on each $E$ cycle. This gives a
square matrix since $|E|=c(R)-1$.

For sites $i,j$ in one cycle the row $w_i-w_j$ is the difference
of the two incidence rows for
$$
           x_i=[i]_R,\quad x_j=[j]_R,\qquad
           y_i=[Q^{-1}i]_R,\quad y_j=[Q^{-1}j]_R .
$$
Expand the determinant multilinearly. Some choice of one side
for each row gives a tree on the $R$ cycles. At this point the
chosen joins need not obey any permutation order.

Process the $E$ cycles one at a time. For a cycle of length $k$,
contract the tree edges assigned to **all other cycles**.
There are $k$ vertices left, and the previous $k-1$ edges of
this cycle connect them. Use the lemma with its sites in $E$
order and marks the images of $x_i,y_i$ after contraction.
Replace these $k-1$ edges by the resulting joins in the original
names. The result is still a tree, so later replacements leave
the earlier choices valid. The noncrossing parts give the
restrictions of $S,T^{-1}$ by (2).

On the $R$ cycles, the tree is now given by the cycles of $S$
and $Q^{-1}T Q$. Any minimal transposition decompositions of
these two permutations still connect the same vertices together
and use exactly $c(R)-1$ joins. Hence $R S Q^{-1}T Q$ is full.
Conjugate by $Q$ to get (3).

## The action and its inverse

Use the [Hamiltonian test](one-hamiltonian-cycle-in-the-dihedral-and-cubic-mother.md)
with two blocks of $n$ cosets. Fix
$$
               f=P^{-1}\oplus Q,\qquad
               g:(0,i)\leftrightarrow(1,i).
$$
The fixed pair is transitive by the old pair, and its cycle
equality holds since $c(g f^{-1})=c(Q^{-1}P)$. Use the third
permutation $U=S\oplus T$ and put
$$
                        \pi=f^{-1} U g.
$$
The first return of $\pi$ on block zero is $P S Q^{-1}T$,
so $\pi$ is full. The first return of $\pi U^{-1}$ there is
$P S T^{-1} Q^{-1} T S^{-1}=P E Q^{-1} E^{-1}$.
Thus the prefix $U\le\pi$ is exactly condition 2 in cycle
counts, since $|U|=|E|$. Also
$c(U)=n+c(E)=c(f)+c(g)-1$.

For the positive words on $f,g$ in $U$-constant letters, the
$g$ products identify the letters at corresponding sites as
inverses. The remaining letters on block zero are constant
on the joint orbits of $S,T$. These are just the $E$ cycles
by length additivity. The $P^{-1}$ words and the $Q$ words
with inverse letters give exactly condition 3 after inverting
the block-zero letters and reversing the first list of words
by taking inverses. Hence this is a pass. The original $E$
is read off as $S T^{-1}$ without any search. This proves the
middle inequality of (1).

Conversely take any passing action with these fixed $f,g$ and
$U$ preserving the two blocks. The Hamiltonian count equality
gives $c(S)+c(T)=n+c(P)+c(Q)-1$. On the joint orbits of $S,T$
the remaining presentation is the two positive lists just
calculated. Their row sums give a dependency, so rank bounds
the number of orbits by $c(P)+c(Q)-1$. There are at least
$c(S)+c(T)-n$ orbits by transposition length. Equality throughout
means that minimal transposition lists for $S,T^{-1}$ together
form a forest. Thus (3) holds with $E=S T^{-1}$, and the prefix
gives the cycle count in condition 2. Transitivity there follows
from rank, since the switched pair has the same word lists on
$E$-constant letters and each joint orbit supplies a dependency.
The number of splittings over any fixed $E$ is at most $4^n$
by $S\le E$ and $T^{-1}=S^{-1}E$.

## A fixed mother with blocks of equal size

If $E$ is an involution, each of its transpositions is simply
assigned to one of the two blocks. The restrictions $S,T$ are
involutions with disjoint supports. Thus $U^2=(U g)^4=1$,
and the alternating components are four-site paths and single
$g$ edges. Conversely, if $U^2=(U g)^4=1$ in a passing two-block action,
then $S,T$ are commuting involutions. A common pair or a square
would contradict the forest argument. Thus their supports are
disjoint.

These imprimitive actions already suffice in
$\Gamma=C_3*D_8$, with $a,b,t$ acting by $f,g,U$.
Start from the shortened fixed pair in the
[exact degree reduction](one-hamiltonian-cycle-in-the-dihedral-and-cubic-mother.md#exact-degree-for-c_3d_8)
on $10d-2$ names, in the convention of the positive test.
Here $P$ has only triples and singletons, $Q$ consists of
$5d-1$ transpositions and $E$ has $d$ transpositions. Insert
one fresh name in each $Q$ cycle, fixing it under $P,E$.
The new $P$ word kills its letter, so this preserves the group.
Each of $P Q^{-1}$ and $P E Q^{-1} E^{-1}$ just acquires one
additional step per insertion, preserving the two plane tests.
The $P$ and $E$ counts both increase by one each time.

Use the two-block split on these $15d-3$ names. Now $f^3=1$,
$g$ swaps the blocks, $U$ preserves them and $\pi$ exchanges them.
On one block $f$ has $6d$ fixed points and $3d-1$ triples,
and on the other it has $5d-1$ triples. Everything except the
unknown matching is fixed, and the latter is recovered by the
inverse. In particular the full growth question persists even
with the quotient on the two blocks prescribed in advance.

## A cycle needing both blocks

Take $P=(1\,2)(3\,4)$, $Q=(0\,1\,2\,3\,4)$ and $E=(0\,2\,3)$.
Both difference products $P Q^{-1}$ and $P E Q^{-1} E^{-1}$ have
three cycles. In the $P$ products the singleton kills the letter at
$0,2,3$ and then both remaining letters die. Placing the whole
three-cycle, in either direction, on either side of $Q^{-1}$
in (3) gives three cycles. Splitting as $S=(0\,3), T=(0\,2)$
gives $P S Q^{-1} T=(0\,2\,3\,1\,4)$, a full cycle.
Thus even a single nonsingleton block may need a genuine split.

[Checks of the alternating split, both word directions and the
imprimitive action](verify_split_over_two_blocks.py).
