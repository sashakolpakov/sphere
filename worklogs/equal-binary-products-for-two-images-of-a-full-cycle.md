# Equal binary products for two images of a full cycle

Let $D$ be the full successor on $m\ge3$ names. For each permutation
$X$ form
$$
             Y=D^2 X^{-1}D^{-1},\qquad H=XY^{-1}=X D X D^{-2}.
$$
Count $X$ satisfying
$$
\begin{aligned}
 c(X)+c(H)&=m+1,\\
  \langle z_i\ (i\in\mathbb Z/m)\mid
             z_i z_{Di}=z_{X i}=z_{Y i}\ (i\in\mathbb Z/m)\rangle&=1 .
\end{aligned}                                                     \tag{1}
$$
If the count is $R_m$ then
$$
                    R_m\le576m\, S_{576m+96}.                     \tag{2}
$$
The group in (1) is the exact positive presentation on actions
of degree $24m+4$ in the free mother $F(u,v)$.
Compared with the [twisted square](universality-of-the-pure-twisted-square-in-the-flag-mother.md)
we use a full $D$, impose an extra identification and need no
separate prefix hypothesis on $X,Y$. Only $c(H)$ generators
are needed after the identifications.

## Choosing the two shifts

Use the [change of hub cycles](removing-the-power-relation-in-a-two-block-action.md)
with $S^t$ replaced by $C=D^{-1}$ and $S^{t+1}$ by $D^3$.
Use names
$$
     a=D X D^{-1},\qquad \pi=D a,\qquad
     b=\pi^{-1}D^3\pi^{-1}.
$$
Then $a=C\pi$, $X=C a C^{-1}$ and $c(b)=c(H)$ by inversion
and cyclic permutation of factors. This gives exactly the
cycle condition in (1). Take the step cycle from $k$ to
$D^{-1}k,D^{-2}k,k$ in that order. These are steps of types
$1,1,2$. Every other site can move by $D^{-1}$ until it reaches
this cycle.

This also works for even $m$. To check the index without
assuming $D^4$ full, keep (3) and (5) of the preceding note
with the indicated shifts. The six-cycles of $\rho^{-1}\lambda$
use offsets $0,-1,2,3$ in place of $0,t,2t+1,t+1$.
They have the same cyclic order. Formula (6) there gives
$4m+3m$ circuits meeting the ports. There are precisely $m$
more. In the first turn graph deleting the hubs leaves only
the disjoint $a_j,b_j$ edges, hence no circuit avoiding the hubs.
In the second the only circuits avoiding them are one rim for
each pair of the matching $P$. Contracting the digons preserves
these counts. Thus there are $8m$ commutator cycles, as needed
with $8m+3$ walks on $24m+4$ sites. The two first returns on
the ports generate transitively since the shift $C$ alone is
full. The inverse in the preceding note recovers both shifts,
hence $D$ and $X$ up to at most $m$ origins.

## Eliminating the two closing words

Before the two hub words the group has one $x_i$ per name
with $x_{b i}=x_i$ and $x_{\pi i}x_i$ constant on $a$ cycles.
Put
$$
      t_i=x_{C^{-1}X^{-1} i},\qquad z_i=t_{C i}t_{C a i}^{-1}.
$$
In particular $t_{C a i}=x_i$, $t_{X a i}=x_{\pi i}$,
$t_{D i}=x_{b\pi i}$. The two old relations are exactly
$$
      t_{Di}=t_{X a i},\qquad
      t_{X a i}=t_{X i} z_i .
$$
As $X C=C a$, the definition of $z$ gives
$t_{X i}=z_{Di}^{-1}t_i$. Consequently
$$
                  t_{Di} z_{Di}=z_{Di}^{-1}(t_i z_i)z_{Di}.       \tag{3}
$$

Now perform the pruning calculation of the preceding note on
words. The $X_i$ triple in port order $(A,V,B)$ has entries
$x_i^{-1},x_{\pi i}^{-1},x_{\pi i}x_i$. The $Y_i$ triple
has entries $x_{\pi^{-1}i},x_{\pi^{-1}i}^{-1}x_i^{-1},x_i$.
In particular removing a whole triple starting anywhere
preserves the word in every group. On the directed cycle a
step of type $1$ arriving at $i$ contributes $x_{\pi i}$,
a step of type $2$ contributes $x_i^{-1}$. The reverse traversal
gives the inverse word up to cyclic shift, since at each triple
the two complementary strings are inverses. Thus the two
hub relations amount precisely to
$$
        1=x_{\pi D^{-1} k}x_{\pi D^{-2} k}x_k^{-1}
         = t_k t_{D^{-1}k}t_{C a k}^{-1}=t_k z_k .
$$
Equation (3) then sets $t_i=z_i^{-1}$ everywhere.

The definition of $z_{Dj}$ now says $z_j z_{Dj}=z_{Xj}$.
The equality $t_{Di}=t_{X a i}$ at $i=Dj$ says
$z_{D^2j}=z_{X D X j}$. This is $H$ invariance, exactly
$z_{Xi}=z_{Yi}$. Conversely from these equations define
$t_i=z_i^{-1}$ and $x_i=t_{C a i}$. The definition of $z$,
both old relations and the hub words follow by reversing the
same calculations. In particular no commutation is needed in
the substitutions. The [free mother transfer](free-mother-actions-with-one-list-of-positive-returns.md)
proves (2).

[Checks](verify_equal_binary_products.py) compare the two systems
in both directions over a noncommutative group, including even
sizes, and check the new commutator counts.
