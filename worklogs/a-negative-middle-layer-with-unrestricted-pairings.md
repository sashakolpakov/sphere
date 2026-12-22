# A negative middle layer with unrestricted pairings of noncrossing chords

Use rightmost-first products. Let $d=2m+1$, $C$ a full cycle on $d$
sites, $H$ any reflection with $H C H=C^{-1}$ and $K=H C$.
Take $m=2k$. Choose any noncrossing matching $J$ on the
$4k+1$ sites with one fixed site, so $c(CJ)=2k+1$.
Choose involutions $A,B$, each with one fixed site, satisfying
$$
                         B A=J.                                \tag{1}
$$
Equivalently pair up the $2k$ chords of $J$ in **any** manner.
Use either matching of endpoints across each pair of chords for
$B$, the other for $A$. Fix the remaining site in both. Indeed
$A,B$ commute by (1), and $B$ must exchange whole $J$ pairs
since its fixed point and that of $A$ have to be the unique
fixed point of $J$. There are $(2k)!/k!$ initial choices.
Set
$$
          a=o(K,A)-1,\qquad b=o(H,B)-1,\qquad a+b=k,           \tag{2}
$$
where $o$ counts joint orbits. Give $u$ inverse values across each
$K$ and $A$ pair, and $v$ inverse values across each $H$ and $B$
pair. Set the values at fixed sites of the respective permutations
to one. Each alternating circuit contributes a free variable and
the path contributes none. Require that in every group
$$
               v_i u_i v_{J i} u_{J i}=1\quad(\text{all }i)         \tag{3}
$$
forces $u=v=1$. These give just $k$ cyclic words on $a+b$ variables.
Indeed write $j=J i$, $x=B i$, $y=B j$. Then
$u_x=u_j^{-1},u_y=u_i^{-1},v_x=v_i^{-1},v_y=v_j^{-1}$.
Consequently the word for the other chord $(x,y)$ is the inverse
up to cyclic shift. **Keep both rows for the transfer**.

At fixed $C,H,J$, the number of different passing $B$'s is at most
$$
                       L^d S_{20d}
$$
for an absolute $L$. This differs from the [three-layer reflection
case](commutator-layers-without-a-tree-condition.md). The return $J$
consists of $2k$ independent pairs and one fixed point.

### Proof

Use the direct two-vertex walk proof of the cited layer result.
Retain its first and third layers as in the reflection case. Explicitly,
put $G=C H$, choose minimal conjugators $X K X^{-1}=A$,
$Y H Y^{-1}=B$ of lengths $m-a,m-b$ by the path and cycle rule
there, and use layers
$$
              (G,C X C^{-1}),\qquad (H,H Y H).
$$
Use the rotation with first, middle and third layers in descending
order, with the same $S^-,S^+,T^+,T^-$ slots. In the middle take
$a_2=C$. For the fixed point $z$ of $J$ use the two-letter row
$h_z^{-1}h_{C z}$, and for each
transposition $(i,j)$ of $J$ insert just one row
$$
                     h_i^{-1}h_{C i}h_j^{-1}h_{C j}.
$$
Mark its occurrences as $S_i^+,T_{C i}^+,S_j^+,T_{C j}^+$. The fixed row has the corresponding two plus roles,
so the deleted slots are precisely the minus roles. The only change to the group of the cited three-layer
factorization is that the middle row now requires (3), since
$h_i^{-1}h_{C i}=v_i u_i$. Consequently the group of the whole
walk system is the one stated here, after pinning one edge.

On the left this only deletes a parallel copy of each middle
edge and its digon. The graph stays connected. Its circuit equality
is unchanged as $G C H=1$ and the $a$ lengths sum to $2d-2$.
On the right the unchanged layers have their usual short circuits
and their transitions by the commutators. Each site has a middle
$S$ role and middle $T$ role, in that order. The right turns are
$$
                        S_i^+\longleftrightarrow T_{CJ i}^+ .
$$
The middle transition from the preceding layer to the next is
$C J$. A traversal from a middle $T$ role goes to a middle
$S$ role and rotates back to a middle $T$ role, giving
$c(CJ)=2k+1$ further circuits.
The third and first commutators in that order multiply to
$B A C^{-1}=J C^{-1}$, giving identity on the across-layer return.
There are thus
$$
 2(d-m+a)+2(d-m+b)+1+2k+d=4d+2
$$
right circuits. With $d$ vertices and $5d$ edges this gives
the plane equality. The right graph is connected since any function
constant on its components solves the walk rows additively.

There are $10d$ occurrences, hence the
[single-walk bound](a-single-walk-group-in-the-three-layer-action.md)
applies. Time and role markings and the original orientation of each
walk cost at most exponential. They recover $C,H,X,Y,J$, hence $B$.
The specified full $C$ costs at most $d$ for restoring the numerical
names. This proves the count bound.

[Checks of the two rotation counts and the paired words](verify_free_negative_middle.py).
