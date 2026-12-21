# Two matchings with one conjugator and a positive cycle test

Use the [dual test on K,N,N',D](two-involutions-and-their-conjugator-in-the-flag-mother.md).
On $q$ names fix a full cycle $T$ and a prefix $\sigma\le T$ in
transposition length. Write $\tau=\sigma^{-1}T$. Vary $A$ with
$$
 U=A\sigma A^{-1}\le T,\qquad
 (A,\tau^{-1})\ {\rm transitive\ plane},\qquad
 B=\sigma A^{-1}T^{-1},\quad o(A,B)=1.
$$
Plane uses the difference convention, so $cA+c(\tau A)=1+c\sigma$.
Use one variable $z$ per $\sigma$ cycle. Require the positive products
in forward order around $A$ and $\tau A$ to force every $z$ trivial.
Then the named number of such $A$ is at most
$$
                 192(4q)^4 S_{16q}.
$$
This test has no other order-two or noncommutative conditions.

## The two lists of pairs

Write $\gamma=T^{-1}$. On $4q$ sites $h_i,v_i,p_i,l_i$ use
$$
\begin{aligned}
 K &: h_i\mapsto h_{\gamma i},\quad l_i\mapsto l_i,\quad (v_i,p_i),\\
 N &: (h_i,v_i),\ (p_i,l_i),\\
 N'&: (h_i,p_i),\ (l_i,v_{\gamma i}).
\end{aligned}
$$
Thus $G=NKN'$ rotates the $l$ sites by $\gamma$, fixes the $h$
sites and pairs $v_i,p_{Ti}$. Both $K,G$ have $2q+1$ cycles and
$o(K,N,N')=1$. For either list of pairs, the incidence graph on
the $K$ cycles is a tree with $q$ paths of length two at one vertex.

First use the conjugator
$$
 D_0:\quad h_i\mapsto l_{T A i},\quad v_i\mapsto v_{A i},
          \quad p_i\mapsto p_{B i},\quad l_i\mapsto h_{B i}.
$$
It sends $N$ to $N'$. Fix $j$ once for all, let $l=T A j$ as an
index, and put $D=(h_{B l},p_{B l})D_0$. This still sends $N$ to $N'$.

## Both plane conditions

Each pair $K^{-1},D_0$ and $G^{-1},D_0$ has two components, namely
the $h,l$ sites and the $v,p$ sites. We verify this and plane equality
on each. On $h,l$ use first return at $h$ for $K^{-1}$ and at $l$ for
$G^{-1}$. The suppressed sites were fixed by the corresponding
first rotation, so their removal preserves the plane criterion.
The remaining pairs are $T,\sigma$ and $T,TUT^{-1}$ respectively,
by $BTA=\sigma$ and $TAB=TUT^{-1}$.

On $v,p$, when the first rotation matches corresponding copies and
the other acts as $P,Q$ on them, the criterion reduces to the
difference criterion on $P,Q^{-1}$. Indeed the difference alternates
copies with first return conjugate to $(PQ)^{-1}$. The $G^{-1}$
case, indexing the second copy by $p_{Ti}$, gives
$P=A,Q=T^{-1}BT=\tau^{-1}A^{-1}$. Hence connectivity is that of
$A,\tau$ and $cA+cQ+c(PQ)=q+2$. The $K^{-1}$ case gives
$P=A,Q=B$, connected by hypothesis. Now $B^{-1}=\sigma\tau A\sigma^{-1}$
and $AB=UT^{-1}$, giving the same cycle sum.

The single transposition in $D$ joins the two components in both
tests. Each second rotation loses one cycle and so does each
difference, proving connected plane equality on all $4q$ names.

## The group

Pin the $h$ value to one, and use $a_i$ on $v_i,p_i$ and $b_i$
on $l_i$. The first $N$ pairs give
$$
 b_{T A i}=a_i^{-1}a_{A i}.
$$
The other pairs give $b_k=a_{B k}^{-1}a_k$ except
$b_l=a_{B l}a_l$. Eliminate the $b$ variables. Except at $i=j$
the equations are
$$
 a_{\sigma i}a_i^{-1}=a_{T A i}a_{A i}^{-1}.                \tag{1}
$$
At $j$ the leftmost letter $a_{\sigma j}$ is inverted.

In fact the exceptional equation is equivalent to adjoining
$a_{\sigma j}^2=1$ to the full unchanged list. To see this put
$s_i=a_{T i}a_i^{-1}$. All cycle products below have the last
factor on the left. Around each $\sigma$ cycle except that containing
$j$, (1) gives product one for $s$ around its image $U$ cycle.
The total $T$ product is one. These facts imply the missing $U$
product. Rotate $T$ to start in the exceptional block. Successively
erase entire other blocks contiguous in the remaining list, possible
by noncrossing and without changing the product. This proves the
missing original equation too, by cancellation of all other factors
on that cycle.

For each $i$, all slots in the open interval from $i$ to $U i$
in $T$ belong to entire other blocks, so their ordered product
is one by the same deletion. This works at a singleton as well.
Consequently $a_{T i}=a_{U i}$. In particular $a_{B^{-1}i}=a_{A i}$
since $B^{-1}A^{-1}=TU^{-1}$. Now put
$$
 z_i=a_i^{-1}a_{A i}=a_i^{-1}a_{B^{-1} i}.
$$
By $a_{T A i}=a_{A\sigma i}$, equation (1) says exactly
$z_{\sigma i}=z_i$. The forward products of $z$ telescope to one
on both $A$ and $B^{-1}$, hence on $A$ and $\tau A$ by conjugation
with $\sigma$. Our hypothesis gives every $z_i=1$. Connectivity of
$A,B$ gives a single common $a$ and only $a^2=1$ remains, since
this assignment satisfies all the equations with every $b=1$.

The dual criterion therefore passes. From a simultaneous class one
choice of the site $h_0$ recovers all names by $K,N$. Read $A$ on
the $v$ sites of $D$. Multiplying the bound of the order-two
transfer by $4q$ for this choice proves the count.

## Consecutive blocks

Suppose each $\sigma$ cycle occupies an interval of $T$.
The last sites of the blocks form a single $\tau$ cycle, with all
other sites fixed. A one-block input uses any cut in that block.
The plane condition on $A,\tau^{-1}$ means each $A$ cycle meets
the last sites and the first return $\eta$ on those sites is a
prefix of the inverse boundary order. Starting at each last site,
take the product of $z$ along $A$ up to but excluding the next last
site. Then the two lists of product equations reduce exactly to
requiring each such word to be trivial. In fact the original products
concatenate these words around $\eta$ and $\tau\eta$, whose incidence
graph is connected with one more vertex than edge, so every word is
trivial by taking leaves. This is a square positive presentation
with one row per block.

[Checks](verify_radius_two.py) verify the permutation identities and
the ordered equations on noncommuting labels.
