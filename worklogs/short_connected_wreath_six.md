# Connected coefficients and one fixed alternating wreath image

In the [twelve-block mother](solvable-restriction-and-alternating-kernels-on-twelve-blocks.md)
$\mathcal M=\langle a,b,c\mid c^2=1\rangle$ keep the fixed restriction
to $\Delta=\langle a,b\rangle$ and the same six transports on $c$.
Products act rightmost first. We can impose generation of the full
alternating group by the two coefficients alone and still distinguish
all the normal kernels.

On $m\ge7$ names with $\gcd(m,6)=1$ take the clock
$\tau=(0\,1\,\ldots\,m-1)$. Choose $T,F,S$ satisfying
$$
\begin{gathered}
 \langle T,F\rangle=A_m,\qquad
 F^{-1},F^{-1}T\preceq\tau,\qquad F^2=(0\,1\,2),\\
 S^2=TSF,\qquad
 \langle d_i\mid d_i d_{Si}=d_{Fi}\rangle=1.                   \tag{1}
\end{gathered}
$$
Use $U=TS$, $V=TU$, $G=UT^{-1}$ and $W=G^{-1}$ on the six
types of matching edges as in the [fixed lists](universal_six_equation_lift.md).

Let $J_m^{\rm conn}$ count the distinct kernels of $\mathcal M$
so obtained, and put it equal to zero at other sizes. The image of
$\Delta$ is $C_m^{12}\rtimes H$ with $H$ solvable of order $1152$.
The full image is $A_m^{12}\rtimes A_{12}$. Distinct triples
$T,F,S$ in (1) give distinct kernels. The graph on the unpinned
letters of the matching equations is connected. For an absolute
$K$ and $N\ge3$,
$$
 \boxed{
   J_m^{\rm conn}\le48 S_{24m},\qquad
   S_N\le K^N\max_{360N+4\le m<420N+7} J_m^{\rm conn}.}        \tag{2}
$$
In the second inequality one can use the maximum count at one
fixed $T,F$ at each $m$. One can also require $T$ to exchange
0 and 1 and contain one five-cycle, at most three four-cycles
and only two- and three-cycles otherwise.

## The fixed power suffices

In the [fixed image and kernel comparison](solvable-restriction-and-alternating-kernels-on-twelve-blocks.md)
use two words stabilizing block 6,
$$
                  x=ab^2c,\qquad y=a^{-1}cb^{-1}.
$$
Their transports there are $T,U$, since the paths are
$6\to7\to11\to5\to6$ and $6\to0\to4\to6$ and only the $c$
arrows transport nontrivially. The word
$w=y^{-1}x^{-1}yx^{-1}y$ gives $F=U^{-1}S^2$ on that block.
Take $v$ in the fixed subgroup acting by $\tau$ in block 6 alone.
Then $w^2vw^{-2}v^{-1}$ is isolated on block 6 and acts there by
$$
               (0\,1\,2)\tau(0\,1\,2)^{-1}\tau^{-1}=(0\,1\,3).
$$
Conjugation by $v$ gives connected triples, hence the whole
isolated $A_m$. These words in the mother work identically for
every triple at this $m$. The fixed subgroup gives the same
conclusion on every block. The even signs, quotient calculation
and centralizer argument of the kernel comparison now apply
unchanged. The connectedness assertion follows from the
[matching graph calculation](universal_six_equation_lift.md#connectedness-and-initial-equalities).
The first inequality of (2) uses the same 48 readings as the kernel
comparison.

## Two local extensions preserving the group

Temporarily use any numerical names. We keep the square and group
conditions in (1), transitivity of $T,F$ and the cycle equality
$$
        c(T)+c(F)+c(E)=n+2,\qquad E=F^{-1}T
$$
on the current $n$ names. The choice of a simultaneous clock can
be deferred. Each extension uses new names fixed in the old
permutations. We use $T=S^2 F^{-1} S^{-1}$ throughout.

**Lengthening a cycle at a fixed site.** Choose a fixed point $i$
of $F$ and put $r=Si$. These are distinct on a transitive input
of size greater than one, since otherwise $T$ would fix $i$ too.
For a fresh $v$ and $s=(r\,v)$ set
$$
           S'=S s,\qquad F'=s F s,\qquad T'=T s.                 \tag{3}
$$
The formula for $T'$ follows by expanding the square and using
$Tr=S^2i=Sr$. This inserts $v$ after $r$ in both $S,T$, and $F'$
fixes both $i,r$. The row at $i$ still kills $d_r$, and the new
row at $r$ kills $d_v$. With $v$ replacing $r$ in the remaining
rows, these are exactly the old conditions. In detail the row at
$v$ takes the former row at $r$, with the old letter at $r$ and
its replacement both one. The assignments therefore correspond
over every group.

Conjugating the new pair by $s$ gives $F$ with $v$ fixed and
$sT$ with $v$ inserted before $r$. This proves transitivity.
For $E'=(F')^{-1}T'$ we have
$$
           s E' s=F^{-1}sT=(F^{-1}r\,\,v) E ,
$$
where the transposition exchanges $F^{-1}r$ and $v$. Thus only
$c(F)$ increases, by one, preserving the cycle equality.

**Adding a triple.** Suppose $i,a=Si$ are both fixed by $F$.
Let $t=Sa$ and $u=St$, so $Ta=t$ and $Tt=u$.
On fresh $j,k,l$ set
$$
       S'=S(j\,k\,l),\qquad F'=F(a\,k\,j).
$$
Expanding gives $T'=(u\,l\,j)T(j\,k\,l)$. This inserts $l$
immediately after $t$ in $T$ and adds the cycle $(j\,k)$.
The row at $i$ kills $d_a$, the row at $l$ kills $d_j$, and the
rows at $j,k$ then kill $d_k,d_l$. The row at $a$ still kills
$d_t$. This again preserves the exact group.

The new $F'$ links the new $T'$ cycle to $a$, so transitivity
holds. The permutation $E'$ inserts $l$ after $t$ in $E$, then
$j$ before $a$, and fixes $k$. Indeed before left multiplication
by $(a\,j\,k)$ the permutation $F^{-1}T'$ has the inserted $l$
and the separate pair $(j\,k)$. Thus the three cycle counts each
increase by one, preserving the cycle equality.

Take any full clock for $F^{-1},E$. Insert $l$ just after $t$,
then insert $j,k$ in that order immediately before $a$. This
works for $(F')^{-1},E'$. For $E'$ each active insertion is beside
its prescribed neighbour. For $(F')^{-1}$ the former singleton
$a$ becomes the consecutive cycle $(a\,j\,k)$ and $l$ is fixed.

## Starting inputs

Take the actual inputs of the
[involution construction](an-involution-and-short-cycles-in-the-universal-twisted-square.md#insertion-i-throughout)
on $360N\le n<420N$ names, before maximizing over coefficients.
It gives $D^2=Y D Z$ with $Y=D B D^{-1}$ for an involution $B$.
Put
$$
                 T=Z^{-1},\qquad F=Y^{-1},\qquad S=D^{-1}.
$$
This inversion preserves the group condition. If the old letters
are $x_i$, take $d_i=x_{D^{-1}i}^{-1}$ and use
$Z D^{-2}=D^{-1}Y^{-1}$. It also preserves transitivity and the
cycle equality.

We need the following features of these inputs.

* The $T$ cycles have length two or three. $F$ is an even
  involution, having $180N$ transpositions.
* There are at least four distinct fixed points $i$ of $F$ such
  that the $Si$ lie in distinct three-cycles of $T$. Indeed the
  new names $h$ in that construction are fixed by $B$, giving
  $i=Dh$. There are already $6N$ insertions for the CD labels
  since each CD label occurs on two of the $12N$ paths of
  colour $b$. All insertions change distinct two-cycles of the
  old rotation to three-cycles. Conjugating the rotation by
  $B$ to obtain $Z$ preserves this assertion at the fixed
  names $h$.
* $c(S)$ is even. The four circuits in that construction have
  return lengths $2,2,2,3$ on $12N$ names of a shore. This
  gives $22N$ cycles and the insertions only lengthen cycles.

## Producing the prescribed power

Choose $b\in\{0,1,2,3\}$ such that $m=n+4+b$ is coprime to six,
possible in every four consecutive integers. Lengthen once at
each of $1+b$ different fixed points as above. This extends
$1+b$ different three-cycles of $T$ to four-cycles. Indeed at
each step the other designated points remain fixed under $F$:
the old fixed points remain fixed under conjugation by $(r\,v)$
if they differ from $r$, and $r$ itself is fixed afterwards if
it was fixed before. The other designated $S$ images are unchanged.

At the last such point $i$, both $i,a=Si$ are now fixed by $F$.
Choose a full clock for $F^{-1},E$ by the
[common clock construction](a-full-clock-for-the-unrestricted-nine-comparison-count.md#construct-the-clock-using-transpositions).
Add a triple at $i,a$ and extend the clock as above. This increases
the last four-cycle of $T$ to a five-cycle, since $t=Ta$.
It also gives a new pair $(j\,k)$ in $T$. Number the extended
clock from zero starting at $j$. Its initial segment $j,k,a$
becomes $0,1,2$ in exactly this order. The old $F$ was an
involution, so now $F^2=(0\,1\,2)$.

In the final permutations $F$ is even, $c(S)$ is odd and
$m$ is odd. Hence $S$ is even and the square forces $T$ even.
The set $I=\{0,1,2\}$ meets its translates under $T,F$ and
their inverses, since $F$ preserves it and $T$ exchanges 0 and 1.
Thus $gI$ meets $ghI$ for each such generator or inverse $h$
and every $g\in\langle T,F\rangle$. By transitivity the translates
cover all sites. The conjugates of $F^2$ therefore have connected
supports and generate $A_m$. This verifies (1).

## Counting back

From the final numerical matching read $T,F,S$. Mark the old and
new names involved in each local extension, including the order
of the extensions. There are at most seven added names and a bounded
number of such marks, costing $m^{O(1)}$. Reversing the explicit
changes recovers the old triple up to simultaneous naming, and
inverting gives the original pure square. Together with the
[inventory](universality-of-the-pure-twisted-square-in-the-flag-mother.md#inventory)
this proves the second bound in (2). Taking a maximum at one fixed
$T,F$ costs at most $16^m$, since $F^{-1},E$ are prefixes of the
same numerical clock and determine $T,F$.

## A free mother with a fixed surjective restriction

For the maximum at fixed $T,F$ one can count kernels directly
in the free group
$$
    \Gamma=\langle t,f,s\mid s^2=t s f\rangle
           =\langle s,f\rangle,\qquad \Delta'=\langle t,f\rangle.
$$
Here $\Delta'$ is free on $t,f$. Indeed $t=s^2 f^{-1}s^{-1}$,
so every nonzero reduced power of $t$ begins and ends with a
nonzero power of $s$. Alternation with nonzero powers of $f$
cannot yield the empty word.

For fixed $T,F$ in (1) the homomorphism
$\Delta'\to A_m$ given by $T,F$ is already onto. Count its
extensions to $\Gamma$ which satisfy the displayed group test.
Any two with equal kernel agree, since the induced isomorphism
of the images fixes $T,F$ and thus the whole group. Hence their
number is exactly the number of corresponding normal subgroups
of index $m!/2$ in $\Gamma$. The inequalities (2) hold also with
$J_m^{\rm conn}$ replaced by the maximum of this kernel count
over allowed $T,F$ at each $m$.

[Checks of the extensions and the forced clock segment](verify_short_connected_wreath_six.py).
