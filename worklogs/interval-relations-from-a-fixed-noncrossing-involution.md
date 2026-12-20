# Interval relations from a fixed noncrossing involution

The [one-matching reduction](one-fixed-noncrossing-involution-and-one-free-matching-in-the-mother.md)
in $F(t,p,q)$ has two kinds of alternating orbits. We can
remove all the relators of the second kind. The remaining
products use intervals prescribed by $J$, even before the
unknown matching $\lambda$ is chosen.

Use $g_t=g_{\lambda t}$, one letter per pair, and put
$$
                 p_0=1,\qquad p_t=g_t p_{t-1}.
$$
The prefix graph has vertices $0,\ldots,2n$ and edges
$t\sim\lambda t$ and $t-1\sim\lambda t-1$ for all positions
$t$. Choose one root in each component, using $0$ in its
component. Impose $p_s=1$ at the roots.

To each oriented turn of $J$ from either slot at position $a$
to either slot at position $b$ assign
$$
                 W(a,b)=p_{a-1}p_{b-1}^{-1}.
$$
This is $g_{a-1}\cdots g_b$ if $a>b$, and the inverse of
$W(b,a)$ if $b>a$. Equal positions give the empty word.
Traverse each alternating component of $I,J$ on the $T,B$
slots. Impose just the product of its $W$ terms in traversal
order, one for every $J$ step. Then
$$
 \langle g_t=g_{\lambda t}\mid
     p_s=1\text{ at roots},\quad
     \text{the alternating interval products}\rangle
                          \ \simeq\ G(\lambda,J).              \tag{1}
$$
One may use $p_a p_b^{-1}$ instead of $p_{a-1}p_{b-1}^{-1}$
on **all** turns, with the same result. The interval lengths
are not charged in either version.

## Proof

On each prefix edge from $t$ to $\lambda t$ or from $t-1$ to
$\lambda t-1$ put the right multiplier $x_t$. The circuits
are exactly the closed alternating components of the second
kind. The remaining component is a path. Thus after imposing
the second relations we can assign unique potentials $p_j$
by transport from the chosen roots with initial value one.
In particular
$$
        p_{\lambda t-1}=p_{t-1}x_t,\qquad
        p_{\lambda t}=p_t x_t .
$$
Putting $g_t=p_t p_{t-1}^{-1}$ gives $g_t=g_{\lambda t}$.
Conversely, from the $g_t$ and root relations,
$$
                 x_t=p_{t-1}^{-1}p_{\lambda t-1}
                     =p_t^{-1}p_{\lambda t}
$$
gives the same transport, hence all second relations. These
substitutions are inverse since the potentials are unique.

Between successive $I$ steps from positions $t$ and $u$ the
$J$ step goes from $\lambda t$ to $u$. Substituting the first
expression for $x_t$ into the first kind of relator and starting
the cyclic product one factor later gives $W(\lambda t,u)$.
The second expression gives the alternative rule.

Without the root relations the resulting group is
$G(\lambda,J)*F_{h-1}$ for $h$ prefix components. Indeed the
values at the other roots can then be chosen as independent
letters acting on the left of the transported potentials.
There are no relations on these letters since the alternating
products are conjugates of the old relators. The $h-1$ root
values themselves recover the free letters.

In fact at each $I$ step one can choose independently which
expression to substitute. A choice of right corners changes
both adjacent $J$ steps at the corresponding ends from the
prefix just before a position to the prefix just after it.

## The imprimitive case

In the unrestricted transfer one may take
$$
                  \lambda(t,k)=(\mu t,k),\qquad 1\le k\le 24 ,
$$
for a matching $\mu$ with connected prefix path. The interior
prefix components each consist of the two corresponding corners
at offset $k<24$ in a pair of blocks. The exterior corners
form the path for $\mu$. In the original presentation the
interior components just identify the copies of $x_t$.

Consequently one can skip all the offset generators and read
in the smaller free group with generators $h_t=h_{\mu t}$.
Put $q_t=h_t\cdots h_1$, $q_0=1$. Use the same $I,J$ on all
the slots. At a $J$ step between positions $(a,k)$ and $(b,j)$
read $q_{a-1}q_{b-1}^{-1}$ regardless of $k,j$. There are no
root equations left. Indeed after identifying all copies of
each $x_t$ the proof of (1) uses only the path on exterior
corners. The same argument works at any fixed block size.

[Checks of the substitutions and corner choices](verify_interval_relations_from_turns.py)
