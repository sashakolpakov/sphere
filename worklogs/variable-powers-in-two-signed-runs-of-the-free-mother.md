# Variable powers in two signed runs of the free mother

The [fourth and third powers](signed-fourth-and-third-powers-in-the-mother.md)
admit a direct construction on the letters of the short equations.
For those equations the cost drops to $20m$. The argument allows
a different pair of exponents at each name.

## Permutations and words

Let $L$ be the numerical successor on $m$ names starting with zero.
Choose $fg=L$ and two prefixes $A,B$ of $L$ in transposition length.
Write $r_i\ge1$ for a constant on each $g$-cycle and $s_i\ge1$ for
a constant on each $f$-cycle. They need not be constant globally.
Use $F(i)=f^{s_i+1}i$ and $G(i)=g^{r_i+1}i$. The permutation test is
$$
                        Fg A^{-1}g^{-1}G=B.                       \tag{1}
$$
Take one group generator $u_i$ per name. For every $i$ impose
$$
     u_{gi}u_{g^2 i}\cdots u_{g^{r_i}i}
          =u_{f^{-1}Bi}u_{f^{-2}Bi}\cdots u_{f^{-s_{Bi}}Bi}.     \tag{2}
$$
All products, including repeated visits, have the specified positive
lengths. A pass means the presented group is trivial. Taking
$r=2,s=3$ gives the previous equations with the row starting at $gi$.

For fixed vectors $r,s$ put $d=\sum_i(r_i+s_i)$. Let $D$ count the
passing numbered triples $(A,B,f)$. Then
$$
 \begin{aligned}
    D &\le 48(10m+2d)\, S_{20m+4d},\\
    D &\le 48(2d)\, S_{4d} \qquad\text{if all }r_i,s_i\ge2 .
 \end{aligned}                                                   \tag{3}
$$
The second line also counts all choices of $A,B$.
In particular it gives $D\le480m S_{20m}$ for the fourth and
third powers. For fixed $m,d$ one can allow all the vectors at cost
at most $\binom{d-1}{2m-1}$. Either an unbounded logarithmic count
per $d$ at fixed vectors, or one after summing over vectors, would
suffice for the lower bound.

## The fixed turns

Set $q_0=LA^{-1}$ and $q_1=B L^{-1}$. These are prefixes of
$L$ and $L^{-1}$ respectively, by cycle counts. Give letter $u_i$
source $V_{fi}$ and target $R_i$. Name its occurrences $P_j$
for position $j$ on a left side of (2), and $N_j$ for position
$j$ on a right side. Each position exists once on the indicated
cycle, since $f,g,B$ are permutations and the lengths are constant
on the specified cycles. Read a word as left side followed by the
inverse right side. The turns are
$$
\begin{array}{ll}
 R_t[P_j]\ V_{Lt}[P_{j+1}] & 1\le j<r_t,\\
 R_t[P_{r_t}]\ R_{q_0t}[N_{s_{q_0t}}],&\\
 V_t[N_j]\ R_t[N_{j-1}] &2\le j\le s_t,\\
 V_t[P_1]\ V_{q_1t}[N_1].&
\end{array}                                                       \tag{4}
$$
Indeed at the first sign change $t=g^{r_i}i$ and
$f^{-s_{Bi}}Bi=q_0t$ by (1). At the other sign change
$V_{Bi}=V_{q_1Li}$ and the start is $V_{Li}$.
In particular all the turns are fixed before $f$ is chosen.


## Two noncrossing lists

Take the common cyclic order $V_0,R_0,V_1,R_1,\ldots$. In the first
copy use the following consecutive lists, omitting ranges that are
empty.
$$
 \begin{array}{ll}
 V_i:& P_{r_{L^{-1}i}},\ldots,P_1,\ N_1,\ldots,N_{s_i},\\
 R_i:& N_{s_i-1},\ldots,N_1,\ P_1,\ldots,P_{r_i-1}.
 \end{array}
$$
In the second copy use only $R_i$ with list $N_{s_i},P_{r_i}$.
The second copy links the second port at each position to the first
at its $q_0$ successor. In the first copy the links between neighbours
are nested in each gap. Removing those links leaves $P_1,N_1$ at
every $V_i$, with the first port linked to the second at its $q_1$
successor. These matchings are noncrossing since $q_0$ runs in the
forward order on each block and $q_1$ in reverse, with noncrossing
blocks in both cases. The cyclic order at an end is its first list
followed by its reversed second list. At $V_{fi}$ this gives
$P_{r_i},\ldots,P_1,N_1,\ldots,N_{s_i}$, and at $R_i$ the opposite
order.

Use the [neutral moves](three-occurrences-per-variable-in-the-free-mother.md#putting-all-three-slots-in-the-required-copy)
to move all the $R_i$ ports of the first copy to the second,
one by one from the back to the back. The result there is
$$
            N_{s_i},P_{r_i},\ldots,P_1,N_1,\ldots,N_{s_i-1}.
$$
Move the first port out at the front and back in at the back.
The list at $R_i$ now agrees exactly with the one at $V_{fi}$.
The $r_i+s_i$ moves per $R_i$ use one neutral slot in the preceding
gap and $r_i+s_i-1$ in the following gap. Each move replaces the
old port by a shared neutral slot and matches its other copy to
the moved port. Suppressing these slots restores all of (4).

Apply the [signed word transfer](signed-words-between-two-orders-with-neutral-letters.md)
in $F(t,p,q)$ with returns $t,p,q,pt,qt,qp^{-1}$. There are $2m$
neutral symbols, $m$ variables and $2d$ occurrences including
the neutral slots. The degree is $10m+2d$. List sizes are fixed
by the alternating position types. The variable identification
recovers $f$, and undoing the moves recovers $q_0,q_1$, hence $A,B$.
This proves the first line of (3).

When $r_i,s_i\ge2$ the first and third families in (4) connect
all the ends in the indicated cyclic order. The opposite rotations
above are plane by the noncrossing calculation. Apply the
[single walk transfer](a-single-walk-group-in-the-three-layer-action.md#arbitrary-words-and-triangles)
directly to the $d$ occurrences of (2). There are at most 48 readings
of the system with its end rotations. Specify the port $R_0[P_1]$
in at most $2d$ ways. At a known end one port determines all its
ports in their prescribed rotation since the lengths are given.
The links $R_i[P_1]$ to $V_{Li}[P_2]$ and $V_{Li}[N_2]$ to
$R_{Li}[N_1]$ now determine every name. This recovers (4) and the
end registration even with loops or parallel links, giving the
second line.


## Cycle sums at movable cuts

Suppose $F=G=1$. Then $B=g A^{-1} g^{-1}$ and
$fBf^{-1}=L A^{-1} L^{-1}$. Over any field take $x$ constant
on the orbits of $B,L A L^{-1}$. Put $y_i=x_i-x_{fi}$.
It is $B$-invariant, and its sums on the $f$-cycles are zero.
For each $g$-cycle $J$ put $p_J=(r_i+1)/|J|$ for $i\in J$.
The left side of the additive equation (2) minus the right side at
$i\in J$ is exactly
$$
                     p_J\sum_{t\in J}(x_t-x_{Lt}).                \tag{5}
$$
Indeed the left sum consists of $p_J$ whole cycles less $y_i$,
the right sum is $-y_{Bi}$, and $f(J)=L(J)$ as sets.
Consequently on a pass the kernel of (5) on these $x$ is precisely
the subspace fixed by $f$ there.

For instance take $r=2,s=3$, $g^3=f^4=1$. Suppose two different
$g$-fixed names $c,d$ are fixed by $B$, and both $A,B$ preserve the
interval from just after $c$ through $d$ in $L$ order. Its
indicator $x$ is fixed by $B,LAL^{-1}$, since $A$ also fixes $c,d$.
Only the jumps at $c,d$ contribute to (5), with multipliers three.
But $y_c=x_c-x_{Lc}$ is nonzero modulo three. This rules out two
such independently movable cuts in one passing block.

[Turn and cycle-sum checks](verify_variable_signed_runs.py)
