# Factorial registrations with fixed pins in the order-three square

For every positive $m$ there are fixed transitive plane coefficients
$Y,Z$ on $12m$ names, and a fixed mask with just $m$ zeros, for which
at least $m!$ distinct permutations $t$ satisfy
$$
  t^3=1,\qquad t^2=YtZ,\qquad
  \langle x_i\mid x_i x_{ti}=x_{Zi}^{\epsilon_i}\ \text{for all } i\rangle=1 .
$$
In particular at least $m!/(12m)$ distinct simultaneous conjugacy
classes occur. Both coefficients are prefixes of a common full cycle.

These are the [masked equations](pinned-targets-in-the-order-three-square.md).
The [unmasked transfer](a-universal-parallel-path-test-and-the-cubed-permutation.md)
requires the original words. A transfer of the masks here to the sphere
count remains open.

## Conventions

Compose rightmost first. When $t^3=1$ put
$$
  A=Zt,\qquad Z=At^{-1},\qquad D=tA,\qquad Y=D^{-1}.
$$
Then
$$
        YtZ=A^{-1}t^{-1}tAt^{-1}=t^{-1}=t^2,\qquad ZD=A^2 .
$$
The plane test is $cZ+cD+c(A^2)=12m+2$ with joint transitivity.
A cut at site $a$ means $\epsilon_{t a}=0$. Reading the row at $t a$
gives
$$
        x_{t a}x_{t^2a} =
        \begin{cases}
              x_{A a},&a\text{ uncut},\\
              1,&a\text{ cut}.
        \end{cases}                                               \tag{1}
$$

## A starting list of odd cycles

Take a cyclic permutation $\alpha$ of $2m$ indices and on three
names per index set
$$
   A_0=\prod_i (u_i\ d_i\ c_i),\qquad
   t_0=\prod_i(u_{\alpha i}\ c_i\ d_i).
$$
The cuts are all $u_i$. The row at $d_i$ forces $x_{u_{\alpha i}}=1$.
The row at $c_i$ then forces $x_{d_i}=1$, and the cuts force
$x_{c_i}=1$. The permutation $Z_0=A_0t_0^{-1}$ has cycles
$(u_i\ c_{\alpha^{-1}i}\ d_i)$, and $D_0=t_0 A_0$ acts by
$\alpha$ on the $u$ names, by $\alpha^{-1}$ on the $c$ names
and fixes the $d$ names.

## The arbitrary bijection

Divide the indices in advance into two sets $I,J$ of size $m$.
Add three names $h_i,p_i,r_i$ for every $i\in I$ and three names
$k_j,q_j,s_j$ for every $j\in J$. In the old $A_0$ cycles insert
$h_i$ just after $u_i$ for $i\in I$, and $k_j$ just after $u_j$
for $j\in J$. Keep all $t_0$ cycles unchanged. For **any** bijection
$\beta:I\to J$, and $j=\beta i$, add
$$
       A:\ (p_i\ q_j\ r_i\ s_j),\qquad
       t:\ (p_i\ q_j\ h_i)(s_j\ r_i\ k_j).                      \tag{2}
$$
Cut just the $q_j$. In the original numbering of the rows this
means precisely $\epsilon_{h_i}=0$ for $i\in I$, with all other
entries one.

Here is the full coefficient computation. In the following lists
$j$ ranges over $J$ independently of $i\in I$. The $Z$ cycles are
$$
  (u_i\ c_{\alpha^{-1}i}\ h_i\ r_i\ p_i\ d_i),\qquad
  (u_j\ c_{\alpha^{-1}j}\ k_j\ s_j\ d_j),\qquad (q_j).
$$
In $D$, take the single cycle through the $u$ names in $\alpha$
order. Replace $u_i$ by $u_i,p_i,h_i$ and $u_j$ by $u_j,s_j,q_j,k_j$.
Also keep the $\alpha^{-1}$ cycle on the $c$ names and fix the
$d$ and $r$ names. These formulas follow directly by applying
$t^{-1}$ then $A$, or $A$ then $t$. They do not involve $\beta$.
Each $Z$ cycle meets the long $D$ cycle, so the pair is transitive.
There are $3m$ cycles of $Z$, $3m+2$ of $D$ and $6m$ of $A^2$,
as $A$ has $3m$ four-cycles. This proves the plane equality.

For the common prefix statement, begin with $P=Y$. As long as
$P$ has more than one cycle, there are two sites in a common cycle
of $P^{-1}Z$ and in different cycles of $P$, by transitivity.
Right multiply $P$ by their transposition. This merges two cycles
of $P$, splits a cycle of $P^{-1}Z$ and keeps transitivity by
coarsening the first partition. Thus the plane equality persists.
The resulting full cycle has $Y$ as prefix by successive merges
and $Z$ as prefix by the equality.

## The words and readback

Suppress the indices in (2). Rows $p$ and $r$ of (1) give
$x_q x_h=x_q$ and $x_k x_s=x_s$, so $x_h=x_k=1$.
Row $q$ is cut and gives $x_h x_p=1$, hence $x_p=1$.
Row $s$ gives $x_r x_k=x_p$, hence $x_r=1$.
All old rows now reduce to the starting list, since the extra
targets $h,k$ have value one. Finally $h,k$ give
$x_p x_q=x_{d_i}$ and $x_s x_r=x_{d_j}$, respectively, killing
the last letters. This uses cancellation in arbitrary groups.

The image of $p_i$ under $t$ reads $q_{\beta i}$, proving the
named count. A simultaneous relabelling between any two of these
systems commutes with the same transitive $Y,Z$ and is determined
by one site image. This gives the claimed class count.

Keeping all targets in (1) would leave the equation $x_p=x_r$
in place of $x_p=1$. More precisely the unmasked presentation
is free on the $m$ letters $x_{p_i}$. After the same cancellations
the only remaining values are $x_r=x_p$ and
$x_q=x_s=x_p^{-1}$ in each pair. These assignments also solve
every unmasked row for arbitrary choices of the $x_p$. Thus the
pins are essential in this family.

[Checks](verify_factorial_order_three_pins.py) construct the
coefficients both ways, verify a common prefix order, and compare
the two presentations by free reductions.
