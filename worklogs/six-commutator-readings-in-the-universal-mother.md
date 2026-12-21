# Six commutator readings in the universal mother

Take the [universal involution action](an-involution-and-short-cycles-in-the-universal-twisted-square.md)
of the flag mother $\Gamma=A_4*_{C_3}S_3$. Use rightmost-first
permutations and $[x,y]=x^{-1}y^{-1}xy$. Fix $Y^2=1,Z^d=1$
on $n$ names with $\langle Y,Z\rangle$ transitive. Take any
nonempty family $\mathcal B$ of involutions satisfying
$$
                           BYB=ZBZ^{-1}.
$$
Write $x_B=YB$. The readings with reference $D$ are
$$
             [x_D,x_B]=(DYB)^2,\qquad B\in\mathcal B.
$$
Put $K$ equal to the **largest number of distinct values in one
row**, with $D$ also chosen from $\mathcal B$. If $l$ is the
greatest common divisor of the cycle lengths of $Z$, then
$$
           K\ \le\ |\mathcal B|\ \le\ n^{2l}K^d.                \tag{1}
$$
One can replace $2l$ by $l$ if $Y$ has a fixed point.
In particular, the universal case has $d=6$ and $l\le 3$,
with $l=1$ if both lengths occur. The bound has a fixed power
of $K$ in place of the [iterated logarithm for general sets](commutator-counts-on-successive-orbits-of-the-mother.md).
It uses the equation on involutions and coefficient transitivity.
No restriction on the support or order of a commutator is needed.

## Centralizers grow under a single reading

For a nonempty current subfamily $\mathcal A$ let $H$ be any
group centralizing **every** change $M=CB$, $B,C\in\mathcal A$.
Choose $D\in\mathcal A$. In any nonempty class with fixed reading
$[x_D,x_B]$, the changes centralize
$$
                        \langle H,x_D,Z^{-1}H Z\rangle .       \tag{2}
$$
Indeed, equality of readings means equality of
$x_B^{-1}x_D x_B$ and $x_C^{-1}x_D x_C$. Hence $x_C x_B^{-1}
=Y M Y$ commutes with $x_D$. Since $Y x_D Y=x_D^{-1}$,
$M$ commutes with $x_D$ as well.

For $h\in H$ put $g=B h B=D h D$, using commutation with
$DB$ in the **old** family. The relation $B M B=M^{-1}$
shows that $M$ commutes with $g$. It commutes also with
$YgY=x_D h x_D^{-1}$ by the preceding paragraph.
Consequently $g$ commutes with $M^{-1}Y M Y$. But
$$
             B Z M Z^{-1} B = B(CYC)(BYB)B=M^{-1}Y M Y.
$$
Conjugating by $B$ gives $[h,Z M Z^{-1}]=1$, proving (2).
In particular the reference need not lie in the selected class.
It does have to be a member of the old family.

## Completion in at most $d$ steps

Start with $H=1$ and apply (2) successively to largest classes
of readings. The resulting size is at least $|\mathcal B|/K^d$.
If $D$ was the very first reference, every remaining change
centralizes all $Z^{-i} x_D Z^i$ for $0\le i<d$. From
$x_D^2=Y Z Y x_D Z^{-1}$ we have
$$
                     Z^{-1}x_D^2 Z x_D^{-1}=Z^{-1}Y Z Y.
$$
Thus these changes centralize the subgroup
$$
      E=\langle Y_{i+1}Y_i : i\bmod d\rangle,\qquad
      Y_i=Z^{-i}Y Z^i .
$$
Consecutive products give every $Y_jY_i$ by telescoping. The
subgroup is normalized by $Z$ and by $Y=Y_0$ since each
$Y_0 Y_jY_i Y_0$ is a product of two such pairs. The quotient
of $\langle Y,Z\rangle$ by $E$ is abelian with generators of
orders dividing $2,d$ respectively. In particular $E$ has
index at most $2d$. In fact $E$ is exactly the derived subgroup
of $\langle Y,Z\rangle$, since its displayed generators are
conjugates of the commutator $[Z,Y]$.

On the set of $E$-orbits the induced group is abelian and
transitive, so acts regularly. Indeed an element fixing one
orbit fixes all of them by commutation with the transitive
action. The order of the induced $Z$ therefore divides every
$Z$-cycle length on the original names, and the induced $Y$
is trivial if $Y$ has a fixed point. This gives at most $2l$
orbits, or $l$ in the indicated case.

Choose any one final matching $B$. Every other one is $MB$
where $M$ commutes with $E$. Specify the image under $M$ of
one point in each orbit. Following the generator arrows of
the $E$ Schreier graph fixes the entire map, proving (1).
Equivalently, a decision tree of depth $d$ with at most $K$
children at each node leaves at most $n^{2l}$ possibilities
per leaf. References at later nodes may depend on earlier
answers.

## What has to be counted for the sphere problem

Take the prescribed common prefixes $Y,Z$, cycle lengths of
$BZ$ and full trivial-group test in the universal action.
Write $b_n$ for the maximum passing family size as there, and
$k_n$ for the maximum single row size using passing matchings
for both indices, taking zero for empty inventories. Then
$$
 k_n\le b_n\le n^6 k_n^6,\qquad
 k_n\le 48n S_{6n},\qquad
 S_N\le C^N \max_{360N\le n<420N} k_n^6.
$$
The polynomial factor of the last estimate is absorbed in $C^N$.
Thus a uniform exponential estimate on these rows is equivalent
to the unrestricted one. Unbounded normalized log count on a
sequence of rows also transfers in either direction. Establishing
either growth estimate still requires a bound on the rows.

For each fixed passing $D$ the row is equivalently the list of
conjugates of $x_D$ by the individual $x_B$, without closing
that list to a subgroup. In the
[coupled square coordinates](two-coupled-squares-for-products-in-the-involution-chart.md)
it is the image of $R=BD$ under $R\mapsto R^{-1}Z R Z^{-1}R^{-1}$.
Equality of two entries in that one row is exactly
$CB\in C_{S_n}(YD)$. This explains why the centralizer calculation
can work before the individual roots are reconstructed.

[Centralizer and successive conjugation checks](verify_short_commutator.py).
