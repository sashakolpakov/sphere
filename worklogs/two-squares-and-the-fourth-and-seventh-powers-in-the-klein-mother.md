# Two squares and the fourth and seventh powers in the Klein mother

The [one-square test](one-square-and-a-full-wreath-image-in-the-klein-mother.md)
already gives a growth equivalence for the cubic equation. Here is a
different fixed quotient of the same mother with **two square orbits**
and both lifts allowed to move. It gives a reversible change to an
involution satisfying a power equation. In particular, inverse
actions on two equal blocks and products of length four versus
three still carry the unrestricted growth question.

Permutations act rightmost first. Products of labels are in
traversal order. An unlabelled coefficient used in a labelled
identity has all labels one.

## The comparison

On $m$ names fix a full cycle $F$, and two prefixes $P,D$ of $F$
where $D$ is a fixed-point-free involution. Here a prefix satisfies
$|P|+|P^{-1}F|=m-1$ with $|P|=m-c(P)$ and $c$ counting cycles.
Take the unknown $X$ subject to
$$
                 D X D=X^{-1},\qquad X^4 P=D P D X^3.            \tag{1}
$$
The group test asks that every lift of $X$ to a labelled permutation
satisfying (1), with both coefficients bare, have all labels one.
This is required over every target group.

One can even keep only the following inputs. Use two copies
$+i,-i$ of $m/2$ names, let $D$ interchange the two copies,
$P$ act by fixed $T,B$ respectively and $X$ act by $S,S^{-1}$
respectively. Then (1) and the group test are exactly
$$
\begin{aligned}
 S^4 T&=B S^3,\\
 \left\langle u_i\ \middle|\
    u_{T i} u_{S T i} u_{S^2 T i} u_{S^3 T i}
              =u_i u_{S i} u_{S^2 i}\right\rangle&=1 .           \tag{2}
\end{aligned}
$$
Indeed the first identity in (1) determines the labelled action
on the negative copy by inversion. The second identity there is
$S^{-4}B=T S^{-3}$, equivalent to the one on the positive copy,
also with labels. Assigning $u_i$ to the arrow of $S$ from $i$
gives precisely the displayed words.

For even $m$ let $N_m$ be the maximum over fixed $F,P,D$ of this
two-copy form of the count of passing $S$ in (2). Then for an
absolute $C$,
$$
\begin{aligned}
 N_m &\le 48(8m)^2 S_{16m},\\
 S_N &\le C^N\max_{\substack{360N+4\le s\le420N+5\\s\ {\rm even}}} N_{6s}.
\end{aligned}                                                    \tag{3}
$$
The first bound also holds for the number of passing $X$ at fixed
$F,P,D$ without the two-copy restriction. As elsewhere $S_N$
denotes the unmarked sphere count.

## The two-square action

Apply the [block test for the Klein mother](imprimitive-registrations-in-the-klein-square-mother.md#a-system-of-equations-over-the-symmetric-group)
$\langle a,z,h\mid a^2=z^2=(az)^2=1\rangle$. On eight blocks
$0,\ldots,7$ take
$$
  H=(0)(1\,2\,4)(3\,5\,7\,6),\qquad
  A i=i\mathbin{\mathrm{xor}}1,\qquad Z i=i\mathbin{\mathrm{xor}}2.
$$
Use $m$ names per block. The $H$ transports are identity except
for $F$ at the fixed block zero. On $A$ put $P$ on both
$4\to5$ and $6\to7$. On $Z$ put $D$ on both $4\to6$ and
$5\to7$. Use inverse transports in reverse and identity elsewhere.

Both pairs with $H$ are transitive on the blocks and hence on all
names by the full return $F$. For $H A$ the block cycles
$(0\,2\,5\,1),(3\,4\,7),(6)$ have returns $F P^{-1},1,P$.
For $H Z$ the cycles $(0\,4\,3\,2),(1\,5\,6),(7)$ have returns
$F D,1,D$. The two prefix conditions therefore give $2m+1$
cycles in all three rotations, including the lifted $H$.

Use the registration equal to identity over block zero, $X$ over
$(1\,2\,4)$ and $X'$ over $(3\,5\,7\,6)$. Pin at block zero.
The first line of the block equations gives these same three
values for the labelled registration, since all labels at block
zero agree along $F$ and one is pinned. At the first square
commutation gives $X^{-1}=(X')^{-1}X$, or $X'=X^2$.
At the second it gives
$$
                P X^{-2}D X=X^{-2}D X^2 P .                    \tag{4}
$$
These identities hold in the full labelled permutation group.
Writing $C_0=X^2 P X^{-2}$ and $C_1=X^2 P X^{-1}$, equation
(4) says $D C_0 D=C_1$. As $D^2=1$ it interchanges the two,
so inverts $C_0^{-1}C_1=X$. Substituting gives $D P D=X^4 P X^{-3}$.
The same substitution in reverse proves equivalence with (1).
Thus every passing $X$ gives a passing registration of these fixed
lifts. The [cost of forgetting the blocks](imprimitive-registrations-in-the-klein-square-mother.md#the-cost-of-forgetting-the-blocks)
with two squares proves the first bound of (3).

## Three positions per old name

Start with the named input of the one-square comparison on $s$
names. Denote its coefficients by $F_0,D_0,E_0$, with $F_0$ full
and $D_0,E_0^{-1}$ prefixes of $F_0$. Its conditions are
$$
         X_0^2=D_0^{-1} X_0 E_0,\qquad
      \langle v_i\mid v_i v_{X_0 i}=v_{E_0 i}\rangle=1.
$$
On $3s$ names $a_i,b_i,c_i$ use the table
$$
\begin{array}{c|ccc}
       &a_i& b_i&c_i\\ \hline
 T     &a_{E_0^{-1}i}&b_i&c_i\\
 B     &b_{D_0^{-1}i}&c_i&a_i\\
 S     &b_{X_0 i}&c_i&a_i .
\end{array}
$$
Use the two copies of (2), so $m=6s$. List the positive names
$a_i,c_i,b_i$ in triples along $F_0$, then their negative copies
in reverse order, to obtain $F$. The sign exchange $D$ pairs
nested positions. The positive part of $P$ is a prefix by the
hypothesis on $E_0^{-1}$. On the negative part the triples
$b_i,c_i,a_i$ occur in $F_0^{-1}$ order. The $B$ cycles replace
each index of $D_0^{-1}$ by its triple in that order, so they
are a prefix there. These disjoint intervals show $P,D$ are
both prefixes of $F$.

On the $a_i$ the permutation $S^4 T S^{-3}$ maps to
$b_{X_0^2 E_0^{-1} X_0^{-1}i}$. On $b_i,c_i$ it agrees with
$S$. Thus the equation of (2) is equivalent to the original
numerical equation. At each $b_i,c_i$ the first three letters
of the two products in (2) coincide and cancel. This kills
every $u_{b_i},u_{c_i}$ since $S^3$ permutes those two sets
separately. At $a_{E_0 i}$ the remaining equation is
$u_{a_i} u_{a_{X_0 i}}=u_{a_{E_0 i}}$. This proves the group
equivalence. The three fixed coefficients use no $X_0$, and
$S$ recovers $X_0$ on its $a_i$ arrows. The second bound of (3)
now follows from the one-square theorem.

## An involution and a commuting pair of powers

For any solution of (1), define
$$
       R=P D,\qquad V=D X^4,\qquad
       Y=D V,\qquad W=R^{-1} V R V.
$$
There is an equivalent problem with unknown involution $V$,
$$
                  [Y,W]=1,\qquad Y^7=W^4 .                     \tag{5}
$$
In fact $Y=X^4$ and $V R V=D X^4 P X^4=R X^7$, giving $W=X^7$.
Conversely take
$$
                             X=Y^2 W^{-1}.
$$
It has the stated fourth and seventh powers by (5). The
involution $V$ inverts both $Y$ and $W$, so $D=Y V$ also
inverts them. This proves $D X D=X^{-1}$ and reversing the
identity for $V R V$ gives the other equation. All substitutions
remain inverse for labelled solutions, keeping $P,D$ bare.
In particular the numerical sector $X^7=1$ amounts to
$$
                       V R=R V,\qquad (D V)^7=1.
$$
The labelled test in this sector still uses (5). Imposing
$W=1$ on the labels as well would weaken the test.

## Incidence in the numerical sector $X^7=1$

Here $V$ is fixed-point-free since it is conjugate to $D$
by a power of $X$. Write $v_i$ for its labels and $w_i$ for
those of $W$, whose numerical action is identity. Then
$$
 v_{Vi}=v_i^{-1},\qquad w_i=v_i v_{R i}^{-1},\qquad
 w_{Y i}=v_i^{-1} w_i v_i,\qquad
 \left(\prod_{j=0}^{l-1} v_{Y^j i}\right)^{7/l}=w_i^4,          \tag{6}
$$
where $l$ is the length of the $Y$ cycle at $i$. Indeed $V R V$
has label $v_i v_{R V i}$ and $R V=V R$ numerically. The last
two conditions read the labelled commutation and power identity.
Together (6) is the full group test in this sector.

Let $p$ be the number of pairs of $R$ cycles interchanged by $V$
and $a$ the number preserved individually. The $Y$ cycles all
come in pairs interchanged by $V$, since $V$ reverses them and
their lengths are odd. Let $q$ count these pairs. Select one
cycle in each pair of either kind. Define a $p$-by-$q$ matrix
$N$ by the number of sites of the selected $R$ cycle on the
selected $Y$ cycle minus the number on its mate.

The rational abelian nullity is $p-\mathrm{rank}(N)$. Indeed in
additive notation (6) gives $w_i=v_i-v_{R i}$, with $w$ constant
on each $Y$ cycle and $\sum v_i=(4l/7)w$ on that cycle. Therefore
$$
          \frac12\|w\|^2=\langle v,w\rangle=\frac47\|w\|^2.
$$
Thus $w=0$ over the rationals. The remaining $v$ are constant on
$R$ cycles and opposite on $V$ pairs. The self-paired $R$ cycles
give zero and the remaining sums are the equations of $N^{\mathsf T}$.

For $p=q$ the order of the abelianization, taken as zero when
infinite, is exactly
$$
                  2^a\,|\det N|^2\prod_{j=1}^q (7/l_j),         \tag{7}
$$
where $l_j$ are the selected $Y$ lengths. In particular a pass
in this case requires every $R$ cycle paired, every $Y$ cycle
of length seven and $N$ unimodular.

To prove (7) keep one coordinate per $V$ pair, extending by
negation at its mate. Let $\mathcal R v$ have entries $v_{R i}$
in these coordinates. For each selected $Y$ cycle use the column
taking value $1$ on it, $-1$ on its mate and zero elsewhere.
Write $E$ for the resulting matrix in the retained coordinates.
The additive version of (6) is precisely
$$
          (I-\mathcal R)v=E b,\qquad
          \operatorname{diag}(7/l_j) E^{\mathsf T} v=4 b
$$
for the $q$ selected values $b$ of $w$. This also holds over
arbitrary abelian groups since $w$ is opposite at $V$ mates
and all cycle relations follow from the selected ones.
On each pair of $R$ cycles choose representatives on the
selected cycle. In its difference rows replace one row by
their sum. The resulting $p$ sum equations are $N b=0$.
All the other rows there determine successive coordinates from
one initial value and $b$, with unit pivots. On each self-paired
$R$ cycle the signed shift has a single negative wrap after
choosing representatives on its first half. Its difference block
has determinant two. Finally the initial values of the $p$
paired cycles enter the $q$ last equations with coefficient
$\operatorname{diag}(7/l_j)N^{\mathsf T}$. Ordering the variables
as $b$, then differences and self-paired coordinates, then initial
values gives the asserted block determinant. The necessity in
(7) concerns the sector $p=q$ only. Neither this determinant
nor the rational calculation replaces the nonabelian test (6).

[Checks of the transports, two-copy substitution and exact incidence formula](verify_two_square_powers.py)
