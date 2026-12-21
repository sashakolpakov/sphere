# Block returns and local equations for equal binary products

In the [equal products test](equal-binary-products-for-two-images-of-a-full-cycle.md)
write $m=bd$ and
$$
 D\ \text{full},\quad Y=D^2 X^{-1} D^{-1},\quad H=XY^{-1},
 \quad c(X)+c(H)=m+1.
$$
The equations are $z_{H i}=z_i$ and $z_{X i}=z_i z_{D i}$.
For a pass only the trivial assignment is allowed over every group.

## All block quotients

On every system of $b$ blocks of size $d$ for $\langle D,X\rangle$
the induced permutations again pass, and
$$
     e_X+e_H=d-1,\qquad e_W=d\,c(\bar W)-c(W).                       \tag{1}
$$
Each $e_W$ is the sum of transposition lengths of the first
returns on the fibres over the cycles of $\bar W$.

Indeed the equations descend by pulling back assignments. On any
$n$ sites with $D$ full, triviality over the additive group of
a field implies $c(X)+c(H)\le n+1$. The substitution in
[the two closing words](equal-binary-products-for-two-images-of-a-full-cycle.md#eliminating-the-two-closing-words)
works formally with no numerical hypothesis, including $n=1,2$.
There are $c(H)$ variables after identifying the cycles of
$\pi^{-1}D^3\pi^{-1}$ in that substitution, at most
$n-c(X)$ independent comparisons and one last word. Apply this
inequality downstairs. Since
$d(c(\bar X)+c(\bar H))\ge bd+1$, equality follows and
subtraction gives (1).

## All lifts over the identity action of $X$

For this part $\bar X=1$. Then $\bar H=\bar D^{-1}$. We may
use **arbitrary** return $\Delta^{-1}$ of $H$ after $b$ steps.
Take indices $(i,j)$ with $i$ integral, $j$ one of $d$ names,
and identify $(i+b,j)$ with $(i,\Delta j)$. Choose names so
$H$ simply decreases $i$ by one, using propagation by $H^{-1}$.

Write $D(i,j)=(i+1,D_i j)$ and $X(i,j)=(i,X_i j)$. All
lists use $W_{i+b}=\Delta^{-1}W_i\Delta$. Put $T_i=X_i^{-1}D_i$.
The complete construction on $d$ names is
$$
\begin{aligned}
 D_i&=X_i T_i,\qquad T_{i+1}=D_i X_i D_i^{-1},\\
 \Delta D_{b-1}\cdots D_0&\ \text{full},\qquad
     |\Delta|+\sum_{i=0}^{b-1}|X_i|=d-1,\\
 z_{\Delta j}&=z_j,\qquad z_j z_{D_i j}=z_{X_i j}
              \ \Longrightarrow\ z_j=1\quad(\text{all }j).
\end{aligned}                                                       \tag{2}
$$

Indeed the first line is exactly $H D^2=X D X$ on each block.
The next line is the full return of $D$ and (1). The last line
is the original group presentation after identifying $H$ orbits.
Thus to get a lower bound one can count solutions to (2) modulo
simultaneous conjugation on the $d$ names. At fixed $b,d$ the
resulting count is at most $b$ times $R_{bd}$ when $bd\ge3$.
In fact a full cycle has only one block system of any given block
size. After fixing the first block all other names are propagated,
so those $b$ choices suffice.

The group test has an immediate sufficient condition. Every
$T_{i+1}$ cycle has product of the $z$ values one in forward
order, because $z_{D_i j}=z_j^{-1}z_{X_i j}$ telescopes.
Thus values are trivial on fixed sites of any $T_i$, and on their
entire $\Delta$ cycles. In particular an empty intersection of the
supports of $T_1,\ldots,T_b$ suffices.

## Which local choices must be independent

Here are exact constraints even when that intersection is large.
Work over an arbitrary field. For a permutation $P$ also write $P$
for the linear operator sending $e_j$ to $e_{P j}$. Put
$$
 \begin{aligned}
 B(P)&=\operatorname{im}(1-P),\\
 V_i&=B(T_i),\qquad V=\ker(1-\Delta)\cap\bigcap_{0\le i<b} V_i,\\
 W_i&=V_i\cap B(X_i),\qquad L_i=V_i\cap V_{i+1}.
 \end{aligned}
$$
The space $B(P)$ consists of vectors summing to zero on each
cycle. Write $o$ for joint orbit counts and put
$$
 r=o(\Delta,T_0,\ldots,T_{b-1}),\qquad
 h_i=o(T_i,T_{i+1})-o(T_i,X_i).
$$
Every $h_i$ is nonnegative by (2). For each local orbit of
$T_i,X_i$ join the smaller orbits of $T_i,T_{i+1}$ inside it
by a tree. Project all these edges onto the $r$ global orbits,
retaining repetitions and loops.

**Rank theorem.** The projected edges form a tree on $r$ vertices.
Moreover the following map is an isomorphism on a pass
$$
 \begin{aligned}
      G:V&\longrightarrow\bigoplus_{i=0}^{b-1} W_i,\\
       (G_i f)_j &= f_{X_i j}-f_j-f_{D_i j}.                       \tag{3}
 \end{aligned}
$$
This holds over every field and already follows over a given
field from triviality of the additive equations over that field.

To see that the map lands in $W_i$, sum over an $X_i$ cycle.
The first two terms cancel and the last sum is zero since
$D_i$ maps that cycle to a $T_{i+1}$ cycle. For the last
index use $\Delta f=f$ to get $f\in V_b$. On a $T_i$ cycle
the first and last sums cancel since $D_i=X_i T_i$, and
the middle sum vanishes. The kernel is exactly the additive
solution space, by the telescoping argument above.

For dimensions, the sum of two spaces $B(P),B(Q)$ consists
of the vectors with zero sum on every joint orbit, by taking
differences along paths. Since $|X_i|=|T_{i+1}|$, we get
$$
                    \dim L_i=\dim W_i+h_i .
$$
The projected graph is connected. Keeping the original orbit
connections and adding the trees lets us follow $X_i,T_i$ and
$\Delta$, including the full product in (2). Hence
$\sum_i h_i\ge r-1$.

By (2) the domain of the summation map
$$
          \bigoplus_{0\le i<b} V_i\ \oplus B(\Delta)
                           \longrightarrow {\mathbb F}^d
$$
has dimension $d-1$ and its image has dimension $d-r$.
Send $q_i\in L_i$ to a vector in its kernel by taking
$q_0-\Delta q_{b-1}$ at zero, $q_i-q_{i-1}$ for $0<i<b$,
and $(\Delta-1)q_{b-1}$ at the last summand. These entries
belong to the specified spaces since $\Delta V_b=V_0$.
The kernel of this new map is exactly the constant lists with
value in $V$. Consequently
$$
     \dim V\ge\sum_i\dim L_i-r+1
             =\sum_i\dim W_i+\sum_i h_i-r+1\ge\sum_i\dim W_i .
$$
Injectivity in (3) forces equality throughout. In particular
$\sum h_i=r-1$, giving the tree assertion as well as surjectivity.

In particular the group of input vectors for (3) over the integers
maps isomorphically to the corresponding integer target on a pass.
Indeed the kernel of summation above has a field-independent
dimension, and so do $L_i,W_i$ and now $V$. Each lattice defined
by the displayed homogeneous equations therefore reduces onto
the corresponding space at every prime, by integer row and column
reduction. The determinant of (3) in lattice bases is a unit.

[Checks](verify_binary_block_returns.py) compare the fibre equations
with the original permutation words and verify both the dimension
inequality and the forced equalities, including nonidentity returns.
