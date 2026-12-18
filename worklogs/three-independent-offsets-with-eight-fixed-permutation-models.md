# Three independent offsets with all eight local permutation models fixed

For every $k,l\ge2$ there is a specified ordered list of eight connected planar permutation triples on $kl$ points with at least $k^2$ passing quaternion-kernel conjugacy classes realizing exactly those local models. The three registrations are arbitrary sites of a $k$-cycle. The only identifications among the resulting $(\mathbb Z/k)^3$ inputs are simultaneous shifts. In particular the bound concerns different simultaneous actions even after fixing the eight local isomorphism types. The [seven-relative-labellings formula](seven-relative-labellings-of-eight-planar-schreier-actions.md) applies to these same models.

## A quotient on four free letters

Use the [original cotree coordinates](a-balanced-free-basis-of-quaternion-return-words.md). Kill all upper returns except those whose indices lie in
$$
                \{0,1,4,5,6,8,9,13,16,18,21\}.
$$
The following pairs successively eliminate a unique occurrence of the indicated edge in its relator:

    (7,1) (3,17) (11,22) (22,11) (2,12) (23,10) (12,6)
    (14,23) (19,8) (17,4) (15,5) (10,9) (20,7)

The surviving cotree edges are $e_{13},e_{18},e_{19},e_{24}$. Set $u=e_{18}e_{13}$, $v=e_{18}$, $w=e_{24}e_{19}^{-1}$, $t=e_{19}$, an invertible change of free basis. Put $D=v^{-1}uwt$, $E=wtv^{-1}u$, $F=t^{-1}wt^2$. Free substitution gives the literal packet words.

| $h$ | first | second | third | product in order 0,2,1 |
|---:|:---|:---|:---|:---|
| 0 | $u$ | $t$ | 1 | $ut$ |
| 1 | 1 | $wtv^{-1}$ | $v$ | $vwtv^{-1}$ |
| 2 | $tv^{-1}u$ | 1 | $w$ | $tv^{-1}uw$ |
| 3 | $F$ | 1 | 1 | $F$ |
| 4 | 1 | $D$ | 1 | $D$ |
| 5 | 1 | $E$ | 1 | $E$ |
| 6 | $D$ | 1 | 1 | $D$ |
| 7 | $E$ | 1 | 1 | $E$ |

The [word verifier](verify_three_independent_packet_offsets.py) checks all thirteen primitive eliminations and the table.

## The three registrations and their group

On the $k$ base sites let $t$ advance by one, and $u,v,w$ act identically. In $F(t,u,v,w)$ let $H$ be the kernel of this cyclic action. Erasing all but the closing $t$-edge of the cyclic Schreier tree gives a free basis consisting of $t^k$ and one loop $u_i,v_i,w_i$ of each kind at each site. Choose arbitrary sites $i,j,s$, respectively, for the three kinds, allowing coincidences.

First kill $t^k$ and all the loops other than $u_i,v_j,w_s$. These are actual base peripheral returns since $t,u,v,w$ individually occur in the upper rows. Next kill the two base returns $(wtv^{-1})^k$ and $(tv^{-1}u)^k$. Each visits every base site and uses every $w$-loop and every inverse $v$-loop, or respectively every inverse $v$-loop and every $u$-loop, exactly once. Erasing the other loops gives, up to cyclic conjugacy, $w_s v_j^{-1}$ and $v_j^{-1}u_i$. The quotient is exactly infinite cyclic on $z=u_i=v_j=w_s$, for all choices of the three sites.

Send $z$ to a full cycle on $l$ sites and induce to $T$. The retained $u_i,v_j,w_s$ have transport $z$. All product returns have transport $z$ as well. To check the latter, each product in the table has base displacement one; in $k$ traversals each occurrence of $u,v,w$ meets its exceptional site once. Their total signed exponent in each product is one. The same calculation gives $z$ for each nonidentity upper return in packets $3$ through $7$. All other base returns were killed. The deleted base words have identity transport on every one of the $l$ sheets, so their based returns inside the final stabilizer kill their entire normal closure in $H$. The original thirteen upper words are killed by the same argument at the first stage. The residual cyclic stabilizer $\langle z^l\rangle$ is killed by the return above $u_i$. This proves native normal generation.

## Local types and recovery

In packets $3$ through $7$ the single nonidentity upper permutation and the product are the same full $kl$-cycle. In each of packets $0,1,2$ the old displacement-one upper return gives $l$ cycles of length $k$, the new exceptional upper return gives one $l$-cycle with all other sites fixed, and the third upper return is the identity. The product is a full $kl$-cycle, so the triple acts transitively. The $l$-cycle must meet each of the old $k$-cycles exactly once: any missed cycle would be an isolated orbit, and there are just $l$ visits. These data determine the triple up to relabelling, by matching the circuit of $l$ marked positions and propagating around the $k$-cycles. Each such packet has Euler sum
$$
                  l+(kl-l+1)+kl+1=2kl+2,
$$
as do the other five. The triples are therefore connected planar rotations independent of $i,j,s$.

The stabilizer in $H$ is normal, being the kernel of the map to $C_l$. Exactly the three designated singleton base cycles of the old $u,v,w$ have nontrivial image; this recovers their individual sites from the subgroup of $H$. Conjugating by $T$ acts on these sites through the cyclic quotient shifting the base. All $k$ simultaneous shifts occur, and this action on triples is free. Thus the stock contains exactly $k^2$ distinct $T$-conjugacy classes. Applying the [flag-mother induction](inducing-column-subgroups-from-the-quaternion-kernel.md) identifies at most 1,152 of these per unmarked sphere.
