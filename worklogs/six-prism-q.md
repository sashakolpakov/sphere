# A permutation on six prism levels and a split of level two

Use the [positive prism](prism-windows-in-the-positive-mother.md),
with composition rightmost first. The following reduction leaves one
free generator per site of an arbitrary permutation $f$, less one
per cycle, before extra equations. It gives the same residual group
after splitting one large turn component. We give
a sufficient lower-bound criterion using additional positive words.

## The list

Let $f$ permute $1,\ldots,t$, $t\ge1$, with $n=2t+1$. Use indices
$P_0,\ldots,P_t,R_1,\ldots,R_t$. Put
$$
 \begin{gathered}
 q=(P_0\,\cdots\,P_t),\quad s=\prod_{i=1}^t(P_i\,R_i),\qquad
 r=\prod_{i=1}^t(P_i\,R_{f i}),\\
 m=qs,\qquad b=qr,\qquad d=m^{-1}b=sr.
 \end{gathered}
$$
Here $m,b$ are full, $d$ acts by $f$ on the positive $P$ indices,
by $f^{-1}$ on the $R$ indices, and fixes $P_0$. On $h=2n$
names $X_j,Y_j$ put $\widehat d=(d,1)$ and let $J(p)$ exchange
$X_j$ and $Y_{p j}$. Take six layers (the letter $b$ above now
denotes a permutation)
$$
       M,A,N,B,Q,C,\qquad M=J(m),\quad N=J(1),\quad Q=J(q)
$$
where
$$
 \begin{aligned}
 A:X_j&\mapsto Y_j,\quad Y_j\mapsto X_{m^{-1}j},\\
 B:X_j&\mapsto Y_{b j},\quad Y_j\mapsto X_j,\qquad
 C=Q\widehat d^{-1}.
 \end{aligned}
$$
The prefixes $\lambda_i$ for $0\le i\le 6$ are
$$
           1,\ M,\ (m^{-1},1),\ A,\ \widehat d,\ \widehat d Q,\ 1.
$$

All local plane conditions hold. The first four adjacent pairs
contain a matching and a full cycle, and their products have $n+1$
cycles. For $BQ$ this uses $c(q)+c(r)=n+1$.
For $Q,C$, the joint components are the cycles of $C$, obtained
by taking a cycle of $d$ on the $X$ bank and its $Q$ images.
Use $QC=\widehat d^{-1}$ for the cycle equality. For $C,M$ the
$C$ cycles are joined in pairs over every cycle of $f$, with the
component at $P_0$ separate, because $QM$ on the $X$ bank is
$s$. Here $c(MC)=2c(s)=n+1$ and $c(C)=1+2c(f)$, again giving
equality. In particular the original turn components of types
$H_0,\ldots,H_3$ are single components at each level, $H_4$
uses $1+2c(f)$ components, and $H_5$ uses $1+c(f)$.

The ordered list recovers $f$ without factorial ambiguity.
Choosing $X_{P_0}$ determines the $X$ bank by the cycle of $MA$,
and $N$ identifies the other bank. The three matchings and $B$
now give $q,m,b$ and hence $s,r$. Following $q$ from $P_0$ labels
all the $P$ sites and $s$ labels the $R$ sites.

## Residual free group

Use the two lists of the prism with the labels $D_{i,z}$ for a
name $z$. Set the labels on layers $1,3,5$ to one by vertex
changes. These edges form a forest, including one star at each
$H_5$ component going to its $H_4$ components. Use $U,V,W$ for
the remaining labels on layers $0,2,4$. On the $X$ bank write
these as $U_j,V_j,W_j$. The corresponding entries on $Y_j$ are
$U_{m^{-1}j},V_j,W_{q^{-1}j}$. Since $\phi=1$, the equations are
$$
 U_j V_j W_j=1,\qquad U_{m^{-1}j} V_j W_{q^{-1}j}=1,\qquad
 U_j V_{mj} W_{d^{-1}j}=1.
$$
The second-list equation on the $Y$ bank repeats the middle one.
Comparing the last equation at $m^{-1}j$ with the middle gives
$W_{ri}=W_i$ for all $i$. Removing $U$ from the first two gives
$$
          V_{m^{-1}j}=V_j W_{q^{-1}j}W_{m^{-1}j}^{-1}.
$$
Put $u_i=W_{P_i}$ for $0\le i\le t$. Then
$W_{R_i}=u_{f^{-1}i}$. Applying this recurrence first at
$R_i$ and then at $P_i$ gives
$$
 V_{P_i}=V_{P_0}=v,\qquad V_{R_i}=v u_i u_{f^{-1}i}^{-1},\qquad
 U_{P_i}=u_i^{-1}v^{-1},\quad U_{R_i}=u_i^{-1}v^{-1}.
$$
The equation at $P_0$ also holds. These are all the equations,
in both directions. Set $v=1$, $u_0=1$ and one $u_i=1$ per
$f$ cycle, using a spanning tree extending the previous forest.
Indeed the $V$ edges connect the two pairs of vertices at levels
$0,1$ and $2,3$, and the selected $W$ edges join each of the
remaining stars once. Thus the based group is free of rank
$t-c(f)$.

## Reading the old letters

At the level of the positive rows, label letters by
$a_{i,z},b_{i,z},c_{i,z}$ as in the prism. In addition to the
previous choices, set $E_{0,z}=c_{0,z}=1$ by the choices at the
two kinds of prism components indexed by individual names.
Now, with $U,V$ read on both banks as above, the lists of values
in increasing level order are
$$
 \begin{aligned}
 (a_{i,z})&=(1,1,V_z^{-1},V_z^{-1},U_z,U_z),\\
 (c_{i,z})&=(1,1,V_{\lambda_2^{-1}z},V_{\lambda_2^{-1}z},
                              U_z^{-1},U_z^{-1}),\\
 (b_{i,z})&=(1,1,1,1,U_z^{-1}U_{\lambda_4 z},
                             U_z^{-1}U_{\lambda_5 z}).
 \end{aligned}
$$
These follow from $E_{i,z}=a_{i,z}^{-1}$ and the two recurrences
of the prism. For example the first-bank $b_{4,X_j}$ is
$U_j^{-1}U_{d j}$.

## A split of level two

Optionally delete the following $2n$ rows of the original
positive presentation. The slot number is the offset from
the $a$ level to the $b$ level.

* Delete the row at $a_{2,X_j}$ in slot 0 for each $j$.
* Delete the row at $a_{2,Y_j}$ in slot 1 for each $j$.

Delete their occurrences from the rotations, taking first returns.
The $ab$ prisms each lose one edge and stay connected. A $bc$
prism on $Y_j$ loses no edge. A $bc$ prism on $X_j$ loses two
edges at $c_{2,X_j}$, which stays attached by its third edge.
Deleting a vertex from the prism leaves it connected by its
two cycles and remaining rungs. The new $H_2$ components are
indexed by $j$ and have just the four vertices of the following
letters on the respective banks,
$$
                  a_{2,X_j},\ a_{2,Y_j},\ c_{2,Y_j},\ c_{2,X_{d j}}.
$$
Indeed $a_{2,X_j}$ meets both displayed $c$ letters and
$a_{2,Y_j}$ meets $c_{2,Y_j}$ twice. There are no other changes
of components. All graphs retain their plane rotations.

The preceding table of normalized values still applies.
To check this in an arbitrary group, the retained level-two
rows on $X_j$ give
$$
              b_{3,X_j}c_{2,Y_j}=b_{4,X_j}c_{2,X_{d j}}.
$$
The level-three rows give that same equation with $c_3$ in place
of $c_2$. Thus $c_{2,z}^{-1}c_{3,z}$ is equal on the two
$c$ names of the component. A coordinate change there multiplies
both $c_2$ values on the right by this common element and
multiplies both $a_2$ values on the left by its inverse. We have
now arranged $c_2=c_3$.

The retained level-two rows on $Y_j$ give $b_{2,Y_j}=b_{4,Y_j}$.
Hence the missing slot-one row there follows from level three.
Specifically, writing $z=X_{m^{-1}j}$, we have
$$
          b_{3,Y_j}c_{3,z}=b_{2,Y_j}c_{3,Y_j}.
$$
The level-one rows give this equality with $c_1$ in place of
$c_3$, so $c_{1,z}c_{3,z}^{-1}=c_{1,Y_j}c_{3,Y_j}^{-1}$.
Now $b_{2,X_j}c_{1,z}=b_{3,X_j}c_{1,Y_j}$ from level one
implies $b_{2,X_j}c_{3,z}=b_{3,X_j}c_{3,Y_j}$. This restores
the other missing row.

After $c_2=c_3$ the coordinate changes preserving it have the
same coordinate on every split $H_2$ component and $H_3$, by
comparing $c_{2,Y_j}$ with $c_{3,Y_j}$ for each $j$. Exactly
the same restriction holds on the original components in this
normalization. Thus splitting has kept the residual free group
unchanged. A useful form of the table allows one separate right
factor per split component. With $\xi_j$ its new value at
$c_{2,Y_j}$ the four letters there become
$$
 \begin{aligned}
      a_{2,X_j}=a_{2,Y_j}=\xi_j^{-1},\qquad
      c_{2,Y_j}=\xi_j,\qquad
      c_{2,X_{d j}}=U_{d j}^{-1}U_j\,\xi_j .
 \end{aligned}
$$
Here one can use the retained rows and the table of $b$ values.

For recovery, colour the old occurrences by letter type, level
and slot. The $ab$ components still name the individual sheets.
Slots 0 and 1 of the same $c$ letter read the next-name map
$\sigma_i$ from the two associated $a$ names, for every level
except two. Mark $X_{P_0}$ to read the $X$ bank using $MA$.
The missing matching $N$ is then determined since it agrees
with $A$ on the $X$ bank. Thus the preceding recovery of $f$
works for the split as well.

## Sufficient criterion with added words

Take one or more lists of the above form, independently split
or unsplit. Append positive cyclic words, allowing fresh letters.
Insert the new occurrences anywhere in the rotations of old
letters, retaining their cyclic orders, and specify rotations
at fresh letters. Count all occurrences, including the new ones,
in the size $N$. A list with parameter $n$ contributes $108n$
old occurrences, or $102n$ in the split case.

1. Require the final turn graph to be connected and plane with
   the source rotations and inverse target rotations. Equivalently,
   for the letter rotation $P$ and word rotation $Q'$ require
   $o(P,Q'^{-1}P Q')=1$ and
   $2c(P)+c(P^{-1}Q'^{-1}P Q')=N+2$.
2. For each old list take the normalized table above. Use its
   $u$ variables and one independent coordinate $g$ per **old**
   turn component, including the separate components of a split.
   In the appended equations replace each old letter $\ell$
   of table value $w_\ell$ by
   $g_{T(\ell)}^{-1}w_\ell g_{S(\ell)}$, with $T,S$ its old
   target and source components. Keep one unknown per fresh
   letter. Require that the appended equations alone, in any
   group, force the substituted values and all fresh letters
   to be one.

These conditions suffice since the substitutions give exactly
the solutions of the old rows. In particular a coordinate can
be set to one per old list only with the corresponding common
conjugation of its $u$ values. Omitting the other coordinates
when adding rows can invalidate the implication.

By the [positive free mother count](free-mother-actions-with-one-list-of-positive-returns.md)
there are at most $C^N\,576 S_{24N}$ distinct multisets of input
permutations with such completions. Indeed, mark the old rows
and remove the others by first return. Each old list is connected
on occurrences under the two rotations. Its $ab$ prisms attach to
the common $H_0$ through the $a_0$ letters, the $bc$ prisms attach
by $b$ letters, and every other $H$ component has an $a$ letter.
Thus the old lists separate, and the bounded colours and marks
recover each permutation. This argument does not charge an order
of the lists. Summing over the possible sizes shows that superexponentially
many individual $f$ with $O(t)$ total occurrences in these completions
would suffice.
The free-group calculation shows why the uncompleted lists alone
do not give that implication.

## A family of completions

Let $f$ be any product of disjoint swaps $(i,i+1)$ on $1,\ldots,t$.
Use the unsplit list. Add singleton rows on the following letters,
inserting each between slots 0 and 2 in its rotation.

* All $b_{0,X_j}$ and all $b_{2,X_j}$ except $j=P_0$.
* One $b_{4,X_{P_i}}$ for every chosen swap $(i,i+1)$.

To check the plane condition write $L_j$ for the $ab$ prism on
$X_j$ and $K_j$ for the $bc$ prism on that same name. The first
set of edges $L_jK_j$ and $L_jK_{m^{-1}j}$ is a path in the order
$L_j,K_j,L_{mj},K_{mj},\ldots$, starting at $P_0$. An edge
of the second set joins $L_{P_i}$ to $K_{P_{i+1}}$.
The subpaths between these endpoints for distinct swaps have
disjoint vertex sets, since $mP_i=R_i$ and $mR_i=P_{i+1}$.
All the specified gaps are on the same parity face in each
individual prism. Thus along each of these subpaths the successive
bridges splice the indicated faces into one face, and its two
remaining endpoints can be joined there. Edges of the path
between subpaths can be added last as bridges. All these
occurrences use distinct letters.

The first set makes the old coordinates on the path equal, by
the table of letters. The second then forces $u_i=u_{i+1}$ for
each swap. This sets every normalized $u$ to one. Finish the
connection by adding a singleton on each letter of any spanning
tree of the remaining components, after contracting the path.
These are bridges and they force all remaining coordinates equal.
This gives genuine passes, with a choice of a matching in a path.
The number of such matchings grows only exponentially.

[Checks](verify_six_prism_q.py) verify the rotations, the free
words with independent coordinates, the binary ranks, the marked
recovery and the additional singleton rows.
