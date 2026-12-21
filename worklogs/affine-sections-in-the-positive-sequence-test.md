# Affine sections in the positive sequence test

Use the [single fibre cycle](imprimitive-sections-in-the-positive-sequence-test.md)
on $m$ base sites. Suppose the fibre has a quotient onto $\mathbb F_p$,
with $p$ prime, such that $\delta$ induces $t\mapsto t+1$ and the
$\eta_i$ induce $t\mapsto r_i t+w_i$. The quotient may be the full
fibre. **At a pass every $r_i$ is $1$ or $-1$.** Thus such a quotient
has cyclic or dihedral image. The slopes need not be assumed equal.
The proof requires only full rank after the pin in characteristic $p$.

## A transport identity for the base

Write $P_j,\pi,g,\rho_j$ for the base permutations in the
[positive sequence test](positive-products-along-a-sequence-of-permutations.md).
Let $r_i$ be labels in any group whose forward products on all
base paths are one. Set
$$
 b_{0,i}=1,\qquad b_{j+1,P_j i}=b_{j,i}r_i\quad(0\le j\le k).
$$
Thus $b_{k,i}=1$, and $b_{k+1,g i}=b_{1,i}$. Put
$s_{j,i}=b_{j+1,i}b_{j,i}^{-1}$. Then for $0\le j\le k$,
$$
              s_{j,\rho_j z}=s_{0,z}=r_{\pi^{-1}z}.                 \tag{1}
$$

Indeed set $E_j=\rho_{j+1}^{-1} P_{j+1}\rho_j$ for $0\le j<k$.
These permutations are conjugate to $P_{j+1}P_j^{-1}$, and
$E_{k-1}\cdots E_0=\pi g\pi^{-1}$ is full. Their total length is $m-1$,
so the incidence graph on the $m$ row names and the cycles of all
the $E_j$, including fixed points, is a tree. It is connected with
$km$ edges and $km+1$ vertices. Give edge $(j,z)$ the label
$$
 s_{j+1,\rho_{j+1}z}\,s_{j,\rho_jz}^{-1}
     =b_{j+2,\rho_{j+1}z}\, b_{j+2,\rho_{j+1} E_j z}^{-1}.
$$
At each row name the reverse product over increasing $j$ is one,
since the two end values are equal. At each cycle vertex the forward
product in cycle order is one by the displayed right side. Removing
leaves proves (1). It also proves
$$
                      b_{j+2,P_j i}=b_{j+2,P_{j+1}i}.             \tag{2}
$$

## The seam and reciprocal weights

Now take the labels $r_i$ to be the slopes on the quotient fibre.
Their base products are one by the required fibre permutations.
When starting from $(z,t)$, write $t_j$ for the second coordinate
before step $j$. Its slope in $t$ is $b_{j,\rho_jz}$. For an integer
$h$ define a square matrix $A_h$ and column $B_h$ by
$$
 \begin{aligned}
 (A_h v)_z&=\sum_{j=0}^{k-1} b_{j,\rho_jz}^h v_{\rho_j z},\\
 B_h(z)&=[z=\pi\lambda]-
       \sum_{\substack{0\le j<k,\ j>s\\\rho_j z=\lambda}}
                     b_{j+1,P_j\lambda}^h .
 \end{aligned}
$$
Here $s$ is the seam cut. By (1),
$l_h(z)=1-r_{\pi^{-1}z}^h$ is a left nullvector of $A_h$.
Indeed the terms in column $i$ telescope from $b_{0,i}^h$ to
$b_{k,i}^h$. Applying (1) at step $j+1$ and then (2) gives
$$
 \begin{aligned}
 l_h B_h
   &=1-r_\lambda^h-\sum_{j=s+1}^{k-1}
       (b_{j+1,P_j\lambda}^h-b_{j+2,P_{j+1}\lambda}^h)\\
   &=1-b_{s+2,P_{s+1}\lambda}^h.
 \end{aligned}
$$
For $h=-1$, the column $B_{-1}$ is $A_{-1}(w_i/r_i)_i$.
This follows by telescoping $t_j/b_{j,\rho_jz}$ along each path,
since $t_k=t+[z=\pi\lambda]$. Hence
$b_{s+2,P_{s+1}\lambda}=1$ and in particular $l_1 B_1=0$.

## The rank obstruction

Suppose some $r_i^2\ne1$, so $p\ge5$ and $l_1\ne0$.
Use additive variables on the quotient fibre and all the path rows
before pinning. The resulting square matrix $M$ sends constant-fibre
columns to constant-fibre columns by $A_0$. Thus
$\dim\ker M$ is at least the nullity of the map modulo these columns,
by subtracting the dimensions of domain and range. A kernel of
dimension two already contradicts a pass. Pulling the solutions back
to the full fibre preserves independence, and a single pin kills
at most one dimension even before a path row is omitted.

Modulo constant-fibre columns, linear functions $v_i t$ map by $A_1$.
Thus corank at least two of $A_1$ suffices. In the remaining case
$l_1$ spans the left kernel and $B_1$ is in the range.
Test the variables
$$
                        z_{i,t}=(r_i t+w_i)^2-t^2.
$$
On each row their sum telescopes except for the seam steps. It is
$$
 t_k^2-t^2-\sum_{\substack{0\le j<k,\ j>s\\\rho_j z=\lambda}}
                       (t_{j+1}^2-(t_{j+1}-1)^2).
$$
Its linear coefficient is $2B_1$. One can cancel this coefficient
using variables linear in $t$. The result has a nonzero quadratic
part in at least one input column and constant output on each fibre.
It gives a second kernel vector modulo constant-fibre columns,
independent of the one from $\ker A_1$. This proves the claim.


## A centralizer before taking an affine quotient

For arbitrary sections replace $r_i$ in the recursion by the full
permutation $\eta_i$, using **right actions** here, and include the
seam itself,
$$
           b_{j+1,P_j i}=b_{j,i}\eta_i\delta^{[j>s,\ i=\lambda]}
                         \qquad(0\le j\le k).
$$
Then $b_{s+2,P_{s+1}\lambda}$ centralizes $\delta$, so is a
power of the full cycle $\delta$.

Indeed $b_{k,g z}=\delta^{[z=\pi\lambda]}$ by the permutation
test. Thus $s_{k,g z}=\delta^{[z=\pi g\pi\lambda]}s_{0,z}$.
On the same incidence tree use the same edge differences of
$s$ as above. The reverse product at each row vertex is one
except at $\pi g\pi\lambda$, where it is $\delta$.
At the cycle vertices the calculation is unchanged except
at $(s,\rho_s^{-1}\lambda)$. The edge there has label
$b_x\delta b_y^{-1}$ in place of $b_x b_y^{-1}$, with
$x=(s+2,P_s\lambda)$ and $y=(s+2,P_{s+1}\lambda)$.
Thus the forward product on that cycle, starting just after
this edge, is $b_y\delta b_y^{-1}$.

Prune leaves outside the path between the exceptional row and
cycle vertices. All pruned edges have identity label. Along the
path, the labels alternate between $\delta$ and $\delta^{-1}$,
starting and ending with $\delta$ since the path has odd length.
This proves $b_y\delta b_y^{-1}=\delta$.

[Checks](verify_affine_duality.py) verify the base transport over
a nonabelian group, the reciprocal seam weights and the affine
rank obstruction.
