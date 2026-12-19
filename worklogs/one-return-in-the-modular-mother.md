# One return in the modular mother

Use
$$
       M=\langle b,z\mid b^2=z^3=1\rangle,\qquad w=(bz)^3z.
$$
In this modular group $w=bzbzbz^{-1}$ is conjugate to $(bz)^4 b$.
Count conjugacy classes of torsion-free subgroups $H$ of index $6r$
satisfying
$$
             H=\langle H\cap g\langle w\rangle g^{-1}
                         \ :\ g\in M\rangle .                     \tag{1}
$$
The right side is already normal in $H$. Equivalently take the first
returns of **one word** in the Schreier graph, with access paths.
Torsion-freeness means $b,z$ have no fixed cosets by the reduced
normal form in a free product.

Let $U_r$ count these classes. Let $V_r$ count those with exactly
$r+2$ cycles of $w$. There is an absolute constant $C$ such that
$$
       S_N\le 174\,U_{348N},\qquad
       S_N\le C^N V_{348N},\qquad
       V_r\le U_r\le 2880\, S_{720r}.                            \tag{2}
$$
Thus unbounded $\log U_r/r$ suffices. The first inequality uses
only subgroups contained in **one fixed subgroup of index 174**,
with the fibre action specified by three permutations. We also give
$V_r\le 48(6r) S_{36r}$. Permutations and group words act rightmost
first except for lists specified in traversal order.

The [48-block refinement](forty-eight-regular-blocks-in-the-modular-mother.md) improves the first inequality to $S_N\le U_{96N}$ and recovers the projection intrinsically.

## Five blocks for the unrestricted direction

Use the [two-generator transfer](origami-sphere-lifts-on-one-four-cube-base.md)
for $A,W$ with first returns of $A,W,AWA^{-1}W^{-1}$. There are
at most $576 S_{24n}$ passing simultaneous classes on $n$ names.
Take five blocks with $d$ names each and use
$$
       A_0=(0\,1\,2)(3\,4),\qquad W_0=(0\,1\,4)(2\,3).
$$
Use identity transport on $A$, and $s_{W_0 i}^{-1}s_i$ on the
$W$ arrow out of block $i$, where
$$
              (s_0,s_1,s_2,s_3,s_4)=(1,p,1,1,q).
$$
Both generators have identity first returns on the fibres.

After filling these returns, take one vertex for each $A_0$ cycle
and one for each $W_0$ cycle, each with its $d$ copies. Edge $i$
joins the corresponding vertices with transport $s_i$ from the
$A$ side to the $W$ side. Indeed one can replace a filled cycle by
arrows to a common name since the cycle relation eliminates its
last arrow. The two local coordinates at a site are then identified
by the indicated edge. Edges $0,2,3$ form a spanning tree downstairs.
Contracting their copies gives the free mother $F(p,q)$ on the
fibre. This proves transitivity precisely when $p,q$ act transitively
together.

The block commutator has cycles $(0),(1\,4\,2),(3)$. Its transports
are, up to cyclic shift,
$$
           q^{-1},\qquad q p^{-2} q p,\qquad q^{-1}p .
$$
Indeed a step from $i$ reads, in traversal order,
$s_i,s_j^{-1},s_k,s_{W_0k}^{-1}$ with $j=W_0^{-1}i,\ k=A_0^{-1}j$.
Thus these are actual words after contraction. Their first returns
give the remaining relations.

Change free basis to $b=p^{-1}q,\ z=q$, so $p=zb^{-1}$. The middle
word becomes $z b z^{-1} b z b^{-1}$. Take $b$ a perfect matching
and $z$ a product of triples. The other two families kill precisely
the conjugates of $b^2,z^3$. In $M$ the middle word is then a
cyclic shift of $w$. Thus the entire filled stabilizer is $H$
modulo the right side of (1).

A projection to these five blocks has at most five choices by
transitivity. Given it, the tree and edge colours recover $p,q$ up to
simultaneous conjugacy. With $n=5d=30r$ this proves the upper bound
on $U_r$ in (2).

## Two local substitutions

In a mixed action let $B$ be an involution and $Z$ have cycles of
lengths two and three. In the free mother fill all first returns of
$b,z,bzbzbz^{-1}$. After the first two families there is a vertex
per $Z$ cycle with one port per name. Each $B$ pair is one edge with
inverse traversals. At a $B$ fixed point the step is trivial.
This follows by contracting the filled $Z$ cycles and using the
length-two or length-one $B$ relations.

The remaining words are circuits on ports with phase $t$ modulo
three. From $i$ take the $Z^{-1}$ step for $t=0$, the $Z$ step
otherwise, then the $B$ step, then increase $t$ by one. Each circuit
gives one return by starting at phase zero. We will preserve these
circuits on old edges and add three internal circuits per substitution.

* **A transposition of $Z$.** Call its ports $0,1$. Replace it by
  consecutive triples starting at $0,3,6,9,12,15$. Keep the two old
  $B$ steps at $0,1$ and add pairs
  $$
     (2,3),(4,6),(5,9),(7,12),(8,15),(10,16),(11,14),(13,17).
  $$
  The first five pairs are a tree. After contracting it use $a,b,c$
  as local free letters on the last three, in the displayed directions.
* **A fixed point of $B$.** Leave its $Z$ cycle unchanged and call
  the fixed port $15$. Add triples starting at $0,3,6,9,12$ with pairs
  $$
     (0,15),(1,3),(2,6),(4,9),(5,12),(7,13),(8,10),(11,14).
  $$
  Again contract the first five and use $a,b,c$ on the last three.

Here a triple starting at $i$ means $(i\,\,i+1\,\,i+2)$. Each
substitution uses fresh internal names. The first adds 16 names
and the second 15. Both preserve connectivity.

Here is the phase calculation. Each entry in the middle column is
the number of rotations used before exiting. For the transposition
start at port 0 or 1 in phases $0,1,2$ and exit just before the
old $B$ step on the other port. For the fixed point start just
after entering port 0 from 15 in each phase and exit by returning
to 15. Use capitals for inverses and read in traversal order.

| Replacement | Rotation counts | Remaining internal circuits |
| --- | --- | --- |
| Transposition | $(7,1,1),(1,10,10)$ | $abCBcAb,\ c,\ aCB$ |
| Fixed point | $(6,6,9)$ | $abcBBaC,\ C,\ bcA$ |

These traces follow by applying the phase rule to the displayed
lists. In both cases the three internal circuits have 18, 3 and 3
steps. Together with the exit traces these account for all $54$
or $45$ internal states respectively. In either row $c=1$, then
$a=b$, then the long word forces $a=1$. Thus all internal edges
are trivial after the tree contraction. The external phase changes
are the original ones, including the phase increment on the step
entering the replacement of a fixed point. Hence the old return
words are restored exactly, with the full group unchanged. We can
first replace all transpositions and then all fixed points.

## A fixed quotient on 174 blocks

Use the [thirty-dart substitution](pinning-the-visible-components-of-a-universal-twisted-square.md#from-a-four-colour-action-to-two-permutations).
There $B$ is free, $Z$ here is the rotation called $C$ there, and
the third word $CBC^{-1}BCB$ is a cyclic shift of $bzbzbz^{-1}$.
The substitution gives exactly the input group by first returns.
Per black chamber there are four triples and nine transpositions
in this rotation, two subdivisions on each of four paths and one
on the white connector. Thus the new size per chamber is
$30+9\cdot16=174$.

The action on one black and one white chamber gives the fixed
174-block quotient. The general action projects to it by retaining
all local roles and forgetting chamber indices, choosing port orders
consistently over the base. Each fibre has $12N$ names. One may
identify the white chamber indices by the first colour. Only the
other three colour permutations need be specified, on one step
of each corresponding path. All newly inserted transports are
identity in these coordinates.

Given the projection, contract the new trees and remove their
remaining internal edges. The original edge roles and orientations
recover the four matchings and hence the flag table, up to isomorphism.
This uses arbitrary fibre names, since following the paths identifies
their endpoints. A projection to that fixed base is determined by
the image of one name, with at most 174 choices. This proves the
first inequality in (2) without any marking loss exponential in $N$.

## Keeping exactly two more returns than one sixth of the index

For the second inequality start from the
[universal partial matching](an-involution-and-short-cycles-in-the-universal-twisted-square.md).
Use its $B,Z$ and set
$$
           D=BZ,\qquad Y=DBD^{-1}.
$$
Then $D^2=YDZ$ and $Y^{-1}Z=BZBZ^{-1}BZ$ is a cyclic shift of
the third word. For any mixed input with $\langle Y,Z\rangle$
transitive and
$$
              c(Y)+c(Z)+c(Y^{-1}Z)=d+2                         \tag{3}
$$
on $d$ names, the filled group is
$$
             \langle x_i\mid x_i x_{Di}=x_{Zi}\rangle .          \tag{4}
$$
Indeed in the free mother take the basis $D,Z$, adding $Y$ with
the sole relation $D^2=YDZ$. Before imposing any returns one defines
$Y=D^2 Z^{-1}D^{-1}=DBD^{-1}$ with $B=DZ^{-1}$ even in the
free group. The $B$ returns are the $Y$ returns up to access paths,
and they already kill all conjugates of $B^2$. The third family
can therefore use $Y^{-1}Z$. By (3) the three families on
$Y,Z,Y^{-1}Z$ kill all loops in the coefficient graph by
[tree elimination](universal-extensions-of-one-symmetric-action-in-the-cubic-mother.md#one-unknown-permutation).
This leaves precisely (4) on the $D$ steps.

The partial matching construction gives (3) and trivial (4).
It starts with $360N$ names and $108N$ transpositions of $Z$.
Each of its $f$ insertions creates a new $B$ fixed point and
changes one distinct $Z$ transposition to a triple. Thus our
two substitutions give total size
$$
         360N+f+16(108N-f)+15 f=2088N .
$$
Each adds three third-word circuits. Condition (3) remains an
equality of counts. Indeed the transposition substitution adds
eight $B$ cycles and five $Z$ cycles. The fixed-point substitution
adds seven $B$ cycles and five $Z$ cycles. Thus at size $6r$ there
are exactly $r+2$ returns. Recording finitely many local roles per
name suffices to undo both substitutions, which gives the second
bound in (2) with the inverse cost of the partial matching theorem.

Conversely, on a pass with $r+2$ returns the coefficient pair
$Y,Z$ must be transitive. To see this, first fill just the $b,z$
returns. The remaining group has rank $3r-2r+1=r+1$ and is free,
by the edge and vertex calculation above. On each $Y,Z$ orbit
the sum modulo two of the $Y^{-1}Z$ circuits is zero in the binary
abelianization. Indeed it uses each $Y$ and each $Z$
step there exactly once. Their pure circuits have been filled.
The disjoint row dependencies leave rank at most $r+2-o$ for
$o$ orbits, forcing $o=1$.

Thus (3) gives (4) and the [common full cycle](seven-block-lifts-of-the-twisted-square.md#the-block-action-and-its-first-returns)
permits numbering $Y,Z$ as prefixes. Use the
[three-block transfer](a-twisted-square-in-the-three-block-mother-action.md)
and its [inverse](reading-the-twisted-square-error-around-its-cycles.md#forgetting-the-names)
on each class, choosing one numbering. The recovered triple
$D,Y,Z$ gives $B=DZ^{-1}$, proving the stated bound on $V_r$.

[Free words, both phase tables, the five-block action and the
174-block projection](verify_modular_single_return.py)
