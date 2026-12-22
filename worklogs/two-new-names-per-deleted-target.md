# Two new names per deleted target

Keep the notation and hypotheses of the
[prefix test for restoring targets](restoring-deleted-targets-by-a-prefix-in-the-mother.md).
It suffices to use $s=n+2r$ in its lower-bound comparison
$$
                    N_{n,r}\le\binom{s}{n}144s\,S_{6s},
                         \qquad s\ge3 .
$$
The conditions on $J$ and the exact change of cycle deficit are
identical, including for disconnected input coefficients.

For each deleted row $j$ with original target $H=Zj$, extend $t$
by a fresh transposition $(a\ b)$ and insert $a$ into $Z$ between
$j$ and $H$, fixing $b$. With the extended permutations $t',Z'$
put $D'=t'Z'(t')^{-2}$. The old $D=tZt^{-2}$ arrow from $t^2j$
to $tH$ is now subdivided through $b,a$ in that order. This holds
at every deleted row simultaneously. The two new relations are
$$
                      x_b x_a=x_b,\qquad x_a x_b=x_H.
$$
They give exactly $x_a=1$ and $x_b=x_H$. This puts the desired
identity in the old row at $j$. Eliminating all the fresh letters
gives the modified group by free substitutions.

For comparison, the three-name construction has the same $Z'$
with an additional fixed $c$ at each deletion, and the same $D'$
with $c$ inserted after $a$. Its product $Z'D'$ therefore also
just inserts $c$ after $a$. All three first returns coincide with
the two-name construction. Removing these $r$ letters loses $r$
cycles of $Z'$ and no others, so the deficit and the orbit counts
agree. Marking the old subset again recovers $t,Z,D$ and the
deleted rows.

In particular if $t^3=1$, use the three-name version for the
[order-three exponential upper bound](order-three-solutions-of-the-universal-twisted-square.md).
The number of simultaneous classes of all admissible masked
inputs is exponential even with varying masks, varying coefficients
and the disconnected input option, provided the output is connected
at equality. Indeed the three-name version retains $(t')^3=1$,
and the old subset takes at most $2^{n+3r}$ choices. This also
bounds the number of partial systems $(t,P,Z|_{P^c})$ up to
simultaneous conjugation admitting **any** successful completion
of the unused targets to a permutation $Z$. Project the counted
systems onto these partial data.

[Checks of the two substitutions and their cycle counts](verify_two_name_targets.py).
