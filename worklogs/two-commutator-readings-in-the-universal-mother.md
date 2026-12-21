# Two commutator readings by the lengths of the coefficient cycles

Work in the [involution chart](an-involution-and-short-cycles-in-the-universal-twisted-square.md)
with the conventions of [the centralizer propagation argument](six-commutator-readings-in-the-universal-mother.md).
Products act rightmost first. Fix $Y^2=1$ and $Z$ transitive jointly
with $Y$ on $n$ names. Suppose the shortest and longest cycles of
$Z$ have lengths $p$ and $q$. For any nonempty family $\mathcal B$
of involutions satisfying $BYB=ZBZ^{-1}$, write
$$
 x_B=YB,\qquad [x,y]=x^{-1}y^{-1}xy,\qquad
 K=\max_{D\in\mathcal B}|\{[x_D,x_B]:B\in\mathcal B\}|.
$$
Then
$$
                  |\mathcal B|\le n^{2p} K^{q-1}.              \tag{1}
$$
If $Y$ fixes a point, the exponent of $n$ may be replaced by $p$.
In particular, two readings suffice throughout the universal chart
where $q\le3$. If both 2- and 3-cycles occur, the factor in front
of $K^2$ is at most $n^4$, or $n^2$ with a fixed point of $Y$.
No rank hypothesis or bound on the order of $Z$ is needed.

## Propagation

For completeness, if a group $H$ centralizes all changes $M=CB$
of a current subfamily, choose a reference $D$ in that subfamily.
Within any fixed reading $[x_D,x_B]=(DYB)^2$, the changes centralize
$$
                    \langle H,x_D,Z^{-1}HZ\rangle .
$$
Equality of readings gives equality of the conjugates by $x_B$
and $x_C$. Hence $x_C x_B^{-1}=Y M Y$ commutes with $x_D$, and
so does $M$ since $Y$ inverts $x_D$. For $h\in H$ we have
$g=BhB=DhD$ because $DB$ is an old change. Now $g$ commutes
with $M$ since $B$ inverts $M$, and $YgY=x_D h x_D^{-1}$ does
too. Thus $g$ commutes with
$$
                 M^{-1}Y M Y=B Z M Z^{-1}B
$$
by the two root equations, so $h$ commutes with $Z M Z^{-1}$.

Start at $H=1$ and take a largest fibre at each step, losing a factor
at most $K$ each time. For $q\ge2$, after $q-1$ steps the remaining
changes commute with
$$
           Z^{-j}x_D Z^j,\qquad 0\le j\le q-2,
$$
where $D$ is the first reference. It need not survive. For $q=1$
we take no steps and choose $D$ arbitrarily.

## The orbit bound

Write $D_j=Z^{-j}D Z^j$ for $-1\le j\le q-2$. Since
$Y=D Z D Z^{-1}D$, the group $\langle D,Z\rangle$ is transitive.
Also $x_D=D_0 D_{-1}$, so the supplied conjugates are consecutive
products $D_jD_{j-1}$. These generate the group $E$ of all even
words on the listed involutions, by telescoping. The latter has
index at most two in $G=\langle D_{-1},D_0,\ldots,D_{q-2}\rangle$.

Color each name by its $G$-orbit. For any $D$ edge $u\to v$, the
names $Z^{-j}u$ and $Z^{-j}v$ have equal color for every listed
$j$. The $q$ consecutive values of $j$ visit the entire $Z$-cycle
at each end, even if the lengths differ. Thus the **sets** of colors
on those two cycles agree. Transitivity of $D,Z$ makes that set the
same on every $Z$-cycle. In particular every color occurs on a
shortest cycle. This bounds the number of $G$-orbits by $p$ and
the number of $E$-orbits by $2p$.

If $Y$ fixes a point, so does its conjugate $D$. On the $Z$-cycle
of a $D$-fixed point, every site is fixed by at least one listed
$D_j$. Every $G$-orbit therefore contains such a site. Starting at
it, a word of odd length may be made even by appending that fixing
generator on the right. Hence $G$- and $E$-orbits coincide.

Fix a member of the last fibre. Every other member is read from
its change against this one. The change commutes with $E$, so giving
one image per $E$-orbit determines all images by following the
generator arrows. This proves (1).

[Checks of the reduced list of readings and the two orbit bounds](verify_two_readings.py).

For the [universal restricted inventory](six-commutator-readings-in-the-universal-mother.md#what-has-to-be-counted-for-the-sphere-problem)
this gives $k_n\le b_n\le n^6 k_n^2$ and hence
$$
  k_n\le48n S_{6n},\qquad
  S_N\le C^N \max_{360N\le n<420N} k_n^2.
$$
The same conclusions hold for any smaller alphabet of matchings
that retains the forward transfer, since the reference choices
stay in the current family.
