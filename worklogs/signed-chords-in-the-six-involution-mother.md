# Signed chord matchings in the six-involution mother

On the alternating path below the matching orders each have $m/2$
pairs. If $t$ pairs on each list have no partner on the other list,
the number of passing actions is at most
$$
                C^m (t!)^2 (2t)! .
$$
This is exponential for $t=O(m/\log m)$, with **all** endpoint
orientations allowed. The bound uses just the binary quotient of the
point stabilizer after the specified first returns. There is also a
version using binary ranks in place of the number of changed pairs.

## The action

Use the [six-involution mother and its adjacent returns](six-involutions-and-their-adjacent-returns-in-the-mother.md).
Write products of permutations rightmost first here. Reversing the
six involutions in the product relation takes its inverse.
On slots $0$ through $2m$ let $U$ exchange the ends
of the odd numbered edges, $V$ those of the even numbered edges. Edge $i$
joins $i-1$ and $i$. Take $m$ even. Pair all odd edges by an arbitrary matching
and all even edges by another. Each matched pair of edges is a chord.
Give it a bit, 1 to preserve left and right endpoint order and 0 to
reverse. Make an involution α by matching corresponding endpoints of
the odd chords using these bits. Fix the one unused slot. Make β this
way on the even edges.

In the six-involution mother take
$$
 (s_1,s_2,s_3,s_4,s_5,s_6)=(Uα,α,β,βV,U,UVU).
$$
The product is one since α commutes with U and β with V. The first two
odd products are U and V. They fix the slot names by their path, starting
at the unique V-fixed end. The third odd product $VU$ is a full cycle.
Consequently successful choices count separately up to simultaneous
conjugacy and give at most $2304 S_{96(2m+1)}$ by the six-involution transfer.

## Actual quotient

Labels multiply in traversal order. Give a chord $i<j$ a letter $x_i$
and put $x_j=x_i^{-1}$. Use the same signed label at both slots of
each edge, on both α and Uα for odd edges, on both β and βV for even
edges. All other labels are one. The exact relations on the m letters
are the alternating circuit words for
$$
 (α,β),\qquad (Uα,V),\qquad (βV,U),
$$
reading the specified labels on every step of each circuit, with U,V
steps unit. Alternating path components need no relation.

Indeed pure returns invert directed labels on transpositions and set
fixed loops to one. Adjacent returns at the first two odd products
invert their labels along the U,V edges and kill any fixed labels.
Pin this spanning path. The full product forces all VU labels to one
as well. When a pair product label is unit at every site the two outgoing
labels at each site agree, and invert along either generator of the pair.
The last pair has connected action and fixed sites, so vanishes. The
first two pairs give exactly the stated chord variables. The remaining
adjacent comparisons are the three displayed, after conjugating the
pair (UVU,Uα) by U. This conjugation preserves labels because they are
constant on U pairs. Each circuit contributes one word as the reverse
traversal gives its inverse up to cyclic order. The path reading retraces
itself. Every step of the reduction reverses.

## A nonabelian interval test

Use the entire list of edges with its signed chords. Independently
use the odd and even lists in induced order with **each sign flipped**.
On a given list renumber its edges from 1 through its length. Choose
increments g_i in any group, with $g_j=g_i$ on a preserving chord
i<j and $g_j=g_i^{-1}$ on a reversing one. Put
$$
 p_0=1,\qquad p_i=g_i p_{i-1}.
$$
The output on chord i<j is
$$
 x_i=p_{i-1}^{-1}p_{j-1} \quad\text{if preserving},\qquad
 x_i=p_{i-1}^{-1}p_j \quad\text{if reversing}.                     \tag{1}
$$
A choice of chord labels solves all three circuit lists if and only if
it belongs to the image of the whole-list test and also to the product
of the two one-colour images. Triviality means that over every group,
every such common output is all ones. The increments may be nonunique.

To see (1), zero circuit products mean that the traversal labels are
potential differences $p_i^{-1}p_j$ between slots. Integrate on each
alternating component and use its free left multiplier to arrange
$p_0=1$ where needed. On an edge pair i<j the two endpoint differences
are equal exactly when the successive **left** increments obey the
given rule. Conversely these increments give the indicated output.
In the second and third charts the constant unit matching is contracted,
leaving precisely the odd or the even list. Uα or βV reverses the old
endpoint choice. This proves the test.

## Binary matrices

Let N and K be the zero-diagonal crossing matrices of the odd and even
chords, C the odd-by-even crossing matrix, and F,G diagonal with the
preservation bits. Crossing means strict alternation of endpoints in
the edge list. Over the binary field define
$$
 M=\begin{pmatrix}N+F&C\\ C^t&K+G\end{pmatrix},\qquad
 D=\operatorname{diag}(N+F+I,K+G+I),\qquad
 S=M+D=\begin{pmatrix}I&C\\ C^t&I\end{pmatrix}.
$$
The solution space of the three lists is exactly $\operatorname{im}M
\cap\operatorname{im}D$. In (1) a different chord contributes precisely
if it has an odd number of endpoints strictly between i and j. The
own chord contributes on preserving signs only. In particular zero
binary abelianization is equivalent to
$$
 \operatorname{rank}M+\operatorname{rank}D=\operatorname{rank}S.
$$
Indeed disjoint images give $\ker S=\ker M\cap\ker D$, and by symmetry
the orthogonal complement of this intersection is the sum of the images.
Conversely the rank equality forces disjointness. A singular S is allowed.
Its kernel is $(u,C^tu)$ with $CC^t u=u$, and all such vectors have to
die under both M and D.

## Identical chords on both lists

For identical underlying matchings use corresponding column orders.
Then $K=N$ and $C=N+I$. The binary test forces $F=G=I$ and $N^2=N$.
Conversely these conditions give zero binary abelianization.

Here are details including singular kernels. Write $A=N+H$, $B=N+J$
where $H=F+I$ and $J=G+I$. Thus $D=\operatorname{diag}(A,B)$.
For $u\in\ker N^2$, both $(u,Cu)$ and $(Cu,u)$ are in the kernel of
S and hence of D. Therefore $Hu=Ju=Nu$. Applying this to $Nu$ gives
$HNu=0$, so $Nu=H^2u=0$. Thus $\ker N^2=\ker N$ and H,J vanish there.
By symmetry split each coordinate into $\ker N$ and $W=\operatorname{im}N$.
The projection P onto W along this kernel is symmetric.
On W use R for the inverse of N, extended by zero on the kernel.
R is symmetric alternating since $R=RNR$.

On the two W copies, S is invertible with inverse
$$
 \begin{pmatrix}R^2&CR^2\\CR^2&R^2\end{pmatrix}.
$$
Disjoint images give $D S^{-1}D=D$ there, since $S^{-1}D$ and
$S^{-1}M$ sum to the identity and have disjoint images. All resulting
equations also hold on the whole space after the zero extension of R.
Thus $A R^2 A=A$, $B R^2 B=B$, $A C R^2 B=0$.
Expanding the first gives
$$
 P+HR+RH+HR^2H=N+H .
$$
Outside the support of H this forces the diagonal of P to vanish.
On its support the corresponding coordinate vectors belong to W
since $\operatorname{im}H\subset W$, so P has diagonal one there.
The same argument gives $H=J=\operatorname{diag}(P)$, in diagonal
matrix notation. Hence $A=B$ and the third equation gives $A R A=A$.
Expansion gives $H R H=H$, impossible for a nonzero diagonal H
because R is alternating. The first equation now says $N=P$.
Conversely when $N^2=N$ and $F=G=I$ the images are disjoint because
each M output coordinate belongs to $\ker N$ and each D coordinate
belongs to $\operatorname{im}N$.

## Two circuit counts with arbitrary signs

Consider two copies of a common matching on $2r$ ordered places,
with arbitrary signs $F,G$. Write $b$ for the dimension of
$\operatorname{im}M\cap\operatorname{im}D$. The number of such
signed pairs with $b\le b_0$ is at most
$$
                         C_0^r \min(r,b_0)! .                       \tag{2}
$$
The argument works even when $b>0$, where the signs need not obey
the conclusion above.

Keep $A,B,H,J,C=N+I$ from the identical matching calculation.
Split the $r$ coordinates into $O$ where $H=J=0$, $L$ where the bits
disagree and $T$ where $H=J=1$. Write $o,l,t'$ for their sizes.
Use $A[U]$ for a principal submatrix and $A[:,U]$ for a set of
columns. Put $P=O\cup T$, $Q=O\cup L$. The key estimate is
$$
       e:=\operatorname{rank} A[P]+\operatorname{rank} C[Q]-o
                                 \ \le\ b .                         \tag{3}
$$

Indeed the outputs of $M$ have the form
$(Cw+Hu,Cw+Jv)$ with $w=u+v$. The sum of the two coordinates ranges
over all vectors supported on $L\cup T$. When this sum vanishes,
$w$ is arbitrary on $Q$, zero on $T$, and the common output ranges
over $\operatorname{im} C[:,Q]+\mathbb F_2^T$. This proves
$$
      \operatorname{rank} M=l+2t'+\operatorname{rank} C[Q].
$$
Write $a=\operatorname{rank} A[:,P]$. The intersection of the
images of $A,B$ contains these same columns. Their sum contains
the $L$ coordinate subspace since $A+B$ is its projection, and
projects onto a space containing $\operatorname{im}A[P]$ on the
remaining coordinates. Thus
$$
        \operatorname{rank} D
        =\dim(\operatorname{im} A+\operatorname{im} B)
          +\dim(\operatorname{im} A\cap\operatorname{im} B)
        \ge l+\operatorname{rank}A[P]+a.
$$
Finally the sums of the two coordinates of outputs of either $M$ or
$D$, restricted to $O$, lie in $\operatorname{im}N[O,:]$ of dimension
at most $a$ by symmetry. Consequently
$$
  \dim(\operatorname{im}M+\operatorname{im}D)\le r+l+t'+a.
$$
Subtraction gives (3).

### Coding a chord word by two transitions

Make a graph on the $r$ chords by identifying equal names in the
cyclic word of their endpoints. Keep the $2r$ edges between successive
positions. At each vertex there are three possible pairings of the
four incident ends. The original word pairs each incoming end with
its own outgoing end. Call this the straight pairing. The other two
pairings either cross over from each incoming to the opposite outgoing
end (bit zero), or pair the two incoming ends together and the two
outgoing ends together (bit one).

For a set $U$ where we change the straight pairing, with bits $h_i$,
the number of resulting circuits is
$$
               1+|U|-\operatorname{rank}
                  (N[U]+\operatorname{diag}(h_i:i\in U)).
$$
To check this, put a binary value on each edge, constant along the
new circuits. The jumps at the two appearances of any chord coincide,
and are zero off $U$. Given the jumps and one starting value we recover
all values by summation. At a changed pair, the sum of jumps strictly
between its ends must vanish for bit zero. For bit one that sum must
equal its own jump. These are exactly the displayed kernel equations.

Use the transitions for $A[P]$ and $C[Q]$. They differ at **every**
vertex, including those omitted in one of the lists. The total circuit
count is $r+2-e$. Here is a direct way to count all such diagrams.

* The two distinct transitions give a cyclic order of the four ends
  up to reversal by alternating their pairs. Choose a direction at
  each vertex. Each end has two sides, one per transition. Match sides
  along each edge by transition, using one bit for the alignment.
  Following these sides yields exactly the two circuit lists.
* Contract a spanning tree, splicing the cyclic orders along its edges
  with the prescribed alignments. This preserves the circuit count.
  The resulting one cyclic order has $r+1$ pairs of ends. Starting
  with one circuit, installing each pair can increase the count by
  at most one, so $e\ge0$.
* Make the graph on the final circuits with one edge per pair, joining
  its two sides. This graph is connected since the cyclic order visits
  every side and one can change sides at each pair. Remove the pairs
  in any spanning tree of this graph. Each removal merges two circuits.
  There remain $e$ pairs with one circuit. Record their ends in the
  cyclic order, their pairing and their bits. This costs at most
  $C_1^r e!$ by $(2e-1)!!\le 2^e e!$. In the order around the one
  remaining circuit, the removed pairs are noncrossing and their
  alignments are forced to split. Indeed every step of reinstalling
  them must split in **any** order, so alternating ends are impossible.
  This costs at most $4^{r+1}$ choices.
* To undo the tree contraction use a rooted ordered tree with the
  uncontracted ends interspersed at its corners, with all direction
  and alignment bits. Its contour and the positions of these ends
  cost exponentially many choices. Mark the original straight pairing
  at each vertex and a starting directed edge. Following that pairing
  restores the numbered word. The original signs also cost two bits
  per chord.

This proves (2), since $e\le r$ by its definition. The empty word
is counted separately.

## Comparing the two orders

Number both lists by $1,\ldots,m$ before interleaving. Remove the
$t$ pairs unique to each matching. The surviving endpoint positions
are the same on both lists. Their principal submatrices of $M,D$ are
exactly those of the common word. On a binary pass the intersection
dimension $b$ for these submatrices is at most $2t$. Indeed take
independent common outputs, lift their two input vectors by zeros
and subtract the two full outputs. These differences are supported
on the $2t$ removed coordinates and are independent. Any dependence
would give a common full output, hence zero, contradicting independence
after restriction. Apply (2). Specifying the removed positions,
their signs, and the two pairings costs at most $C_2^m(t!)^2$.
This proves the claimed bound.

There is a second estimate allowing **every** pair to change.
Suppose the chords of the two colours can be put in correspondence
so that
$$
        u=\operatorname{rank}(K+N),\qquad
        v=\operatorname{rank}(C+N+I)
$$
are small. Here $C$ again denotes the actual cross matrix. Use
$N$ for both copies and $N+I$ between copies, keeping all the signs.
This changes $M$ by rank at most $u+2v$ and $D$ by at most $u$.
On a pass the resulting intersection dimension is at most $2u+2v$.
Indeed take independent common outputs of the new maps and lift
each through both. The two changes evaluated on these lifts are
independent as ordered pairs, since a dependence would give a
common old output. The bound follows by adding the two ranks.
Using $K$ for both copies instead costs at most $4u+2v$.
Thus (2) counts the two original orders separately, giving at most
$$
                C_3^m (2u+2v)!\,(4u+2v)!
$$
for ranks bounded by $u,v$. We never need to transmit the
correspondence. Each matching is recovered on its own numbered list.
In particular ranks summing to $O(m/\log m)$ still give only
exponential growth.

## A bound without agreement of orders

Write $r=m/2$ and use the original matrices for unrelated lists.
Put $a=\operatorname{rank}(N+F+I)$, $a'=\operatorname{rank}(N+F)$
and $b=\operatorname{rank}(K+G+I)$, $b'=\operatorname{rank}(K+G)$.
Set $\nu=\dim\ker S$. For fixed values of these parameters, the
number of passes is at most
$$
 C_4^m\min\{(a+b)!, (r-b-\nu)!, (r-a-\nu)!\}
                 \le C_4^m \lfloor 2(r-\nu)/3\rfloor!.            \tag{4}
$$
A negative factorial argument in the first minimum rules out a pass.

Use the two different transitions on **every** odd chord, with bits
from $F$ and $F+I$. The code above gives cost $(a+a'-r)!$ up to
exponential factors, since the sum of the two circuit counts is
$2+2r-a-a'$. This costs at most $a!$, and applying the same argument
to the even list gives the first bound.

For a second reading keep the odd word. On the full interleaved circle
use the odd transitions $F$ and leave the even positions untouched.
There are $1+r-a'$ circuits, with every even position marked.
Installing the even transitions $G$ gives $1+2r-\operatorname{rank}M$
circuits. Join the initial circuits by any spanning forest of the graph
where the even pairs are edges. If the forest has $j$ edges, transmit
it by marking and matching its endpoints at cost $C_5^m j!$.
Each join reduces the circuit count by one. Each remaining pair
lies in one of the resulting circuits. On those cyclic orders the
total deficit from splitting at every remaining pair is
$$
         (1+r-a'-j)+(r-j)-(1+2r-\operatorname{rank}M)
                  = \operatorname{rank} M-a'-2j.
$$
The single-order code in the third bullet above applies independently
on each circuit. Both nonstraight pairings remain available after
reorienting positions in the new orders. Thus the even list costs
at most $C_6^m(\operatorname{rank} M-a'-j)!$. Adding the two
factorial arguments and using $\operatorname{rank}M=2r-a-b-\nu$
gives $r-b-\nu-j$. Interchanging colours gives the third bound.
If $a+b>2(r-\nu)/3$ then at least one of $a,b$ exceeds $(r-\nu)/3$,
proving (4). All numerical parameters have polynomially many choices.

[Direct checks of the words, matrices and circuit counts](verify_hex_signed_paths.py)
