# Recovering labels of the non-tree rows from local increments in the flag mother

Work at the original index with full normal generation in
$\Gamma=A_4*_{C_3}S_3$. The target groups can vary across the input
family. The argument allows repeated values and extra labels
conditioned on previous ones.

## Two anonymous tables and their common rotation

Take the [return presentation](a-quarter-bound-in-the-flag-mother.md#the-return-matrix)
and use the conventions of the
[original-index chart](counting-the-slots-of-independent-flag-packet-relations.md#permutations-at-the-original-index).
Use $A=a$, $B=u$, $C=v$, $P=AC$, $Q=BC$, $F=AB$ and the
packet graph $D$ on $N$ packets and $2N$ rows. Thus
$P$ is a perfect matching, $Q=F^{-1}P$, and $F$ has only triples.

Choose a spanning tree of $D$. Erase all six darts of each tree row.
There are $6n$ remaining darts for $n=N+1$. No $Q$ cycle disappears,
since its projection is a closed nonbacktracking walk on $D$. Indeed
the $B$ step in a packet always changes the incident end of a row.
This also works for loops.

On the surviving darts put
$$
          T=A,\quad m=P,\quad
          t=\text{the spliced }B,\qquad R=Tt .
$$
The splice starts with $B$ and while the result is deleted uses $C$
and then $B$ again. It is an involution. The $2n$ triples of $T$
are the non-tree ends, called ports. The matching $m$ takes each port
to its paired port and reverses the order. On these darts $C=T^{-1}m$.
In particular
$$
                  R^{-1}m=tC
$$
is the first return of $Q$. At each port the three darts read the
same free letter with the same orientation. Opposite ports give inverse
letters. The cyclic words read around $R^{-1}m$ have trivial group
on these $n$ free letters by normal generation. Keeping both readings
of every word does no harm.

The following data cost $O(N)$ bits.

* The first table consists of the tree, packet frames, tree pairings
  and thus the placements of $T,t,R$. A rooted plane tree and the
  bounded choices per packet and tree link suffice.
* The second table consists of the anonymous $P,Q$ chart, marking
  which darts survive. It includes the initial $C$ links on a tree
  of letters joining the components as in the original-index chart.
  This supplies $m$ and $R$ after erasure by the first-return identity.
  In particular there is no alignment to the first table in these data.
  Every original component survives. The components of $\langle R,m\rangle$
  are the original components on the surviving darts. Indeed
  in the graph with rotation $F$ and edge matching $P$, the removed
  edges are a forest. Any circuit in them would project to a
  nonbacktracking circuit on the packet tree, since at each $F$ vertex
  at most one dart meets a given incident row end of its packet.
  Contracting them gives precisely the rotation $R$, since the face
  permutation $F^{-1}P$ is bypassed. Each of the selected tree letters
  has a surviving $C$ link, and we retain one such link per letter.
* Pin one surviving dart by giving its name in both tables.

An alignment takes $R$ to $R$. In comparing two inputs with these
data, use the first input to identify the tables. The second alignment
then has the form $h$ with $hR=Rh$ and sends the first table to the
second. Thus its port permutation on the second table is $T'=hTh^{-1}$.
It uses the same $m$, and $C'=(T')^{-1}m$ has the same marked $C$ links.
Here and below the anonymous charts can be given agreed names in their
encodings. Any ambiguity in their identifications is allowed among the
alignments.


## The increment argument

Let $z_i$ be elements of **any group**, constant on paired ports,
so $z_{Ti}=z_{mi}=z_i$. For each dart give a symbol for the increment
$$
                         z_i^{-1}z_{Ri}.                         \tag{1}
$$
Write the same symbols on both tables. A symbol can be a word in an
alphabet with any interpretation by group elements. All that is needed
is that equal symbols at a fixed input have equal values. In particular
the group, the interpretation and the values $z_i$ need never be sent.

**Claim.** Every second alignment respecting the symbols preserves
the first input's $z_i$ pointwise.

Put $\widetilde z_i=z_{h^{-1}i}$ in the first group. Since the
alignment preserves the literal symbols in (1),
$$
             \widetilde z_i^{-1}\widetilde z_{Ri}=z_i^{-1}z_{Ri}.
$$
Consequently $d_i=\widetilde z_i z_i^{-1}$ is constant on $R$ cycles.
Now
$$
              g_i=d_{mi}d_i^{-1}
                 =\widetilde z_{mi}\widetilde z_i^{-1}
$$
because $z_{mi}=z_i$. The function $\widetilde z$ is constant on
$T'$ ports and $m$ exchanges those ports in pairs. It follows that
$g_i$ depends only on its $T'$ port and that $g_{mi}=g_i^{-1}$.
Finally
$$
                     g_i=d_{R^{-1}mi}d_i^{-1}.
$$
Reading the values $g_i^{-1}$ in order along each $R^{-1}m$ cycle
now gives a telescoping product equal to one. These are exactly the
relations on the oriented non-tree letters of the **second** input.
Its normal generation forces $g_i=1$ everywhere.

Thus $d$ is constant on every $\langle R,m\rangle$ component. On each
marked link $i,Ci=C'i$ we have both $z_i=z_{Ci}$ and
$\widetilde z_i=\widetilde z_{C'i}$. All the constants agree since
the links join the components. The pinned dart makes the common
constant one. This proves the claim without any commutativity
assumption. For an elementary abelian target the corresponding
full rank assumption suffices.

The claim concerns only two alignments satisfying the group test.
It does not require an algorithm deciding an arbitrary word problem.
Even if the two inputs used different groups, the calculation uses
only the first input's interpretation of the recorded symbols.


## Conditional layers and collision costs

The first table defines a cubic graph $L$ on its $2n$ ports by
the $t$ pairs. The second matching of the ports, which we seek to
recover, gives the quotient $Y$ on $n$ vertices by identifying each
two paired ports. It has degree six. Since $R=Tt$, the increments
(1) are precisely the two readings of the increments on its edges.

One may use any number of successive layers. In each layer supply
symbols on both tables, with a total description cost $b$ bits over
all layers, including any delimiters. The symbols may refer for free
to the previous values at the two ends, or to the entire ordered
sequence of previous values on the $R$ cycle starting at the dart.
Indeed the previous claims imply $h$ preserves those values and
commutes with $R$. At a fixed input, a new symbol only needs a
well-defined value within its previous context. The group can be
chosen anew in each layer. This proves the claim for the combined
label $z$ of all the layers by induction.

For such labels let $r_s$ count pairs of ports with combined label
$s$. Let $b_\omega$ count the $R$ cycles with the same cyclic sequence
$\omega$ of combined labels up to rotation. At a fixed record
and relative to any one input, the number of actions is at most
$$
          2^{O(N)} \min\left\{
                   \prod_s (2r_s-1)!!,\quad
                   \prod_\omega b_\omega!
                  \right\}.                                      \tag{2}
$$
Indeed in the first table the alternative matching is $h^{-1}mh$,
which can only pair ports of equal original label. Having chosen
the pairs one has just three phases per pair. The first table then
determines the whole action. Alternatively, $h$ only permutes
$R$ cycles with the same cyclic sequence. The product of the numbers
of possible rotations is exponential since the lengths sum to $6n$.

Thus either of
$$
       b+\sum_s r_s\log(1+r_s), \qquad
       b+\sum_\omega b_\omega\log(1+b_\omega)
$$
being $O(N)$ per input suffices for an exponential count. A single
layer can use ordinary paths in a variable finitely generated group
of bounded generator count, charged by the sum of the path lengths
on $Y$ plus $O(N)$ bits. The conditional version can reuse the same
symbols in different contexts, with independent interpretations.
No bound on these costs for all passing actions is assumed.


## Free refinement using the whole rotation

Fix arbitrary initial symbols on the two tables at cost $b$. Compare
all alignments respecting those symbols to one fixed input. The
following operations only refine the partition of the darts. They
need no extra bits.

1. Give each dart its full cyclic string of current symbols along
   $R$, starting at that dart. Keep the length as well.
2. Take any group label on the paired ports for which the increment
   (1) is a function of the current symbol. Refine by this label.
3. Repeat either step as desired.

Each comparison alignment preserves all the refinements by the claim.
So any resulting label on the paired ports can be used in (2). This
works even if each auxiliary group and label is chosen after inspecting
the entire first input. A strict partition refinement increases the
number of classes, so even taking all available refinements leaves a
finite partition.

There is also a larger rule allowing a group label $x$ on **all darts**,
without requiring constancy on ports or pairs. Set
$$
 q_i=x_i^{-1}x_{Ti},\qquad \bar q_i=x_i^{-1}x_{T^{-1}i},\qquad
 p_i=x_{mi}^{-1}x_i.
$$
It suffices that each of the following five entries is a function
of the current symbol at $i$.
$$
         x_i^{-1}x_{Ri},\quad q_i,\quad\bar q_i,\quad p_i,\quad p_{Ti}.
                                                                    \tag{3}
$$
To check this, put $\widetilde x_i=x_{h^{-1}i}$ and
$d_i=\widetilde x_i x_i^{-1}$. The first entry ensures $d$ is constant
on $R$ cycles. Now
$$
              g_i=d_{mi}d_i^{-1}
                  =\widetilde x_{mi}p_i\widetilde x_i^{-1}.
$$
Since $mT'=T'^{-1}m$, the other entries give
$$
        g_{T'i}=\widetilde x_{mi}\bar q_{mi}\, p_{Ti}\, q_i^{-1}
                     \widetilde x_i^{-1}=g_i .
$$
Indeed $p_{T'i}=p_{Ti}$ using the last two entries and the preservation
of their symbols. The identity $\bar q_{mi}p_{Ti}q_i^{-1}=p_i$
follows by multiplication in the first input. Apply the same
normal-generation argument. For a marked link $j=Ci=C'i$ one has
$\widetilde x_j=\widetilde x_{mi}\bar q_{mi}$ and
$x_j=x_{mi}\bar q_{mi}$, so $d_j=d_{mi}=d_i$. Again the pinned dart
gives $d=1$. Hence the entire label $x$ is preserved and can be used
for any further refinements and for the rotation multiplicities in (2).
When $x=z$ the last four entries in (3) are trivial.

The [obstruction for regular developments](overlapping-blocks-obstruct-iterated-regular-developments.md#instructions-and-the-subgroup-test)
applies when edge instructions are readable from a point of the
previous placement, charged at their full instruction cost, with a
common translation available in the new coordinate. Using just the
old source value and the paid letter to select an increment gives
that kind of instruction. A target value computed by an earlier
paid instruction is also available in that model. Here, for instance,
one can use the entire old $R$ sequence through the selected dart,
even if no such sequence is readable from the source value and
the edge instruction. Indeed $h$ commutes with $R$ on the two
tables. This argument imposes no separate payment on the sequences
queried in successive steps. The arbitrary dart version need not
even give one point per vertex of $Y$. Also the second bound in (2)
uses the residual multiplicities of rotation words. Consequently
the regular-development obstruction does not directly supply a lower
bound for this refinement cost. This distinction does not assert
a uniform upper bound for the cost.


[Checks of the two tables, noncommutative equations and repeated refinement](verify_cayley_rows.py)
