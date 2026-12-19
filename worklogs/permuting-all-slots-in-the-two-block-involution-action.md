# Permuting all slots in the two-block involution action

Retain the [two blocks of cosets](variable-width-cycles-in-the-two-free-involution-mother.md#two-blocks-of-cosets),
now allowing $T$ to be an **arbitrary** permutation of the $m$
slots, including moves between levels. The fixed input in the
[two-involution mother](two-free-involutions-and-one-shift-in-the-mother.md)
still consists of two perfect matchings and the shift. We give
a count controlled by cycles missing the distinguished slots, then
a second reduction that uses no restriction on this number.

Use $k$ blocks of widths $d_i\ge1$ on the slot set, with
$\sum d_i=m$. On $(i,j)$, $J$ increases $j$ modulo $d_i$, while
$\Sigma$ applies a width-preserving permutation $\sigma$ to $i$.
Write $O=\{(i,0)\}$ and let $Z_0$ apply a full cycle $Z$ on $O$
and fix all other slots. Put
$$
  W=\Sigma J=J\Sigma,\quad B=J^{-1}W T^{-1} J T^{-1},
  \quad E=TJ^{-1}O .
$$
Write $q$ for the number of $B$ cycles disjoint from $E$.

**Bound.** Up to simultaneous renaming, at most
$\exp(O(m))(2m)^{O(q)}$ such actions pass, even when the group
test is relaxed to binary abelianization. For level-preserving
$T$ every $B$ cycle reaches $E$, giving $q=0$.

## Returning to the distinguished slots

To fix the notation, on two copies $X,Y$ of the slots put
$$
 P=(Z_0J)\oplus J^{-1},\qquad Q:X_s\leftrightarrow Y_s,\qquad
 R=T\oplus (TW^{-1}).
$$
The mother acts on two blocks $+,-$ by $u=P\oplus Q$, with $a,D$
the involutions sending $+i$ to $-i$ and $-RP^{-1}i$ respectively.
The [cycle and inverse calculations](variable-width-cycles-in-the-two-free-involution-mother.md#two-blocks-of-cosets)
through (7) do not use level preservation of $T$. In particular
the remaining tests are
$$
 \begin{split}
   c(T)+c(TW^{-1})+c(S)&=m+k+1,\\
   z_j^{-1}z_{Pj}&=z_{Rj}^{-1}z_{QRj},
 \end{split}                                                     \tag{1}
$$
where the second line must force all letters equal in every group,
and $S$ is $(QPR^{-1})^2$ restricted to $X$. We have
$$
            S=\Sigma T^{-1}Z_0 J T^{-1}
             =B\,(T J^{-1} Z_0 J T^{-1}).
$$
Let $B_0$ be the first return on $E$, numbered by
$i\mapsto T J^{-1}(i,0)$. Let $h$ count the orbits of
$\langle T,J,\Sigma\rangle$. Each orbit meets $E$ and is
preserved by $B$, so $c(B_0)\ge h$. Hence
$$
          c(S)=q+c(B_0Z)\le q+k+1-c(B_0)\le q+k+1-h.             \tag{2}
$$

## Counting the cycles of the simultaneous shift

Let $\ell$ be the number of orbits of $\langle T,W\rangle$ and
$p=c(W)$. Each $W$ cycle lies in one of these $\ell$ components
and in one rectangle consisting of the slots of a $\sigma$ cycle.
Use it as an edge of the bipartite incidence graph of the components
and rectangles. Its connected components are exactly the $h$ above,
since $J,\Sigma$ generate the full action within each rectangle.
Its cycle rank and the total rotation genus of the product-one tuple
$W T^{-1},T,W^{-1}$ are given by
$$
       e=p-\ell-c(\sigma)+h,\qquad
       2g=m-c(T)-c(TW^{-1})-p+2\ell.                             \tag{3}
$$
Equivalently use the two rotations $W T^{-1},T$ directly.

A binary pass implies $\ell\le c(\sigma)$. Indeed take a binary
function $H$ constant under $T,W$, requiring zero sum on each
$J$ cycle. The sums coincide throughout each rectangle, so these
cost at most $c(\sigma)$ equations. Set $z_{X_s}=0$ at $s\in O$
and use $z_{X_{Js}}+z_{X_s}=H_s$ around each block. Put
$z_{Y_s}=z_{X_{Js}}$. This solves the second line of (1), and a
nonzero $H$ gives a nonconstant solution.

Let $g_0$ be the genus of the transitive rotation pair $B_0,Z$.
Equations (1) to (3) give the exact budget
$$
    2g+e+(c(\sigma)-\ell)+(c(B_0)-h)+2g_0=q.                    \tag{4}
$$
Every term on the left is nonnegative on a binary pass.

### Reconstruction

Record $B_0,Z$ anonymously. Each of the $h$ components contains
one or more $B_0$ cycles. Group them by a list of $c(B_0)-h$ joins,
and process the groups in canonical order. Within each group
record the corresponding incidence component. Use a spanning tree
and the connected rotation records of $W T^{-1},T$ as in the
[variable-power lemma](variable-width-cycles-in-the-two-free-involution-mother.md#a-counting-lemma-with-a-variable-power).
Their total genus is $g$. Parent and nontree slots use bitmaps,
and a pairing of the omitted incidences uses at most $e!$ choices.

At a rectangle of width $d$ and $r$ blocks, the standard commuting
shifts are
$$
        J:(i,j)\mapsto(i,j+1),\qquad
        \Sigma:(i,j)\mapsto(i+1,j)
                  \quad\text{on }\mathbb Z/r\times\mathbb Z/d.
$$
Thus $W$ has $\gcd(d,r)$ cycles there, all of length
$\operatorname{lcm}(d,r)$. Use the standard order of these cycles
in the tree traversal, marking the parent and any omitted slots.
Specify $d,r$ by unary counts and one phase for the registration
of each $W$ cycle. The sum of these rectangle costs in bits is
$O(m)$ since $d+r\le 2dr$, and each cycle of length $l$ has
only $l$ phases. This recovers $J,\Sigma$ and $O$ on the same
slots as $T$.

Now compute $B_0$ inside each reconstructed component. For a
group containing $t$ given cycles a correspondence costs at most
$t!\le k^{t-1}$, with one phase per cycle. These phases cost
$O(k)$ bits in total. The correspondence reads $Z_0$ and hence
the entire action. The two rotation codes cost
$\exp(O(m))(2m)^{O(g+g_0)}$. Equation (4) gives the bound.

## An alternative plane tuple and a commuting equation

Put
$$
           U=\Sigma^{-1}(TW^{-1})\Sigma=\Sigma^{-1} T J^{-1},
           \qquad V=\Sigma^{-1}S\Sigma .
$$
Then
$$
                 T V U=Z_0,\qquad
            c(T)+c(V)+c(U)+c(Z_0)=2m+2.                          \tag{5}
$$
The tuple is transitive on a binary pass. For a function $f$
constant on orbits of $T,U,Z_0$, use $z_{X_i}=f_i$ and
$z_{Y_i}=f_{\Sigma^{-1}i}$. Since $U J=\Sigma^{-1}T$,
the difference on the $X$ step is $f_i+f_{Ji}$, and the forward
difference from $Y_i$ to $Y_{Ji}$ is
$f_{\Sigma^{-1}i}+f_{J\Sigma^{-1}i}$. These are precisely
the equations in (1). Thus $f$ is constant.

It follows that the tuple in (5), with $O$ marked, has only
exponentially many anonymous possibilities, for every $q$.
Given one such tuple the remaining choices are exactly
$$
             T=\Sigma U J,\qquad \Sigma J=J\Sigma,\qquad
             \Sigma O=O,                                       \tag{6}
$$
where $O$ contains exactly one point of each $J$ cycle, together
with the group test in (1). Indeed (6) identifies the blocks
by the marked representatives and numbers their levels by $J$.
Commutation makes $\Sigma$ act in the same way at every level,
and $V$ is forced by (5). The numerical equality then holds.
For example this gives an exponential bound when $\Sigma$ has
transposition length $O(m/\log(2m))$, since $J$ follows from
$\Sigma$ and (6).

### Group test on one copy

For one more form of the exact test let a letter $x_i$ be given
at each slot, with $x_i=1$ on $O$. Write
$D^T_i=x_i x_{T^{-1}i}^{-1}$ and $D^U_i=x_i x_{U^{-1}i}^{-1}$.
The group test is that
$$
                  D^U_i (D^T_{\Sigma i})^{-1}
                     \text{ is constant on each }J\text{ cycle} \tag{7}
$$
forces every $x_i$ to one in every group.

Indeed write $x_i=z_{X_i}$ and $y_i=z_{Y_i}$. The forward
$X$ step at $i$ and forward $Y$ step at $\Sigma i$ have the
same right increment $x_{Ti}^{-1}y_{Ti}$. Traversing a block
in $Y$ shows that the product of those $X$ increments is one,
so all $X$ values on $O$ coincide and may be pinned to one.
Now $c_i=x_i y_{\Sigma i}^{-1}$ is constant on each $J$ cycle.
Substituting $y_{\Sigma i}=c_i^{-1}x_i$ in the $X$ equation
and using $U^{-1}=J T^{-1}\Sigma$ gives
$c_i=D^U_i(D^T_{\Sigma i})^{-1}$. Conversely these substitutions
restore the $X$ equations, and the constant $c_i$ gives the
$Y$ equations. This proves (7).

A further necessary condition for a full pass is that the widths
in each of the $h$ components have gcd one. Indeed take a cyclic
generator of order the gcd in that component, use its $j$th
power on $X_{i,j}$ and its $(j+1)$st power on $Y_{i,j}$, and
use the identity elsewhere. Every increment in (1) agrees,
including the steps through level zero. This excludes the
homogeneous case of width greater than one even when the
binary obstruction vanishes.

[Checks of the defect formula, the commuting equation and the one-copy substitutions](verify_permuting_all_slots.py)
