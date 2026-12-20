# Two factorizations in the five-layer Schreier action

In the [chain in the six-return mother](simultaneous-chain-returns-in-the-mother.md)
put $d=5$ and $P_1=H^{-1}$ with $H$ the full successor on $n$
sites. We give a test with two fixed noncrossing permutations and
one unknown permutation $P$. The test is exact in this sector.
In particular the two noncrossing conditions are consequences
of the group equations.

Use rightmost-first permutations and product-convention plane pairs.
Write $c(X)$ for the number of cycles and $o(X,Y)$ for the number
of joint orbits. Define
$$
    2g(X,Y)=n+2o(X,Y)-c(X)-c(Y)-c(XY).
$$
This is nonnegative and even by the permutation Euler inequality.
A plane pair has $g=0$. Write $B\preceq K$ for a prefix of a full
cycle $K$, so $c(B)+c(B^{-1}K)=n+1$.

## Counting one permutation

Fix $B\preceq H^{-1}$ and $E\preceq H$. Put $C=P H$. Require the
four plane pairs
$$
             (P,HB),\quad(C,H^{-1}E),\quad(C,B),\quad(P,E).
                                                                  \tag{1}
$$
If $f$ is constant on cycles of $K$, write $f\in V(K)$, allowing
values in **any group**. Write $V(K,L)$ for functions constant on
joint orbits. Multiply functions pointwise, in the displayed order.
Require the equality of sets
$$
       V(CB)V(C)\ \cap\ V(P)V(PE)
                       =V(P,CB)V(C,PE) .                         \tag{2}
$$
The right side is always included in the left. Equivalently, every
simultaneous factorization $z_i=a_i b_i=d_i e_i$ with factors
constant on $CB,C,P,PE$ respectively must reduce to
$z_i=l_i r_i$ with $l,r$ constant on the indicated joint orbits.
The condition is over all groups. A single presentation for it is
given below.

The number of **numbered** $P$ passing these tests, even allowing
$B,E$ to vary and counting all triples $(B,P,E)$, is at most
$$
                            864n S_{36n}.                         \tag{3}
$$

## Elimination before any rank assumption

Set $P_2=B,P_3=P,P_4=EH^{-1}$. Initially allow arbitrary $B,E$.
Only the first two plane tests in (1) enter the chain. In fact
$\Delta_1=1$ and the fourth plane pair becomes $(H^{-1}E,C)$
by conjugating both moves by $H^{-1}$.

Keep the third and fourth sets of letters, called $u_i,v_i$.
The second set can be integrated around $B$ cycles independently.
The last set can be integrated around $\Delta_4=HEH^{-1}$ cycles.
Writing $W(K;x)$ for all cycle products of $x_i$ in forward $K$
order, what remains is
$$
 \begin{split}
 u_i^{-1}u_{Pi}&=v_i^{-1}v_{HPi},\\
 W(B;x^{-1})&=W(E;y)=1,\qquad
 x_i=u_i u_{Hi}^{-1},\quad y_i=v_i v_{Hi}^{-1}.
 \end{split}                                                     \tag{4}
$$
Indeed the second layer requires the products of
$u_i^{-1}u_{HB i}=u_i^{-1}x_{Bi}^{-1}u_{Bi}$ around $B$. The last
layer requires products of $v_i^{-1}v_{P_4 i}$ around $\Delta_4$.
Insert $v_{H P_4 i}^{-1}v_{H P_4 i}$ after the second factor, and
the indices $P_4 i$ then advance by $E=P_4H$. The initial values
in the eliminated cycles are fixed by the chain bases.

Temporarily leave $u,v$ unbased. The first equation is exactly
$$
     z_i=u_i v_{H i}^{-1},\qquad z_{Pi}=u_i v_i^{-1}.
$$
Thus
$$
               x_i=z_i z_{Ci}^{-1},\qquad y_i=z_{Pi}^{-1}z_i .
$$
Conversely, given $z$, use $v_{H i}=y_i^{-1} v_i$ and
$u_i=z_{Pi}v_i$. The only consistency condition is $W(H;y)=1$.
The one remaining freedom is common right multiplication of $u,v$.

Form a bipartite graph on the joint orbits of $P,HB$ and of
$C,H^{-1}E$, with an edge indexed by $i$ between the two orbits
containing $i$. This graph is connected since $P,C$ generate $H$.
Changes of initial values on the third and fourth layers act by
$z_i\mapsto l_i z_i r_i^{-1}$ at its ends. On the fourth layer
this uses the orbit of $H i$ before conjugating. The orbit sets
are exactly those on the right of (2).

Pin the $z$ edges of any spanning tree. Use the presentation
$$
 \boxed{ W(B;z_{Ci}z_i^{-1})=W(E;z_{Pi}^{-1}z_i)
                         =W(H;z_{Pi}^{-1}z_i)=1 . }             \tag{5}
$$
This gives exactly the based chain presentation. For detail, fix
the base of the fourth-layer orbit containing $0$ at $v_0=1$.
Keeping that vertex factor fixed at one, the other vertex factors
are determined uniquely by the tree pins. Starting instead with
the tree pins, integrate from $v_0=1$ and set the other chain
bases to one by their unique vertex factors. These are inverse
changes of coordinates and are natural in the group of values.

## Four simultaneous Euler equalities

Put
$$
 u=o(P,HB),\quad v=o(C,H^{-1}E),\quad
 u'=o(C,B),\quad v'=o(P,E)
$$
for this calculation. The number of unpinned generators in (5) is
$n+1-u-v$. In the additive equations the last word always vanishes.
The first family has at most $c(B)-u'$ independent rows since its
sum on each joint orbit vanishes. The second has at most $c(E)-v'$
for the same reason. The exact difference is
$$
\begin{aligned}
 n+1-u-v-(c(B)+c(E)-u'-v')
    &=g(H,B)+g(H^{-1},E)\\
    &\quad+g(C,B)+g(P,E).                                       \tag{6}
\end{aligned}
$$
Indeed add the two plane equalities in the first half of (1).
The product terms are $c(CB),c(PE)$. Subtract the corresponding
Euler sums for $(C,B),(P,E)$ and use
$c(HB)+c(B)=n+1-2g(H,B)$ and its counterpart for $H^{-1},E$.
Thus full rank over even one field forces all four terms to vanish.
This proves the two prefix conditions and the two further plane tests.
More generally (6) lower bounds the dimension of the additive quotient.

## The two factorizations

Since $E\preceq H$, $W(E;y)$ implies $W(H;y)$ in every group.
Delete innermost interval blocks successively. The other two word
families in (5) now give exactly membership in the two sets on
the left of (2).

For the first set write $k_i=z_{Ci}z_i^{-1}$. Solve
$$
                      a_{Ci}=a_{B^{-1}i}=k_i a_i .
$$
Indeed assign the common label $k_i^{-1}$ to both forward moves
$C,B^{-1}$ in traversal order. Its $C$ products telescope, its
$B^{-1}$ products follow from $W(B;k)$, and the mixed return
cancels in pairs. The [plane integration](dual-equations-for-the-commuting-registers.md#fixing-the-two-permutations)
applies on each orbit since $g(C,B)=0$. Invert its potentials
to get the displayed rule. It gives $a_{CBi}=a_i$ and
$b_i=a_i^{-1}z_i$ constant on $C$ cycles. Conversely these factors
give $k_i=a_{B^{-1}i}a_i^{-1}$ and the required products telescope.
For the other set apply the same argument to $z^{-1}$ with $P,E$
in place of $C,B$ and invert the resulting two factors in reverse
order.

Thus (2) says exactly that every solution can be made trivial by
the vertex factors. With tree edges already pinned, a solution of
that form is identically one by connectivity. Conversely if the
based group is trivial every solution becomes one after tree
normalization. This proves the equivalence, and the chain count
at $M=18n$ proves (3).

The [verifier](verify_two_factorizations_five_layers.py) checks the
unreduced chain against (5), the Euler deficit, and the two ordered
factorizations over the symmetric group on three letters.
