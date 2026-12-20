# Antipodal powers and the Klein four action

In the [positive extension with long runs](long-runs-in-the-positive-extension-of-the-mother.md)
use rightmost-first permutations. On $m$ names let $A,B,\beta$
be jointly transitive with
$$
                  c(A)+c(\beta)+c(BA^{-1})+c(B\beta)=2m+2,
$$
where $c$ counts cycles. We study the case $K^2=1$, **allowing
fixed points**. Set
$$
         D=A^{-1}K B^{-1}K\beta,\qquad \alpha=B^{-1}K\beta=K A D .
$$
The numerical test is that on each cycle $O$ of $D$, $K$ acts
as a power of that cycle. Hence $K$ is either the identity there
or the antipodal shift on an even cycle. Independently on each
$O$ choose
$$
        \delta_O=\pm1,\qquad P|_O=D^{\delta_O}|_O,\qquad
        P^{k_O}|_O=K|_O,\qquad k_O\ge2,\quad
        \ell_O=2k_O+\delta_O .
$$
Write $k_i,\ell_i,\delta_i$ for the choices on the cycle of $i$.
For $W_i(j)=x_i x_{Pi}\cdots x_{P^{j-1}i}$ let $b_1$ be the
rational character dimension of the group on the $x_i$ with
relations
$$
           W_i(\ell_i)=W_{\beta i}(k_{\beta i})\,
                          W_{\alpha i}(k_{\alpha i}).             \tag{1}
$$

## The general character calculation

For any permutation $U$ write
$$
                     (M_U y)_i=y_i+y_{UKi}-y_{Ui}.
$$
A subspace of characters of (1) is isomorphic to the space of
vectors $y$ satisfying
$$
 \begin{aligned}
        y_{Ki}&=-y_i,\\
        (M_\beta y)_i&=(M_A y)_{Di},\\
        \sum_{i\in O}(y_{\beta i}-y_{Ai})&=0
                    &&\text{for every }D\text{ cycle }O.         \tag{2}
 \end{aligned}
$$
This subspace consists exactly of the characters having zero
sum around every $P$ cycle. In particular its dimension is
independent of the sign choices and of the numbers of extra
turns on the cycles.

Indeed work additively. With these zero sums take
$y_i=W_i(k_i)$. The two windows at $i,Ki$ concatenate to a
whole number of turns, so their sum is zero. Put
$w_i=y_{\beta i}-y_{A D i}$. The right side of (1) is then
$w_i$. Its left side, since $2k_i$ is a multiple of the period,
is $x_i$ for sign $+1$ and $-x_{Di}$ for sign $-1$. These
equalities uniquely recover the $x$ values from $w$.
In either sign the window difference is
$$
                   y_{Di}-y_i=w_{Ki}-w_i .
$$
Substitution using $DK=KD$ gives the second line of (2).
Zero sum of $w$ on each cycle is the last line.

Conversely construct $x$ by those formulas from a solution of
(2). Its cycle sums vanish. Its actual windows and $y$ then
have the same differences along $D$. Each has sum zero on each
cycle, the former by summing windows and the latter by the first
line of (2), since $K$ preserves each cycle. Thus the windows
equal $y$ over the rationals. This proves the assertion including
the cycles fixed pointwise by $K$.

## A rank bound for arbitrary lengths of $A$

Now take $\beta=A^{-1}$. Define
$$
 K_+=A K A^{-1},\quad K_-=A^{-1}K A,\qquad
 C=A B A=A^3 S,\quad S=A^{-1}(A^{-1}B)A .
$$
Assume only the additional relation
$$
                            K=K_+ K_- .                         \tag{3}
$$
The conjugates commute since all three are involutions, and
their subgroup is a quotient of the Klein four group. Conjugation
by $A$ cycles $K_-,K,K_+$, as follows by conjugating (3).
Hence $A^3$ commutes with $K$. Since
$$
                    D=K_- C^{-1} K_+
$$
and $K$ commutes with $D$, it commutes with $C$ and $S$ too.

Let $o$ count joint orbits. Then
$$
               b_1\ \ge\ 1+c(K)-o(A,K)-o(S,K).                 \tag{4}
$$
The right side is the cycle rank of the connected bipartite
graph with the two sets of joint orbits as vertices and one edge
per $K$ cycle, including singletons. In particular a pass forces
that graph to be a tree.

For the proof $A,S$ act transitively together. Their incidence
graph with one edge per name is a tree, since $c(A)+c(S)=m+1$
by the coefficient test. Let $f$ be constant on $A$ cycles.
Set
$$
                    y_i=f_i-f_{Ki}.
$$
Require that $y$ be constant on $C$ cycles. As $K$ commutes
with $C$ and $f_{Ci}=f_{Si}$, this amounts to requiring
$d_i=f_{Si}-f_i$ invariant under $K$. We show these vectors
$y$ satisfy all of (2).

They are anti-invariant by definition. Direct substitution gives
$$
      (M_A y)_i=f_{K_-i}-f_{K_+i}=y_{K_-i},\qquad
      (M_\beta y)_i=y_{K_+i}.
$$
In fact $f_{K A i}=f_{K_-i}$ and $K_-K=K_+$, and the other
formula interchanges the signs. Since $K_-D=C^{-1}K_+$,
the second line of (2) follows from $C$ invariance. Moreover
$y_{\beta i}-y_{Ai}=f_{K_-i}-f_{K_+i}$ is anti-invariant under
$K$, which interchanges the two arguments. Its sum on each
$D$ cycle vanishes.

The map $f\mapsto d$ realizes every vector of sum zero on each
$S$ cycle. Indeed its kernel consists of the constants and its
image thus has dimension $c(A)-1=m-c(S)$. Restricting to
$K$-invariant $d$ gives dimension $c(K)-o(S,K)$, since the
$S$ sums agree within each joint orbit by commutation and
give one nonzero equation there. The allowed $f$ have one
additional dimension. Those with $y=0$ are exactly the functions
constant on each $(A,K)$ orbit. Subtracting this dimension
proves (4).

## Counting

Up to simultaneous renaming the number of triples $A,B,K$ under
(3) with $b_1\le b$ for some permitted choices is at most
$C_0^m m^{O(b)}$. Including signs and lengths with $\sum_O k_O=h$
changes the exponential factor to $C_1^{m+h}$. In particular
choosing which $K$ cycles are singletons does not give an
unbounded rate in (3).

On a transitive $(A,K)$ component the central $A^3$ cycles
have a common length $a$. On their set the induced pair has
at most twelve names, since the induced group is generated
by the Klein four quotient and an element of order dividing
three normalizing it. Number each $A^3$ cycle to advance by
one. Lifts use only translations, at most $a^{2r}$ choices on
$r\le12$ cycles. This is exponential in $ar$, including a
marked root dart. On a transitive $(S,K)$ component the same
argument uses the central $S$ and at most two cycles.

Take a rooted ordered spanning tree of the graph in (4).
At each vertex supply the corresponding rooted component.
Identify edges leading to children by a bitmap of its $K$
cycles in deterministic order, and take children in that order.
Match a predetermined dart on the parent cycle with the root
dart at the child. This recovers the identification of the
whole cycle and singles out the parent cycle there. The tree
shape, component sizes and marks cost exponentially many
choices in total since the two families have combined size
$2m$. The at most $b$ extra edges take $m^{O(b)}$ choices
including their shifts. This recovers $A,K,S$, hence $B$.
The lengths and signs take at most exponentially many choices
in $m+h$ by compositions. This count uses no restriction on
the lengths or multiplicities of the cycles of $A$.

[Direct rank, window and orbit checks](verify_antipodal_klein_action.py)
