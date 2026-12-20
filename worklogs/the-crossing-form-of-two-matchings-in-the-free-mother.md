# The crossing form of two matchings in the free mother

In the [half-turn test](the-half-turn-and-two-noncrossing-matchings-in-the-free-mother.md#the-two-matchings)
let $P$ be the full order on $4k$ active sites, $L,W$ the disjoint
noncrossing matchings of size $k$ each and $Z$ an involution exchanging
them with $ZLZ=W$. Write $Q=ZW$. Give each quartet an orientation by
choosing an $L$ end $a_i$, setting
$$
 b_i=L a_i,\qquad c_i=Z a_i,\qquad d_i=Z b_i .
$$
Thus $Q$ acts by $(a_i,c_i,b_i,d_i)$ in this quartet. Write $e_s$ for
a coordinate vector and use
$$
 u_i=e_{a_i}-e_{b_i},\qquad v_i=e_{c_i}-e_{d_i},\qquad
 w_i=e_{a_i}-e_{c_i}.
$$
The $w_i$ record the chosen links across the quartets. For a vector $x$
write $[s,t)x$ for the sum of its entries from $s$ up to, and excluding,
$t$ in cyclic $P$ order.

## A rank formula over any field

Form four $k$ by $k$ matrices
$$
 \begin{aligned}
 M_{ij}&=[b_i,a_i)v_j-\delta_{ij},&
 D_{ij}&=[b_i,a_i)w_j+\delta_{ij},\\
 E_{ij}&=[d_i,c_i)w_j,&
 F_{ij}&=[c_i,a_i)w_j\quad(i\ne j),\qquad F_{ii}=0.
 \end{aligned}                                                 \tag{1}
$$
Here $M$ is the signed $L$ versus $W$ crossing matrix minus the
identity when columns are ordered and oriented by the links. In fact,
giving $c_j$ the positive letter and $d_j$ its inverse, the rows of
$M$ are precisely the exponents of right side times inverse left side in
$$
                 y_{Z a_i}=\prod_{s\in[b_i,a_i)} y_s.
$$
Only $W$ sites contribute. The other three matrices record the positions
of the individual links.

For any field, including $\mathbb F_2$, the count is
$$
 c(P Z W)=1+\operatorname{nullity}
 \begin{pmatrix}
   0&M&D\\
   -M^{\mathsf T}&0&E\\
   -D^{\mathsf T}&-E^{\mathsf T}&F
 \end{pmatrix}.                                                \tag{2}
$$
If $M$ is invertible over the chosen field this becomes
$$
 \boxed{\displaystyle
 c(P Z W)=k+1-\operatorname{rank}
 \left(F+E^{\mathsf T}M^{-1}D-D^{\mathsf T}M^{-\mathsf T}E\right).}
                                                               \tag{3}
$$
In particular, after proving that the word group is trivial, the entire
remaining test is the binary matrix identity
$$
           F=E^{\mathsf T}M^{-1}D+(E^{\mathsf T}M^{-1}D)^{\mathsf T}
                      \quad \text{over }\mathbb F_2.              \tag{4}
$$
Indeed triviality forces $\det M=\pm1$ over the integers. Even full
binary rank alone suffices for (4) to characterize the numerical test.
The matrix identity does not assert triviality of the word group.

## Two prefix sums

For a permutation $X$ choose an origin in each cycle, and let $T_X h$
be the vector of strict prefix sums of $h$ from these origins in forward
$X$ order. On a cycle on which $h$ sums to zero, this satisfies
$$
                 (T_Xh)_{X s}-(T_Xh)_s=h_s.
$$
Work on the vector space $A$ of vectors summing to zero on each
quartet. The $3k$ displayed vectors $u_i,v_i,w_i$ are a basis, since
the three differences form a tree on each quartet. The form
$$
           \Omega(x,h)=x^{\mathsf T}(T_P-T_{Q^{-1}})h
                 \qquad(x,h\in A)
$$
is independent of the origins. Changing them adds only constants
on whole cycles, which pair to zero with $x$.

This form is alternating, also in characteristic two. Indeed in either
prefix calculation the value on $(x,x)$ is the sum of $x_s x_t$ over
unordered distinct pairs in the same cycle of the relevant permutation.
The terms present only in the full order sum to zero since every pair
of different quartets contributes a product of quartet sums.

A function $g$ on the sites is constant around $P Q$ exactly when
$g_{P s}=g_{Q^{-1}s}$ at every $s$. In that case its jumps
$$
                    h_s=g_{P s}-g_s=g_{Q^{-1}s}-g_s
$$
belong to $A$ and lie in the radical of $\Omega$. Conversely a radical
vector $h$ has $(T_P-T_{Q^{-1}})h$ constant on each quartet, since
the differences within each quartet span $A$. Taking $g=T_P h$
therefore gives both jump identities. The kernel of the jump map on
such $g$ consists exactly of constants by fullness of $P$. Hence
$c(P Q)=1+\dim\operatorname{rad}\Omega$.

For any difference $e_s-e_t$ the $P$ term of the form is $[t,s)h$.
The $Q^{-1}$ term between different quartets vanishes. Within one
quartet $Q^{-1}$ reads $(a_i,d_i,b_i,c_i)$, so its contributions
on $(u_i,v_i),(u_i,w_i),(v_i,w_i)$ are respectively $1,-1,0$.
Distinct $u$ vectors pair to zero by noncrossing of $L$, and distinct
$v$ vectors by noncrossing of $W$. This proves exactly the matrix
in (2), including the diagonal conventions.

When $M$ is invertible a radical vector with coordinate blocks
$(x,y,z)$ must have
$$
                y=-M^{-1}Dz,\qquad x=M^{-\mathsf T}Ez.
$$
Substitution into the last block gives (3), proving all the formulas.

## Restricting changes of the links

Put $J=P Q$. If $M$ is invertible and $c(J)=k+1$, the map from
$J$-constant functions modulo constants to the $k$ coordinates
$$
             z_i=g_{c_i}+g_{d_i}-g_{a_i}-g_{b_i}
$$
is an isomorphism. These are just $h_{a_i}+h_{b_i}$, the coefficients
of the $w_i$ in the jump vector. The last block calculation proves
the assertion. In particular, for any nonempty set $I$ of quartets,
the first return $J_I$ on their union meets at least $|I|+1$ cycles
of $J$. More precisely the $z_i$ for $i\in I$ give independent forms
on the functions constant around $J_I$, since such functions may be
extended independently to all $J$ cycles and the forms use only these
sites. They all vanish on constants, giving the bound.

This restriction also gives an exact update rule. Reassign the links
among the quartets in $I$, possibly reversing them, keeping all other
links fixed. Write $Q'$ for the new quartet permutation and $R$ for
the restriction of $Q^{-1}Q'$ to the union of the changed bank $I$.
Then
$$
           c(P Q')-c(P Q)=c(J_I R)-c(J_I).
$$
Indeed the steps away from the chosen sites are unchanged, and the
first step out of each chosen site now follows $J$ from its $R$ image.
The cycles missing those sites are common to the two orders. This
update rule does not require invertibility of either crossing matrix.

[Checks of the quartet order, signed word exponents and ranks over several fields](verify_crossing_form_two_matchings.py)
