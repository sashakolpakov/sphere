# A full cycle and seven-letter words in the positive cube

Permutations act rightmost first. Take $m=3r+1$, $r\ge 0$, and
fix three permutations $H,A,V$ on $m$ names, transitive together,
such that
$$
           c(A)+c(HA^{-1})+c(V)+c(HV)=2m+2.                  \tag{1}
$$
The unknown $X$ is one full cycle. Require
$$
              X^2 V X^{-2} A=A X^3 H .                      \tag{2}
$$
Put $T=X^3H$. On generators $x_i$ put $r_i=x_i x_{X i}$.
The group test is
$$
 \left\langle x_i\ \middle|\
           x_{X^{-1}i}x_i x_{X i}=r_{A T^{-1} i}^{-1}r_{A i}
                 \quad\text{for all }i\right\rangle
                    \ \simeq\ C_3.                          \tag{3}
$$
For fixed $H,A,V$ the number of passing $X$ is at most
$$
                 48(88m)^2(12672m)\,S_{528m}.               \tag{4}
$$
Thus an unbounded log count per name suffices even in this
full-cycle test. We prove (4) by injecting into the
[positive cube](a-positive-cube-equation-in-the-klein-mother.md)
on $11m$ names at **one fixed numerical pair** of coefficients.

## The coefficients

Condition (1) has a description by two pairs. Use $H,A^{-1}$
and $H,V$, and write $o_1,o_2$ for their joint orbit counts.
Join the two containing orbits by one edge per $H$ cycle. This
bipartite graph is connected by transitivity. For the two pairs
define the nonnegative integers $g_1,g_2$ by the cycle identities
$$
\begin{aligned}
 c(H)+c(A)+c(HA^{-1}) &=m+2o_1-2g_1,\\
 c(H)+c(V)+c(HV)&=m+2o_2-2g_2.
\end{aligned}
$$
Then (1) says $g_1+g_2=o_1+o_2-c(H)-1$. Thus (1) holds exactly
when both pairs are plane on each orbit and the graph is a tree.

Put $\delta=X^3$, $q=X^{-1}$ and $\lambda=X^2=q\delta$.
For the calculation temporarily number the names by
$\mathbb Z/m$ in $\delta$ order. Thus $\delta$ adds one,
$X=\delta^{-r}$ and $q=\delta^r$. On $\mathbb Z/n$ for $n=11m$
let $W$ add $w=11r+4$, so $3w=n+1$ and $W^3$ adds one.
Use the three active sites
$$
                 a_i=11i,\qquad b_i=11i+2,\qquad c_i=11i+8.
$$
Define $C$ on these sites by
$$
         C a_i=a_{Ai},\qquad C b_{Ai}=c_{Hi},\qquad C c_i=b_i
$$
and fix all remaining sites. Put $D=W^2 C W$. Off the sites
$W^{-1}a_j,W^{-1}b_j,W^{-1}c_j$, $D$ adds one. On these sites
it jumps to the successor of the $W^{-1}$ translate of their
$C$ image. In particular the first returns of $D$ to the active
sites are
$$
\begin{array}{c|c|c}
 \text{start}&\text{end}&\text{length}\\\hline
 a_i& b_i & 2\\
 b_i& a_i & 4\\
 c_i& c_{V i} & 5 .
\end{array}                                                   \tag{5}
$$
Indeed the $b_i$ path hits $W^{-1}c_{q i}=11i+4$, then $11i-1$
and $a_i$. The $c_i$ path hits $W^{-1}b_{\lambda i}=11i+9$.
Writing $j=A^{-1}\lambda i$, the next two sites are
$11(H j-r)+5$ and $11(H j-r)+6$. The next is
$W^{-1}a_{\delta H j}=11(H j-r)+7$. Its image is
$c_{\lambda^{-1} A\delta H j}=c_{Vi}$ by (2).
The return lengths sum to $n$, so all $D$ cycles are used.

Consequently transitivity of $C,D$ is precisely that of $H,A,V$.
Indeed $a_i,b_i,c_i$ are joined by (5) and $C$, and on the indices
one can follow $A,H,V$. Conversely their orbits respect all steps.
We have
$$
        c(C)=8m+c(A)+c(HA^{-1}),\qquad
        c(D)=m+c(V),\qquad c(CD)=c(HV).
$$
For the last count apply $C$ at the end of each return in (5)
and follow the three steps back to the starting list.
Thus (1) gives the required sum $n+2$.

The temporary numbering has no cost. Keep the original numerical
names on $a_i,b_i,c_i$. Name each inactive site by the starting
active site and its step number on one of the paths (5). Both
$C,D$ are now independent of $X$. The first return of $W^3$ to
the $a$ list recovers $\delta$ and hence $X=\delta^{-r}$.

## Integrating along the full cycle

The positive cube words have one letter $z_j$ per site and impose
$$
                         z_j z_{W C j} z_{W^2 C j}=1 .          \tag{6}
$$
We work with assignments into an arbitrary group. To integrate,
take $f_0=1$ and define $f_{l+1}=f_l z_{W^l 0}$ for all
integers $l$. Write $h=f_n$, so $f_{l+n}=h f_l$. For
$g_j=f_{3j}$ this gives
$$
         g_{j+n}=h^3 g_j,\qquad z_j=g_j^{-1} h^{-1} g_{j+w}.
$$
Conversely arbitrary $h,g_j$ with this period and $g_0=1$ recover
the $f_l$ uniquely since $3$ is coprime to $n$. The normalization
can be dropped if we work modulo
$$
                   (h,g_j)\longmapsto (s h s^{-1},s g_j)
                                                               \tag{7}
$$
for one common $s$. Equations (6) become
$$
          g_{j+w}^{-1} h g_j
                  = g_{C j+w}^{-1} h g_{C j+1}.                \tag{8}
$$
Indeed the last two steps in (6) give $g_{C j+w}^{-1}h g_{C j+1}$.
Either index $j$ or $C j$ in (8) can be lifted by any period
without changing that side.

At every inactive site (8) identifies $g_{j+1}=g_j$. Denote
the values on $a_i,b_i,c_i$ by $\alpha_i,\beta_i,\gamma_i$,
each extended to integer indices by left multiplication by $h^3$
on adding $m$. The values at $a_i+w,b_i+w,c_i+w$ are respectively
$\gamma_{i+r},\gamma_{i+r},\beta_{i+r+1}$.
At $c_i$ equation (8) gives
$\beta_{i+r+1}=\gamma_{i+r}$, hence $\gamma_i=\beta_{i+1}$.
Write
$$
                           v_i=\beta_{i+r+1}^{-1}h\beta_i .
$$
The two remaining rows, at $a_i,b_{Ai}$, give
$$
      \beta_{i+r+1}^{-1} h\alpha_i
            =v_{Ai}=\beta_{T i+r}^{-1} h\alpha_{T i}.
$$
Here one uses $T i=H i+1$ modulo $m$, taking the same lift of
$T i$ in both factors. The first equality eliminates $\alpha_i$.
The second at $T^{-1}i$ now gives exactly
$$
           \beta_{i+r}^{-1}\beta_{i+r+1}
                               =v_{A T^{-1}i} v_{Ai}^{-1}.       \tag{9}
$$

## A single label per name

Set $x_i=\beta_i^{-1} h\beta_{i-r}$. It is periodic of period
$m$ and invariant under (7). Because $m=3r+1$,
$$
\begin{aligned}
 x_i x_{X i}
     &=\beta_i^{-1}h^2\beta_{i-2r}=v_i^{-1},\\
 x_{X^{-1} i} x_i x_{X i}
     &=\beta_{i+r}^{-1}h^3\beta_{i-2r}
       =\beta_{i+r}^{-1}\beta_{i+r+1}.
\end{aligned}
$$
Thus (9) gives exactly (3).

There is a unique inverse modulo (7). Normalize $\beta_0=1$.
Multiplying the $m$ letters from $x_0$ around $X$ gives
$h^m\beta_{-rm}=h^{m-3r}=h$, fixing $h$. Now use
$$
            \beta_{i-r}=h^{-1}\beta_i x_i,\qquad
            \beta_{i+m}=h^3\beta_i .
$$
These determine all $\beta_i$ since $X$ is full. The only
consistency needed is the return after $m$ steps, precisely
the product defining $h$. Recover $\alpha,\gamma$ and the
inactive sites as above, and normalize $g_0=1$ by (7). All
operations use group words, so applying the inverse procedures
to the universal assignments yields mutually inverse group
homomorphisms. This proves the full nonabelian test. Applying
the positive cube estimate with $n=11m$ and order three proves
(4).

[Checks of the common coefficients, the order of the steps and
the word transformations](verify_full_seven_cube.py).
