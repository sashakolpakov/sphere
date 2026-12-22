# One repeated unknown around a shortest permutation tour

Use rightmost-first permutations and multiply labels in traversal order.
The construction here is the uniform aligned case of
[one negative occurrence per row](one-negative-letter-and-a-bijection-between-the-two-sets-of-poles.md).
The only products to check
are the two sides of one equation of labelled permutations. Its exponent
sum makes the [finite kernel lift](finite-stabilizer-quotients-as-deck-groups-of-passing-cubic-actions.md)
useful even in very small examples.

Take $d$ at least one. On $m$ names choose permutations
$$
             (1,h_0,h_1,\ldots,h_{d-1},b,1),\qquad h_0=\rho^{-1}.
$$
Assume the entries act transitively together and the sum of transposition
distances between consecutive entries is $2m-2$. In formulas this is
$$
 |\rho|+\sum_{j=1}^{d-1}|h_j h_{j-1}^{-1}|
              +|b^{-1}h_{d-1}|+|b|=2m-2.                       \tag{1}
$$
Here $|u|=m-c(u)$ and $c$ counts cycles.

Take any $f$ with
$$
        \rho f h_{d-1} f\cdots h_1 f\rho^{-1}f=f b .          \tag{2}
$$
Only the $f$ arrows carry labels, one generator $p_i$ per source.
Let $G$ be the group equating the two label products at each input.
Explicitly let $s_0=1$, $s_{j+1}=h_j f s_j$ for $0\le j<d$.
The equations are
$$
                 p_{s_0 i}\cdots p_{s_d i}=p_{b i}.            \tag{3}
$$
The group surjects onto $C_d$ by sending every generator to $1$
in additive notation. The test of interest asks for $G$ to be finite
of order $q$. A finite image alone does not suffice.

Let $L_{m,d,q}$ count simultaneous relabelling classes of all such
tuples including $f$. With $M=(d+2)m$,
$$
 L_{m,d,q}\le 48\cdot 2^m(2Mq)^{\lfloor\log_2 q\rfloor} S_{4Mq}.
                                                                    \tag{4}
$$
For one prescribed named tour the number of $f$ of this order is
at most $mL_{m,d,q}$ since its automorphisms are determined by the
image of one site. Thus for fixed $d$ even unbounded logarithmic
rate with bounded $q$ suffices for the superexponential lower bound.
Factorial growth would also suffice with $dq=o(\log m)$.
Indeed, taking logarithms in (4) loses at most $O(m+\log q\log(Mq))$. The existence of such a family remains open.

## Direct ordered walk

Use one vertex, one oriented loop per $p_i$ and the words (3) closed
by the inverse of the right side. At each loop put its occurrences
in cyclic order $0,1,\ldots,d,-$, the position of the letter in
the row. Every position occurs once per loop since each $s_j$ and
$b$ is a permutation. Use this order at the initial end and the
reverse order at the terminal end.

In the turn graph call the initial end of letter $i$ the vertex $P_i$
and its terminal end $Q_{fi}$. The turns are the following directed
edges, with the directions used only to distinguish ends.
$$
 P_i\longrightarrow P_{b i},\qquad
 Q_i\longrightarrow Q_{\rho i},\qquad
 Q_i\longrightarrow P_{h_j i}\quad(0\le j<d).
$$
Indeed the final positive occurrence at $s_d i$ has terminal index
$f s_d i$, and the negative occurrence begins at index $f b i$.
Their relation is $\rho f s_d i=f b i$ by (2).
Denote the last $d$ types by $H_j$ and use $+$ for a tail and $-$
for a head. The rotations are
$$
 \begin{array}{c|l}
 P& b^+, H_0^-,\ldots,H_{d-1}^-, b^-\\
 Q& H_0^+,\rho^-,\rho^+, (H_j^+)_{j=d-1,\ldots,1}.
 \end{array}
$$
The final list on $Q$ is empty for $d=1$.
The first two positions of $Q$ correspond to occurrences $0,-$,
so the reversed order includes occurrence $d$ at the tail of $\rho$.

The graph is connected precisely when the tour is transitive.
Indeed $Q_i$ is linked to $P_i$ by the $\rho$ edge to $Q_{\rho i}$
and then the $H_0$ edge. All edges now induce precisely the stated
orbit relation, even for loops.

Taking one edge followed by one rotation step gives $c(b)$ circuits
on the $b^+$ ends and $c(\rho)$ on $\rho^+$. For $1\le j<d$ the
$H_j^-$ ends alternate with $H_{j-1}^+$, giving
$c(h_{j-1}h_j^{-1})$ circuits. The remaining circuit type from
$H_0^-$ at $P_i$ goes through $\rho^-$ at $Q_{\rho i}$,
$H_{d-1}^+$ at $Q_i$, $b^-$ at $P_{h_{d-1}i}$ and back to $H_0^-$
at $P_{b^{-1}h_{d-1}i}$. Thus (1) says exactly that the number of
circuits is $dm+2$, the plane equality for $2m$ vertices and $M$ edges.

## Inverse and finite order

Apply the [signed walk construction](a-single-walk-group-in-the-three-layer-action.md#arbitrary-words-and-triangles)
after lifting. For clarity, lift the single-vertex graph to the $q$
vertices of $G$, with a loop labelled $p_i$ replaced by arrows
$g\to g p_i$ for all $g$. Lift every word from every $g$, with its
initial corner specified just for this construction. These are closed
walks by (3). Each vertex has the same turn graph as downstairs because
each specified corner occurs once at each sheet by right translations.
The occurrence orders are inherited, and all lifted letters generate
a connected graph. Its walk group after tree pinning is trivial.
Indeed a closed path spells a word evaluating to the identity in $G$,
hence a product of conjugates of the relators and their inverses.
Each factor lifts to a path, a closed relator and the reverse path.
This is the elementary kernel argument, valid for proper powers as
well. Total walk length is $Mq$.

For any resulting unmarked sphere, at most 48 colour and shore choices
give the normalized four matchings of the signed walk construction
on $2Mq$ slots, after its one subdivision. The simultaneous
automorphism group of the three nonidentity matchings has order at
most $2Mq$ by transitivity. Left translations on $G$ induce in this
group a subgroup of order $q$, with quotient the original walk system
after subdivision. The action is faithful since every nonidentity
left translation moves every incidence. One can specify the subgroup
by at most $\lfloor\log_2 q\rfloor$ elements, padding a shorter list
by identities, as each strict increase at least doubles the order.
The quotient recovers the original one-vertex system by the inverse
in the signed walk construction.

There are at most $2^m$ choices of the loop orientations. For any
consistent choice each row has a unique reading with one negative
letter and that letter last. The first letter of each row names it,
so all $s_j$ and $b$ are now read as arrays on the loop names. Put
$a=b s_d^{-1}=f^{-1}\rho f$. Since $s_1=\rho^{-1} f=f a^{-1}$,
one recovers $f=s_1 a$, then $h_j=s_{j+1}s_j^{-1} f^{-1}$.
Thus no independent matching of equal-length positions or cycles
is needed. This proves (4).

## A power against one letter

Set $h_0=\cdots=h_{d-1}=H$, so $\rho=H^{-1}$. Then (1) is
precisely the plane equality for the transitive pair $H,b$ in the
difference convention. Put $u=H f$. Multiplying (2) on the left
by $H^2$ gives
$$
           u^{d+1}=H u b,\qquad p_i p_{u i}\cdots p_{u^d i}=p_{b i}.
$$
The substitution is invertible on all lifts since $H$ is bare.
This gives a power extension of the
[ordinary twisted square](finite-stabilizer-quotients-in-the-twisted-square.md)
at $d=1$. For that square the cited estimate has better constants.

The minimum order $d$ occurs for every $m$ coprime to $d$. Take
$H=1$, $u$ full and $b=u^d$, which is also full. The common final
letter cancels, so every product of $d$ consecutive letters in $u$
order is one. Shifting its start by one gives $p_{u^d i}=p_i$.
Only one letter remains, with precisely its $d$-th power imposed.

If $u^{d+2}=1$ numerically, put $D=b u$. Then $D^2=b H^{-1}$,
and conversely this square-root equation with $u=b^{-1}D$ and
$u^{d+2}=1$ suffices. In these coordinates the row at $u i$ is
$$
                p_i p_{D i}=p_i p_{u i}\cdots p_{u^{d+1}i}.
$$
This cancellation holds even when a cycle has length strictly
dividing $d+2$.

## Three factors after cancellation

For $d=3$ write $h=h_1$, $k=h_2$. The following is sometimes convenient
for arranging a family before applying (4). Put $a=f^{-1}\rho f$,
$\pi=a^{-1}b a$ and $T_i=p_i p_{a i}^{-1}$. Then (2) is equivalent
to $k f h f^2=\pi$, and (3) to
$$
          p_i p_{f i} p_{h f^2 i}=T_i T_{\pi i}^{-1} .        \tag{5}
$$
Indeed $a$ has label $T_i$ as a lifted conjugate. Equation (2) is
$a (k f h f^2)=b a$ also as an equation of lifts. In particular
at $f^3=1$ the two conjugates $f a f^{-1}=\rho$ and
$f h f^{-1}=k^{-1}\pi$ are both prescribed once $a,\pi$ are fixed.

As a small certificate take $m=2$, $\rho=f=b=1$,
$h=k=(0\ 1)$. Equation (1) has length two. Equation (5) gives
$p_i^2 p_{1-i}=1$, with group exactly $C_3$ by eliminating one letter.
The [checker](verify_tour_lift.py) checks the circuits and recovery,
the ordered products in arbitrary noncommuting symbols, and the lift
and quotient on this cyclic example.
