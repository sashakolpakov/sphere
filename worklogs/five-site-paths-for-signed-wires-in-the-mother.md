# Five-site paths for signed wires in the mother

Use the [paired wires](paired-wires-for-two-registrations-in-the-mother.md)
with slots $X=(0,1),\ Y_0=(2,4,3),\ Z_0=(5,7,6)$, ports
$A=07,B=14,C=26,D=35$ and **each wire between an $A,C$ port and
a $B,D$ port**. Preserve or reverse the indicated orders according to
its sign. Let $\mu$ pair the slots and $\pi$ be their rotations.
Require connectedness and $c(\pi\mu)=m+2$ on $m$ indices, where $c$
counts all cycles. Use the group
$$
             a_i=b_i c_i,\qquad
             \text{value at one end of a wire}
             =(\text{value at the other})^{\text{sign}}
$$
with port values $a_i,b_i,c_i,c_i$. Products of permutations act
rightmost first.

**Theorem.** Up to simultaneous renaming of indices, the number of
such inputs giving the trivial group is at most
$$
                              48 S_{30m}.
$$
This includes every signed ordered-fibre list in the paired-wire test.
The twisted-square reading has two involutions whose union consists
entirely of paths on five sites. Conversely, every passing square with that path condition
splits into passing wire systems plus a permutation joining them.
For connected wires the latter has at most $4^m$ choices.

## From the wires to the permutations

Within each index use four names $p,q,r,s$, with two copies of each
in the rotation graph. Identify slots as follows.
$$
\begin{array}{c|rrrr}
     & A & B & C & D\\\hline
\text{ordered slots}&P_q,P_p&Q_r,Q_s&P_r,P_s&Q_q,Q_p
\end{array}
$$
Write $\mu(P_u)=Q_{Fu}$. Then $F$ is a permutation commuting with
$I=(p\ q)(r\ s)$ repeated at all indices. Conversely any such $F$
gives the matching with all its signs.

Add one site $e$ per index. On the five sites take
$$
 I=(p\ q)(r\ s),\quad J=(q\ r)(s\ e),\quad
 Y=(p\ e)(q\ s),\quad H= F^{-1}\sqcup\sigma,\quad
 Z=JH,\quad K=IZ .
$$
Here $\sigma$ permutes the $e$ sites and will be chosen below.
Since $JIJ=IYI$ and $H$ commutes with $I$, we have
$ZIZ^{-1}=IYI$, equivalently $K^2=YKZ$. The union of $I,Y$
on every tile is the path $e,p,q,s,r$.

Use the [matching presentation](an-involution-and-short-cycles-in-the-universal-twisted-square.md).
The twisted-square group with words $w_i w_{Ki}=w_{Zi}$ has
$u_i=w_{Z^{-1}i}$ satisfying $u_{Ii}=u_i^{-1}$, with unit value at
fixed sites, and $u_i=u_{Zi}u_{ZIi}^{-1}$. At the site $H^{-1}j$
this reads $u_{H^{-1}j}=u_{Jj}u_{JIj}^{-1}$. Put
$u_p=x_i,u_r=y_i$ within index $i$. The two independent rows are
$$
                 u_{Fp}=x_i y_i^{-1},\qquad u_{Fr}=x_i^{-1}.
$$
In each slot $Q_j$ read $u_j$, and in $P_j$ read $u_{Fj}$.
The two ordered values on each port are inverses. The first values
at $A,B,C,D$ are now
$y_i x_i^{-1},y_i,x_i^{-1},x_i^{-1}$. Equality across the wires
is precisely the original presentation, with inverse substitutions
$x_i=c_i^{-1},y_i=b_i$. This works in arbitrary groups.

## Joining the two returns

On the four old sites set
$$
     L=(q\ r)F^{-1},\qquad M=R F^{-1},\quad R=(p\ q\ r\ s).
$$
Write $l$ for the first return of $L$ on the $s$ sites, $t$ for
that of $M$ on the $q$ sites, identified by their indices. Let $v$
be the total count of cycles of $L$ missing $s$ and of $M$ missing
$q$. Deleting the $e$ sites from $Z,YZ$ gives
$\sigma_s L,\sigma_q M$, since $YJ=(p\ e\ q\ r\ s)$. Every
deleted site has a successor outside that set. Consequently
$$
 c(Z)+c(YZ)=v+c(\sigma l)+c(\sigma t)
             \le v+m+c(l^{-1}t).                              \tag{1}
$$
The inequality is the triangle inequality in transposition length.
Equality holds for $\sigma=l^{-1}$.

In fact $c(\pi\mu)=v+c(l^{-1}t)$. To see this, first take a
rotation sending $Q_j$ to $P_{(q\ r)j}$ and $P_j$ to $Q_{Rj}$.
Following rotation and then the wire gives $L^{-1}$ on $Q$ and
$F^{-1}R$ on $P$. The return on $Q_s$ is $l^{-1}$ and that on $P_p$
is $t$, since $R$ conjugates $F^{-1}R$ to $M$ and takes $p$ to $q$.
Swapping the rotation outputs of $Q_s,P_p$ in every tile gives
exactly $\pi$, with cycles
$$
          (Q_r\ P_q),\quad(Q_q\ P_r\ Q_s),\quad(Q_p\ P_p\ P_s).
$$
The two returns now alternate, giving the claimed cycle count.
Taking $\sigma=l^{-1}$ in (1) therefore gives
$c(Y)+c(Z)+c(YZ)=5m+2$.

Connectedness of the slot graph implies that $I,Y,Z$ act transitively.
Indeed $I,Y$ connect each tile and $H=JZ$ supplies the wire links,
with $J$ acting within tiles. On a group pass, $Y,Z$ already act
transitively. For values $g_i$ constant on their joint orbits, take
$u_i=g_i^{-1}g_{Ii}$. These solve the matching equations since
$I Z I=Y I Z$. Hence $I$ preserves each orbit.

The [common cycle construction](realizing-selected-permutation-cycles-in-the-six-word-action.md)
gives a full cycle having $Y,Z$ as prefixes. Apply the
[three-block transfer](reading-the-twisted-square-error-around-its-cycles.md#relation-to-the-original-equation)
with its two prefixes $Y,K$ both equal to our $Y$ and its $D$ equal
to our $K$. The [inverse](reading-the-twisted-square-error-around-its-cycles.md#forgetting-the-names)
recovers $Y,Z,K$ up to simultaneous renaming in each of at most 48
colour and shore readings. There is no charge for a starting site,
since $I=KZ^{-1}$ and $Y$ recover the tiles, including the direction
of each path from the $I$-fixed end. Thus $J,H,F$ and all slots of
the matching are determined up to tile renaming. The transfer uses
$6\cdot5m$ tetrahedra.

## Converse and scope

Suppose $I,Y$ are involutions forming the indicated paths, with
$ZIZ^{-1}=IYI$, $Y,Z$ transitive and plane, and trivial matching
group. Recover $J$ as above. Then $H=JZ$ centralizes $I$, so splits
as $F^{-1}\sqcup\sigma$. The slot permutations $\pi,\mu$ give the matching group
by the substitutions above. Assign a value $g_V$ per component of
the slot graph. At each port take the inverse of the value at its
first slot times that at its second. These values solve the group
equations by the local rotations and the wire signs. Triviality
forces all three rotations of each tile to be in one component.
Thus the components are the components of the tiles linked by $F$.

Write $b$ for the number of these components. The two returns $l,t$
preserve each of them. Put $G=\sigma l,\ V=l^{-1}t$. Let $o$ count
orbits of $G,V$. Then $c(V)-o\ge b-1$. Indeed joining the cycles of
$V$ into those orbits takes $c(V)-o$ links. On identifying the cycles
in each tile component, the links must connect all $b$ components,
since $G$ links them as $\sigma$ does and $Y,Z$ are transitive.

The cycle inequality on each orbit gives
$$
 c(G)+c(GV)\le m+2o-c(V)\le m+c(V)-2(b-1).
$$
Plane equality for $Y,Z$ forces $c(\pi\mu)=v+c(V)\ge m+2b$.
The opposite inequality holds componentwise by the rotation count,
so every component is plane. The wire presentations are a free
product over these components, so each is trivial. For $b=1$ equality
in (1) puts $G^{-1}$ on a shortest interval from the identity to $V$.
Its restrictions on the cycles of $V$ are noncrossing prefixes, giving
the bound $4^m$.

Finally, on any passing wire system of the stated colours there are
only paths starting at $A$, continuing through $D,C$ segments and
ending at $B$. A closed chain of internal segments would add a
variable to the $m$ paths in the binary system of $m$ equations.
Thus every path has its signs anchored by the positive sign at its
$B$ end. This recovers the input permutation, function, fibre orders
and signs of the ordered-fibre test.

The [unrestricted signed pairing](paired-wires-for-two-registrations-in-the-mother.md#arbitrary-signed-pairings-of-the-four-ports)
allows wires within either colour and paths with both terminals of the
same type. Neither is asserted to have this five-site reading. One can
apply the reading after swapping $A,B$ and simultaneously reversing and
swapping $C,D$ at selected tiles if this gives the stated colours.
This is the slot symmetry $(0\ 1)(4\ 7)(2\ 5)(3\ 6)$, with
$b_i=a_i c_i^{-1}$ replacing $a_i=b_i c_i$. If these choices need to
be remembered, there are at most $2^m$ marks. An arbitrary signed
input need not admit such a recolouring. For example one tile with
positive $A$ to $C$ and $B$ to $D$ wires is connected, plane and
trivial, and both wires remain within a colour.

[Checks of signs, rotations, returns and inverses](verify_five_site_signed_wires.py)
