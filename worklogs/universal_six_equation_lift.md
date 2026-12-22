# A universal fixed pair in the balanced involution test

Take exactly the [six-equation lists](six_equation_lift.md#the-three-permutations-in-the-flag-mother)
$A,B$ on $12m$ sites with $\tau=(1\ \cdots\ m)$.
They are fixed by $m$ alone. The two long cycles have chunks
$(0_i,1_i,2_i,3_i)$ and $(0_i,6_i)$ in $\tau$ order.
The other cycles at index $i$ have the types
$$
\begin{array}{ll}
 A:&(4\,5\,6),\quad (7\,8\,9),\quad(10\,11),\\
 B:&(1\,7\,11\,5),\quad(2\,9),\quad(3\,4\,10\,8).
\end{array}
$$
Here $A,B$ are compatible and both have $3m+1$ cycles. We vary only
the third permutation $C$, a perfect matching. All products act
rightmost first.

Choose two permutations $T,U$ on the $m$ indices and put
$$
                V=TU,\qquad G=UT^{-1},\qquad W=G^{-1}.
$$
In a row of the following table pair slot $j_i$ with slot $k_{\pi i}$.

| $j$ | $k$ | $\pi$ |
|---|---|---|
| 0 | 4 | $U$ |
| 1 | 9 | $V$ |
| 2 | 10 | $W$ |
| 3 | 11 | $W$ |
| 5 | 8 | $G$ |
| 6 | 7 | $T$ |

Write $J_m$ for the number of distinct such $C$ passing the
[balanced involution test](balancing-the-free-involution-by-erasing-a-tree.md).
Require also that the graph joining any two unpinned letters in
a common matching equation be connected, pinning the two long
cycles. No individual letters can initially be identified by
cancelling an already equal coordinate, even after closing equality
of ordered products transitively.

For an absolute $K$,
$$
 \boxed{
         J_m\le 576m\,S_{24m},\qquad
         S_N\le K^N \max_{360N\le m<420N} J_m .}                \tag{1}
$$
Thus both growth questions reduce to the same fixed pair at each
size and the displayed six types of matching edges. In the second
bound one can even count matchings with a prescribed last transport
$T$ and a prescribed $V^{-1}GU$, taking a maximum over these two
prescriptions.

## The exact permutation test

Define
$$
              S=T^{-1}U,\qquad F=V^{-1}GU,\qquad e=F^{-1}T .
$$
Then
$$
          F=U^{-1}T^{-1}UT^{-1}U=U^{-1}S^2,
          \qquad S^2=T S F .                                   \tag{2}
$$
The matching is counted by $J_m$ exactly when
$$
\begin{gathered}
 F^{-1},e\preceq\tau,\qquad
                 \langle T,F\rangle\ \text{transitive},\\
        \langle d_i\mid d_i d_{S i}=d_{F i}\ (1\le i\le m)\rangle=1,
                                                               \tag{3}
\end{gathered}
$$
where $\preceq$ means a prefix in transposition length.
In particular, for fixed $T,F$ satisfying the first line, every
solution $S$ of (2) passing the last line gives a distinct matching
by taking $U=TS$. Conversely the matching reads $U,T$ in rows one
and six and hence recovers $S,F$.

### The two compatibility conditions

On the short $A$ cycles reindex by $U,V,W$, respectively, using
these as the maps from new names to old. In the table order the
six transports now become
$$
                   1,\quad 1,\quad 1,\quad 1,\quad F,\quad 1.
$$
In particular $V^{-1}TU=1$. The first three rows attach all short
cycles to the long one in a tree. Contract these edges by splicing
orders. As in the [list calculation](six_equation_lift.md#the-three-permutations-in-the-flag-mother),
the new order has chunks $5_i,6_i,7_i,8_i,11_i,3_i$.
Delete the adjacent chords $(6_i,7_i)$ and $(11_i,3_i)$.
The only remaining chords are $(5_i,8_{F i})$.

On the short $B$ cycles use the maps $L=T e^{-1}=F$, $M=VL$,
$N=U$. This time the transports become
$$
              1,\quad 1,\quad 1,\quad e,\quad e^{-1},\quad e .
$$
Indeed $M=VF=GU$ and $W=N M^{-1}$, while $WU=T$,
$N^{-1}GL=T^{-1}F=e^{-1}$, and $L^{-1}T=e$.
Contract rows one, six and two as a tree. The resulting chunks are
$10_i,8_i,3_i,11_{ei},5_{ei},2_{ei}$.
Within each chunk delete the nested adjacent pairs
$(3_i,11_{ei})$ and $(8_i,5_{ei})$. The remaining chords are
$(2_i,10_i)$.

In both cases the contractions preserve the cycle count of the
rotation times the matching by first return. Each adjacent chord
deletion subtracts one from that count. Compatibility therefore
requires $m+1$ cycles on the last $2m$ sites and is sufficient
there too, since the trees gave transitivity. On chunks
$u_i,v_i$ with matching $u_i\leftrightarrow v_{P i}$ the cycle
count is $c(\tau P)+c(P)$, by following the matching then the
rotation on the two types separately. It equals $m+1$ exactly
when $P^{-1}\preceq\tau$. For the two remaining orders take
$P=F$ and $P=e^{-1}$, respectively. This proves the prefix test.

### The noncommutative rows

Use the same names for short cycle letters as in the
[six-row elimination](six_equation_lift.md#group-elimination).
The equations are
$$
\begin{aligned}
  1&=x_{Ui}c_{Ui},&
  z_i&=y_{Vi}b_{Vi},&
  b_i&=w_{Wi}c_{Wi},\\
  c_i&=w_{Wi}z_{Wi},&
  x_i z_i&=y_{Gi}c_{Gi},&
  x_i&=y_{Ti}z_{Ti}.
\end{aligned}
$$
The third and fourth give $b_i=c_i z_{Wi}^{-1}c_{Wi}$. The fifth
at $Wi$ and first at $U^{-1}Wi$ give
$$
                  y_i c_i = c_{Wi}^{-1} z_{Wi} .
$$
Thus $y_i b_i=1$, and the second forces $z_i=1$ for every $i$.
We recover $x_i=c_i^{-1}$, $b_i=y_i^{-1}$,
$w_{Wi}=c_i$ and $y_i=c_{T^{-1}i}^{-1}$. The remaining condition
is exactly
$$
                   c_{T^{-1}i}=c_i c_{Wi}.
$$
At $i=USj$, its three indices are $UFj, USj,Uj$,
respectively, since $T^{-1}US=S^2=UF$ and $WUS=TS=U$.
Put $d_j=c_{Uj}^{-1}$. The inverse of the last equation then
reads $d_{Fj}=d_j d_{Sj}$. Every substitution is reversible.


### Connectedness and initial equalities

After removing the pinned letters, row one joins $x_i,c_i$.
Row five joins $x_i,z_i$ to $y_{Gi},c_{Gi}$, and row six joins
$x_i$ to $y_{Ti},z_{Ti}$. Rows two and three attach all $b,w$
letters. Hence each orbit of $G,T$ gives a connected graph of
letters. Conversely all transports preserve these orbits because
$\langle G,T\rangle=\langle S,T\rangle$. This last group contains
$F=S^{-1}T^{-1}S^2$.

If the group test in (3) holds, every binary function $f$ constant
on the orbits of $T,F$ is also constant under $S$. In fact the
assignment $d_i=f_i+f_{S i}$ is a solution, since
$$
 d_i+d_{S i}=f_i+f_{S^2 i}=f_{F i}+f_{S F i}=d_{F i}.
$$
Thus the orbit partitions agree and connectedness says exactly
that $T,F$ are transitive together.

No matching row has a repeated coordinate. Among formal ordered
products the only repeated one is at the $0_i$, where both letters
are pinned. Its mates $x_{Ui}c_{Ui}$ are mutually disjoint in
each coordinate. Hence taking the transitive closure of product
equalities supplies no first cancellation. This proves the
assertion on initial identifications for the whole family.

## The two counting directions

For the first inequality of (1) the fixed $A,B$ have
$c(A)+c(B)-2=6m$ and $C$ has $6m$ pairs.
The [balanced bound](balancing-the-free-involution-by-erasing-a-tree.md)
applies directly at this fixed numerical input, so all the counted
matchings together cost at most $96(6m) S_{4(6m)}$.

For the second inequality take a pair $Y,Z$ attaining a nonzero
maximum $k_m$ in the
[universal pure square theorem](universality-of-the-pure-twisted-square-in-the-flag-mother.md).
It is transitive, and $Y,Z$ are prefixes of a common full cycle.
In particular
$$
               c(Y)+c(Z)+c(Z^{-1}Y)=m+2.
$$
Indeed the triangle inequality through the full cycle bounds
$|Z^{-1}Y|$ by $2(m-1)-|Z|-|Y|$, and transitivity gives the
reverse bound by the permutation cycle inequality.
The pair $Z^{-1},Z^{-1}Y$ is therefore also transitive and plane,
since $(Z^{-1})^{-1}(Z^{-1}Y)=Y$. Apply the
[common full cycle construction](a-full-clock-for-the-unrestricted-nine-comparison-count.md#construct-the-clock-using-transpositions)
to this pair. Rename once, sending that full cycle to $\tau$.
This depends only on $Y,Z$ and precedes any choice of solution.

In these names put $T=Y$ and $F=Z$. Each solution $S$ counted
in the pure square theorem satisfies (2) and (3), including the
two prefixes just obtained. It gives a distinct $C$ because
$U=TS$. We have $k_m\le J_m$ even with these two fixed prescriptions
for the constructed matchings. Substitution in the upper transfer
of the pure square theorem proves (1).

[Checks of both transfers and the exact equations](verify_universal_six_equation_lift.py).
