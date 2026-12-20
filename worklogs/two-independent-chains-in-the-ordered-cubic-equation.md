# Two independent chains of prefixes in the ordered cubic equation

Use [ordered fibers](ordered-fibers-in-the-cubic-equation.md)
with uniform fiber size $d$ on its image. The following two inputs
can be chosen independently. Every solution of their list equations
is determined by a single permutation $p$ on the $m$ blocks. Its
group test has only $m$ letters, regardless of $d$.

Let $F$ be a full order on $m$ names, and set $n=md$, $d\ge1$.
Use the full order $f$ on sites $(i,b)$, $0\le b<d$, which increments
$b$ and sends $(i,d-1)$ to $(F i,0)$. A chain
$$
                 A_0\le A_1\le\cdots\le A_{d-1}\le F
$$
means that for $A_{-1}=1$, $A_d=F$, we have
$$
                   \sum_{b=0}^d |A_b A_{b-1}^{-1}|=m-1
$$
in transposition length. Choose a second such chain $C_b$.

## The two inputs and the exact order condition

Use the function $h_A(i,b)=(A_b i,0)$, putting its entire incoming
list before the outgoing mark, in decreasing order of $b$ within
each fiber. The second function is $t=f h_C f^{-2}$. Put its whole
incoming list after its outgoing mark, in the order transported
from $h_C$ by $f^2$. This second matching is the first kind for
$C$ with shifted names and a cyclic shift of the packet cut. Indeed
the incoming list originally just before the outgoing mark at $s$
is now just after the outgoing mark at $f s$, so just before the
one at $f^2 s$. The latter is exactly the new name of the outgoing
mark of $s$.

For the first matching write $q_{i,b}$ for the incoming position at
$(i,0)$ paired with the outgoing $w_{A_b^{-1}i,b}$.
Thus positions of block $i$ read
$$
         q_{i,d-1},\ldots,q_{i,0}, w_{i,0},\ldots,w_{i,d-1}.
$$
Following the rotation and then the matching gives these cycles.

* The $q_{i,0}$ follow $A_0$.
* The $w_{i,d-1}$ follow $A_{d-1}^{-1}F$.
* For $1\le b<d$, two steps from $q_{i,b}$ visit $w_{A_{b-1}^{-1} i,b-1}$
  and then $q_{A_b A_{b-1}^{-1}i,b}$.

Their total count is $(d+1)m-\sum_b|A_b A_{b-1}^{-1}|$.
The matching is noncrossing exactly at count $md+1$, giving
the chain condition. Conversely even the indicated pairing of
levels is forced if the positions are given, with every chord
joining incoming to outgoing. Assign increments $-1,+1$ to
incoming and outgoing. In a noncrossing matching the interval
strictly between paired positions has total zero. Paired steps
therefore traverse the same two consecutive levels in opposite
directions, forcing the same $b$. This proves the characterization
for both inputs.

## One unknown permutation

Multiplication acts rightmost first. Since $K$ sends active sites
of $h_A$ to active sites of $t$, it sends layer zero to its
$f$-successor layer. The ordered equations determine that $K^2$
takes layer $b$ to layer $b+2$ modulo $d$. Applying this to layer
zero and its successor repeatedly shows that $K$ takes each layer
to its successor. Write
$$
        K=f\,\operatorname{diag}(p_0,\ldots,p_{d-1}),\qquad
        p=p_0,\qquad p_d=F^{-1}p F .
$$
The list test is precisely
$$
           C_b p_{b+1}p_b=p A_b \quad(0\le b<d).              \tag{1}
$$
Indeed $f^{-2}K^2(i,b)=(p_{b+1}p_b i,b)$, including the last layer
because of the conjugation by $F$. Also $f^{-1}K h_A(i,b)=(p A_b i,0)$.
The two fibers are ordered by layer, so there are no further tests.

Thus for a trial $p$ determine $p_{b+1}=C_b^{-1}p A_b p_b^{-1}$
successively and check the final value. Equivalently use
$$
 \begin{split}
       g_0&=A_0,\qquad g_1=A_1 p,\\
       g_{b+2}&= A_{b+2} C_b^{-1}p g_b\qquad(0\le b\le d-2).
 \end{split}                                                   \tag{2}
$$
The only permutation equation is
$$
                       p g_d=F C_{d-1}^{-1}p g_{d-1}.          \tag{3}
$$
For this calculation let $P_b=p_{b-1}\cdots p_0$ with $P_0=1$.
For $0\le b\le d$ the indices in (2) are $g_b=A_b P_b$.
The last equality of (1) after multiplication on the right by
$P_{d-1}$ gives (3) using $A_d=F$. All these steps reverse.

## Ordered group test

Keep one letter $X_i=z_{(i,0)}$ per block. The complete relations,
for $d=2s+1$, are
$$
          X_i X_{g_1 i} X_{g_3 i}\cdots X_{g_{2s+1}i}
                    = X_{g_0 i} X_{g_2 i}\cdots X_{g_{2s}i}.     \tag{4}
$$
For $d=2s$, they are
$$
         X_{g_0 i} X_{g_2 i}\cdots X_{g_{2s-2}i} X_{g_{2s}i}
                    = X_i X_{g_1 i}\cdots X_{g_{2s-1}i}.         \tag{5}
$$
Use each index in the displayed parity progression once.

Indeed $K^b(i,0)=(P_b i,b)$ for $b<d$ and
$K^d(i,0)=(g_d i,0)$. Put $Y_b=z_{K^b(i,0)}$. Then
$$
             Y_0=X_i,\qquad Y_{b+1}=Y_b^{-1} X_{g_b i}.
$$
The equations up to $Y_{d-1}$ define all noninitial letters
exactly once. Two steps give
$Y_{b+2}=X_{g_b i}^{-1}Y_b X_{g_{b+1}i}$.
At the last step impose $Y_d=X_{g_d i}$. These substitutions
give (4) and (5) in the indicated order. For even $d$ the
assignment of all $X_i$ to one free letter always works, so
only odd widths can give a pass in these inputs.

For fixed chains the number of named $p$ satisfying (3) and
giving trivial group in (4) is at most
$48(4md)2^{O(md)}S_{16md+4}$ by the ordered-fiber transfer.
Different $p$ change $K$ already on the first layer.

## One repeated prefix

For example set all $A_b=C_b=A$ for $0\le b<d$, and put
$B=F A^{-1}$, $\rho=A^{-1}p A$. At odd width $2s+1$,
$P_{2a}=\rho^a$ and $P_{2a+1}=\rho^a p$. Thus the equation is
$$
       p F \rho^s p=F\rho^{s+1}
       \quad\Longleftrightarrow\quad
       B^{-1}p B=p^{s+1}(A p A^{-1})^{-1}p^{-s}.
$$
For involutive $p$ this says that $p,A p A^{-1},B^{-1}p B$
commute and have product one. Indeed the product of the first
two involutions in one order or the other must be an involution
or the identity, so they commute. With
$M_i(k)=\prod_{a=0}^{k-1} X_{p^a A i}$ in increasing order,
(4) becomes
$$
              X_i M_{p i}(s) X_{F\rho^s p i}=M_i(s+1).
$$

[Checks of both chains, both width parities and all ordered words](verify_uniform_prefix_fibers.py)
