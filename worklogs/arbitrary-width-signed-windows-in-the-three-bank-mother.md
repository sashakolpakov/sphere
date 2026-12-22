# Arbitrary width signed windows in the three-bank mother

Use rightmost-first composition. On $m=2k+1$ residues, $k\ge1$, put
$$
                 K(i)=i+1,\qquad J(i)=-i,\qquad H=KJ .
$$
Take any $1\le r<m$ relatively prime to $m$. Vary a signed permutation
$T$ of $1,\ldots,k$, acting on all residues by $T(-i)=-T(i)$ and
$T(0)=0$. Put $B=T K^r$. Write $c$ for cycle count.

There are just two tests.
$$
 \begin{aligned}
                c(B)+c(B H)&=k+2,\\
                z_{T i}&=z_{i-r} z_{i-r+1}\cdots z_{i+r}
                            && (1\le i\le k).                    \tag{1}
 \end{aligned}
$$
The second line must force all the $z_i$ to one in arbitrary groups,
with $z_0=1$ and $z_{-i}=z_i^{-1}$. Read every product from left to
right, continuing cyclically as often as required. This includes
windows almost twice as long as the whole list.

Let $W_m$ count passing $(r,T)$ together. Then
$$
                     W_m\le 1536m\,16^{2m}\,S_{32m}.             \tag{2}
$$
The size depends only on the number of indices. In particular
$k$ independent windows of length comparable to $k$ still have
linear total cost in the mother action. Unbounded
$\log(1+W_m)/m$ is equivalent to the unrestricted superexponential
lower bound, even if we keep only $2r\equiv1\bmod m$.

## The two blocks

Apply the [test with no full-cycle condition](dropping-the-full-cycle-by-splitting-the-action-over-two-blocks.md).
On $2m$ names take $F=K^{1-r}J$ and
$$
 \begin{array}{c|cc}
         &x_i&y_i\\ \hline
      P  &y_{H i}&x_{B i}\\
      Q  &x_{B i}&y_{H i}\\
      E  &x_{J i}&y_{F i}.
 \end{array}
$$
Then $Q^{-1}P$ exchanges corresponding copies. The pair $P,Q$
is transitive exactly when $B,H$ are. We have $c(E)=m+1$ and
$$
              c(P)+c(Q)=c(B H)+c(B)+k+1 .
$$
Thus the numerical condition in (1) gives both
$c(P)+c(Q)=c(E)+1$ and the plane equality for $P,Q$.

Write
$$
            G=B^{-1}J B=K^{-2r}J,\qquad
            I=H F H=K^{1+r}J .
$$
The difference $(E Q E^{-1})^{-1}P$ sends $x_i$ to $y_{F I i}$
and $y_i$ to $x_{J G i}$. Since $F I=K^{-2r}$ and $J G=K^{2r}$,
it too is a perfect matching. Thus the second plane equality holds.
In contrast $(P E Q^{-1})^2$ on the first bank is conjugate to
$F J=K^{1-r}$. Requiring $P E Q^{-1}$ full would impose the extra
condition $\gcd(1-r,m)=1$.

## The group

Take arbitrary values $u_i$ and put
$$
              w_{x_i}=u_{B^{-1} i}^{-1}u_i,\qquad
              w_{y_i}=u_{H i}^{-1}u_i .                           \tag{3}
$$
The $Q$ words telescope. In the $P$ order the product at $x_i,y_{H i}$
is $u_{B^{-1}i}^{-1}u_{H i}$, so those words telescope too.
When $P,Q$ are transitive with the plane equality these are all
solutions, modulo a common left multiplier of the $u_i$.
Indeed the [two-list calculation](one-hamiltonian-cycle-in-the-dihedral-and-cubic-mother.md#word-cancellation-on-the-incidence-tree)
integrates the products at the cycles of $Q^{-1}P$, here the
pairs $x_i,y_i$. Explicitly, integrate the inverse of each letter
in the reverse orders of $P,Q$. A step from $j$ to $Q^{-1}j$
or $P^{-1}j$ ends in the same pair, giving exactly (3).

It remains to impose $E$ invariance. Comparing (3) at paired sites
gives
$$
     u_{B i}u_{J B i}^{-1}=u_i u_{G i}^{-1},\qquad
     u_{H i}u_{F H i}^{-1}=u_i u_{I i}^{-1}.                       \tag{4}
$$
In the second equation $F H=H I$, so
$a_i=u_i^{-1}u_{H i}$ satisfies $a_i=a_{I i}$ and
$a_{H i}=a_i^{-1}$. The fixed site of $H$ has $a_i=1$, and
$H I=K^{-r}$ is full. Thus $u$ is $H$ invariant, which also
suffices for that equation.

Now set $z_i=u_i u_{K i}^{-1}$. These letters satisfy the sign
rule and $z_0=1$, since $H(0)=1$, $H i=KJ i$ and $H K i=J i$.
Conversely any signed letters integrate by $u_{K i}=z_i^{-1}u_i$
with $u_0=1$. The product in $K$ order starting at zero cancels,
and the sign rule gives $u_{H i}=u_i$ by induction from zero.
The first equation of (4) becomes
$$
                z_{B i}=u_i u_{K^{1+2r} i}^{-1}
                         =z_i z_{i+1}\cdots z_{i+2r}
$$
since $H J=K$ and $H G=K^{1+2r}$. Changing $i$ to $i-r$ gives
(1). The equation at zero cancels, and the negative ones are
inverses of the positive ones.

This calculation of (4) also proves transitivity without assuming
it in advance. Any function constant on $B,H$ orbits satisfies
(4) by (3), since its letters there are all one. At a pass of
(1) the function must therefore be constant. Now the two-list
calculation applies and gives a trivial positive group on the
$E$ cycles. It forces transitivity of $P,E Q E^{-1}$ as well.
In the additive test the switched second list gives the same rows
after renaming by $E$. Every joint orbit would give its own row
dependency by taking the sum on each side. There is room for only
one since $c(P)+c(Q)=c(E)+1$.

## Recovery and the short window

Up to simultaneous renaming there are at most $16^{2m}$ choices
for the plane pair $P,Q$, by putting both below a
[common full order](two-noncrossing-orders-and-a-conjugator-in-the-free-mother.md#what-the-two-orders-give-for-free).
At fixed pair the cited two-block bound gives at most
$768m S_{32m}$ choices for $E$. To undo the simultaneous renaming,
specify which bank contains one site. The other bank assignments
follow since $P$ exchanges banks and $Q$ preserves them. Their
joint action is transitive. The pairs of $Q^{-1}P$ identify the
two copies. We read $J,F$ from $E$ and $B,H$ from $Q$. The
fixed point of $J$ and the full order $H J$ restore the original
numbering. Reading $F J$ as a power of that order determines
$r$ and hence $T$. This proves (2).

Finally take $r=(m+1)/2$. In the
[signed criterion](a-signed-permutation-and-one-relator-per-position-in-the-mother.md)
write $P_0$ for the one-line permutation in that test. It sends
the pairs of $K^{-1}J$ to the pairs of $J$. Set $B=J P_0$.
Then $B^{-1}J B=K^{-1}J$ and $T=B K^{-r}$ commutes with $J$.
We have $c(B)=c(P_0 J)$ and $c(B H)=c(P_0 K)$.
The window starting at $i$ has length $m+2$ and reduces to
$z_i z_{i+1}$ because the full product cancels. Thus
$z_{-P_0 i}=z_i z_{i+1}$. Taking $a_j=z_j^{-1}$ gives
$a_i a_{P_0 i}a_{i+1}=1$ after a cyclic shift. For
$0\le i<k$ these are the old signed rows, and all other rows
are inverses or automatic by the reflection. The signed criterion
contains the unrestricted growth question, giving the converse.

[Checks of the block action, recovery and the ordered words](verify_arbitrary_signed_windows.py).
