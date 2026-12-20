# Two cuts in the three-layer positive wire system

The [positive wires](one-interior-per-signed-wire-in-the-mother.md#the-all-positive-fixed-order-is-universal-by-a-different-reduction)
allow an exact transfer from three lists of positive triples. The
two choices of cut may be made *anywhere in distinct layers*.
No additional names are needed. This also gives a description
of a sector of the cubic square by the
[nine-square equations](the-cubic-mother-at-six-tetrahedra-per-sheet.md#a-test-on-two-lists-of-group-elements).

## Data and equivalence

Compose permutations rightmost first. Partition $m=3r$ indices into
three named layers of $r\ge1$ indices each, numbered modulo three.
Let $C$ take each layer to the next and $S$ each to the preceding
layer. Use $c$ for cycle count. The two requirements are
$$
 \begin{split}
 c(CS)+c(C^2S^{-1})+c(S^2C^{-1})&=m+6,\\
 y_i y_{Ci} y_{Si}=1\quad\text{for all }i
   &\ \Longrightarrow\ y\text{ constant on each layer}.
 \end{split}                                                     \tag{1}
$$
The implication is required in every group. Constant values on the
three layers may be any triple with product one in cyclic order.

On two banks of $m$ sites, with names $L_i,R_i$, put
$$
              v=(S^{-1},C^{-1}),\qquad u_0=\prod_i (L_i\ R_i).
$$
Choose any two indices $a,b$ in different layers and let
$u=u_0(L_a\ R_a)(L_b\ R_b)$. This fixes the four corresponding
sites individually. Put $p=uv^{-1}$ and $q=v^{-1}uv$.

**Theorem.** Conditions (1) are equivalent to
$$
 \begin{gathered}
       \langle p,q\rangle\text{ transitive},\qquad
         c(u)+c(p)+c(pq)=2m+2,\\
             \langle x_i\mid x_{u i}=x_{v i}x_i\rangle=1 .
 \end{gathered}                                                   \tag{2}
$$
In particular if $H_r$ counts (1) up to layer-preserving simultaneous
renaming, then
$$
                            H_r\le576 S_{36r}.                   \tag{3}
$$

## The three rotations and two redundant rows

For consecutive layers $j,j+1$ make a bipartite graph. Its vertices
are their rows in (1), and an edge joins the two occurrences of
each letter. Indeed each layer of rows uses all $m$ letters once.
Rotate by the positive cyclic word on the first side and by the
inverse cyclic word on the second.

Each graph is connected under the group condition. Over the binary
field the row matrix has nullity two and therefore two independent
row dependencies. Every component of the graph gives one dependency
by summing its vertices. Summing the rows of the first and third
layers gives another, independent of all these. Thus there is only
one component. This argument applies already under the binary version
of the implication.

The three edge matchings from rows of $j$ to rows of $j+1$, sorted
by the layer of the letter, are
$$
                          S^{-1},\quad C,\quad C^{-1}S .
$$
Because the two rotations are opposite on the types, the faces are
the alternating circuits for the three pairs of matchings. On the
first layer their counts are the cycle counts of the restrictions of
$$
                       S C,\qquad C^{-2}S,\qquad S C^{-1} S .
$$
Summing over the layers gives exactly the left side of the numerical
condition in (1). Each graph has $2r$ vertices and $3r$ edges and
hence at most $r+2$ faces. Thus all three graphs are plane.

In such a graph every one vertex word follows from all the others
over arbitrary groups. Root a spanning tree at the omitted vertex
and contract one tree edge at a time, writing the rotations
$z\,U,z^{-1}V$ from that edge. Replace them by $U V$. Given the
relation at the end away from the root, the equation for the
merged word is equivalent to the equation at the other end.
After all contractions, the remaining links form noncrossing pairs
on one rotation, since the rotation was plane. The two occurrences
of each link have opposite signs, so the last word reduces freely
to the identity.

Consequently one may delete the rows at $a,b$ simultaneously.
For each missing row use its own layer and the intact third layer.
All other rows in that two-layer calculation are still present.

## The group after cutting

Write $z_i=x_{v i}^{-1}$ on both banks. The relations for $i,u i$
imply $z_{u i}=z_i^{-1}$, with $z_i=1$ at a fixed point. In these
coordinates the equation at $i$ is
$$
                     z_{v^{-1}u i}=z_{v^{-1}i}z_i .
$$
On an exchanged pair one equation follows from the other given
the inverse rule. On a fixed site it just gives the pin.
Put $y_i=z_{L_i}$, so that $z_{R_i}=y_i^{-1}$ holds also at the
cuts. The left equation on any uncut pair gives
$y_{C i}^{-1}=y_{S i}y_i$. This is exactly the positive row in
(1), up to cyclic shift. The cut equations give $y_a=y_b=1$.
All substitutions reverse.

Under (1) both omitted rows follow by the preceding argument.
The two pins then force all three layer constants to be one.
Conversely suppose the cut presentation is trivial. In a solution
of all the original rows, read the layers as $x,y,z$ starting at
the layer of one pin so that the second pin is in the next layer,
swapping the pins if necessary. Multiplying all $x$ on the left
by $x_a^{-1}$ and all $y$ on the right by $y_b^{-1}$ and replacing
each $z$ by $y_b z x_a$ preserves the cyclic equations. It sets the
two pins to one. Hence the normalized values are all one, which
proves constancy in the original solution. This direction does
not need the numerical equality.

## Numerical effect and connectivity

Before cutting, $p_0=u_0v^{-1}$ swaps the banks, with
$p_0^2|_L=CS$. The permutation $W_0=u_0 v^{-2}u_0 v$ acts by
$C^2S^{-1}$ on the first bank and $S^2 C^{-1}$ on the second.
For $\tau=(L_a\ R_a)(L_b\ R_b)$ we have
$$
                 p=\tau p_0,\qquad
                 pq=\tau W_0(v^{-1}\tau v).
$$
The $p_0$ cycles each stay in a pair of bank layers
$L_j,R_{j-1}$. The two transpositions of $\tau$ connect the three
such pairs as a tree, so $c(p)=c(p_0)-2$.

The $W_0$ cycles stay within individual bank layers. Suppose the
cut layers are $0,1$ after a cyclic shift. The four transpositions
for $pq$ connect
$$
         L_0-R_0,\quad L_1-R_1,\quad L_2-R_1,\quad L_0-R_2 ,
$$
where these subscripts denote whole layers. They form a forest.
Whether applied on the left or on the right, each joins different
cycles. Thus $c(pq)=c(W_0)-4$. As $c(u)=m+2$, the numerical tests
in (1) and (2) are equivalent.

The joint action of $C,S$ is transitive by connectedness of the row
graphs, whose edges stay inside joint orbits. Make a graph on the
cycles of $S$ and $C$, joining their two containing cycles at each
index. It is connected, and stays so after removing $a,b$.
Indeed each vertex sees equally many edges of the three layers.
For any vertex subset, orient edges from the $S$ side to the $C$
side. Its net outward count in each layer is the same. If the
only potential cut edges are $a,b$, this common count vanishes
since a third layer is missing. Each of the other layers has at most
one potential cut edge, which therefore cannot cross. This proves
transitivity of $\langle u,v\rangle$.

Set $K=v,\ Y=p^{-1},\ Z=q$, so $K^2=Y K Z$ with the group test
$w_i w_{K i}=w_{Z i}$ by the positive-wire calculation. Assign
arbitrary values $h_i$ constant on $\langle Y,Z\rangle$ orbits.
Then $w_i=h_i^{-1}h_{K i}$ solve that test. On a pass they are
one, so each orbit is preserved also by $K$, and hence by
$u=Y^{-1}K$. Transitivity just proved gives one orbit. This
completes (2).

## Reading back

Use the [three-block transfer](reading-the-twisted-square-error-around-its-cycles.md#relation-to-the-original-equation)
on $2m$ sites, with a
[common full extension](realizing-selected-permutation-cycles-in-the-six-word-action.md)
of the plane pair $Y,Z$. Its unmarked inverse gives $Y,Z,K$ up
to renaming in at most 48 colour and shore readings, each yielding
$u,v$. Choose the bank of one site. The action of $v$ preserves
banks and the nontrivial $u$ edges switch them, so only two bank
choices are possible. Match the two fixed sites of each bank with
the two of the other in at most two ways. This restores $u_0$,
hence the common names of $C,S$. Choosing one initial layer in
three ways determines all layers by transitivity. The size is
$6\cdot2m=36r$ tetrahedra, proving (3).

## Coordinates on three tables

Name the three letter types $x,y,z$. Use the rows from the first
layer to name the letters, and denote the three lists, indexed by
their $z$ letter, by
$$
    x_i y_i z_i,\qquad x_{A i}y_{B i}z_i,\qquad
                      x_{D i}y_{E i}z_i .
$$
All four permutations are arbitrary. This form is reversible.
With second and third lists read initially at $y,z$ respectively,
$$
\begin{array}{c|ccc}
 & x_i & y_i & z_i\\ \hline
 C & y_i & z_{B^{-1}i} & x_{D i}\\
 S & z_i & x_{A B^{-1}i} & y_{E i}
\end{array}
$$
The three connected plane rotations above are exactly those on
the pairs $(A,B),(D,E),(A^{-1}D,B^{-1}E)$ using the difference
convention $c(U)+c(V)+c(VU^{-1})=r+2$. Eliminating $z$ yields
the two-list group test of the nine-square note. The two-cut
construction places that test in the one-interior positive wire
model with four fixed sites of $u$.

[Checks of the rotations, redundant words, cuts and inverse](verify_two_cuts_positive_wires.py)
