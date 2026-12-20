# Permuting six-index extensions in the Klein mother

In the [four-block equations](oriented-triple-registrations-in-the-positive-klein-cube.md#a-four-block-family-with-an-explicit-reduction-to-one-letter-per-fibre-index)
of $\Gamma=(C_2\times C_2)*\mathbb Z$, use $m=3t+1$ indices.
Take $S$ with $t$ triples and a fixed point, and put
$$
  |U|=m-c(U),\qquad B=HS^{-1},\quad X=SAS^{-1},\quad Y=S^{-1}HS.
$$
Restrict to $|A|+|H|=2t$. The tests become
$$
   L=X A H Y,\quad c(L)=t+1,\qquad
                 \langle X,A,H,Y\rangle\ \text{transitive}.           \tag{1}
$$
Indeed $B^2S^{-1}=HY$ and $S(A S^{-1} A B^2) S^{-1}=L$.
Use one group letter $p_i$ per index and put
$$
     b'_i=p_{A^{-1}i}^{-1}p_i p_{S i},\quad
     \ell_i=b'_{S i},\quad r_i=p_i b'_i.
$$
Then the entire presentation is
$$
                         \ell_i r_{H i}=1.                            \tag{2}
$$
We count simultaneous conjugacy classes of $A,H,S$ satisfying (1)
with group (2) of order three. Their number is at most
$K^m S_{192m}$ for an absolute $K$. Indeed the
[positive cube comparison](a-positive-cube-equation-in-the-klein-mother.md)
uses $4m$ names, and given the four block colours one recovers
common indices by the $W$ arrows from $a$ to $b$ to $c$ and the
$C$ arrows from $c$ to $d$. The $W$ action on $d$ gives $S$ and
$C$ gives $A,B$. The block colours cost at most $4^{4m}$.

## A forest is necessary

Suppose the group is finite. On indices use one letter $y_i$
per joint $X,H$ orbit and impose one cyclic row
$y_i y_{Si} y_{S^2 i}=1$ per $S$ cycle, including the cube at the
fixed index. This group is a quotient of (2). Send $p_i$ to
$y_{Si}$. Since $S A^{-1}i=X^{-1}S i$, the image of $b'_i$ is
$y_{S^2i}$, and (2) holds. Abelianizing, the number of orbits
is at most $t+1$. It is at least $m-|X|-|H|=t+1$.

Thus the bipartite incidence graph of $X$ and $H$ cycles with
one edge per index is a forest. It has $m+t+1$ vertices and $m$
edges in $t+1$ components. Both $XH$ and $HX$ have exactly one
cycle per component, by deleting leaf edges. If (2) has order
three, the quotient also has order three since all the $y$ can
be sent to a common generator of $C_3$.

It is tempting to keep just $P=XH$ or $P=HX$ and impose the
ordinary positive cube condition $c(P S^{-1} P S)=t+1$.
The examples below satisfy (1) and have order three with **both**
these cycle counts short by $2t/3$.

## An arbitrary permutation through the group equations

Choose $k$ distinct old arrows $j_i\to H j_i$ and a permutation
$\pi$ on their indices. For each $i$ add six indices $0_i,\ldots,5_i$.
Extend $S,A$ disjointly by
$$
             (0_i\,1_i\,2_i)(3_i\,4_i\,5_i),\qquad
                        (2_i\,3_{\pi i})
$$
respectively. Extend $H$ by $(0_i\,5_i\,2_i)$ and insert $4_i$
between $j_i$ and $H j_i$. Now $t$ increases by $2k$ and
$|A|+|H|$ by $4k$.

**For every $\pi$, restriction to the old letters is a bijection
of solution sets over every target group**, with a word inverse.
Write $a_i,b_i,c_i,d_i,e_i,f_i$ for the six new $p$ letters.
The rows at $0,1,2,3$ give, in that order,
$$
 f_i=c_i^{-1}d_i^{-1},\qquad d_{\pi i}=c_i a_i b_i c_i,\qquad
 a_i=b_i^{-2},\qquad d_i e_i=c_{\pi^{-1}i} c_i .
$$
The row at $5_i$ now reads $c_i^2 d_{\pi i}^{-1} c_i a_i=1$,
or $c_i=b_i$. Hence
$$
  d_{\pi i}=b_i,\qquad e_i=b_i,\qquad
  \ell_{4_i}=d_i,\qquad r_{4_i}=d_i^{-1}.
$$
The two rows across the insertion give $d_i=\ell_{j_i}$ and
$d_i r_{H j_i}=1$ using the old $H$. This determines every
letter uniquely and recovers all old rows. In particular the
argument preserves the whole group, including in the absence
of any cycle count hypothesis.

## Exact cost for arrows with $H j_i=S j_i$

Put $u_i=S^{-1}j_i$. On the old indices write $\rho$ for $\pi$
acting on the $u_i$ and fixing the rest. Then
$$
                 c(L_{\rm new})=k+c(\pi)+c(L\rho^{-1}).             \tag{3}
$$
Indeed $Y u_i=j_i$. The new $L$ has cycles
$(0_i\,5_i\,3_{\pi i})$ and sends $1_i\to4_{\pi i}\to1_{\pi i}$.
Its remaining changed arrows are
$u_i\to 2_{\pi^{-1}i}\to L u_{\pi^{-1}i}$.
The joint action remains transitive if it was so before.
The old $H,Y$ cycles only gain subdivisions on old indices,
and the new $H$ and $Y$ cycles and the two sets of transpositions
of $X,A$ connect all six-index sets to old indices.

For an input satisfying (1), equality in the new cycle count
therefore asks exactly for
$$
                   |\rho|+|L\rho^{-1}|=|L|.
$$
Equivalently $\rho$ is a noncrossing permutation in each cycle
of $L$ in its given order. This follows by splitting the cycles
of $L$ once at each transposition in a minimum factorization
of $\rho^{-1}$. Thus each fixed selection allows at most $4^k$
permutations by restriction to the $k$ positions. This is a cost
of the cycle equation alone. With the old indices and the six
local types marked, the new action recovers the permutation on
the chosen arrows. Follow $H$ from $j_i$ to $4_i$, use $S$ to
find $5_i$ and $H$ to reach $2_i$, then $A$ to reach $3_{\pi i}$
and $S$ to find $4_{\pi i}$. Removing the new indices recovers
the old permutations by first return.

## A linear loss under either compression

Take $k\ge1$, an index $o=a_0$ and $k$ triples $(a_i,b_i,c_i)$
of $S$, starting at $i=1$. Take $A=1$ and $H$ the product of
$(a_{i-1},b_i,c_i)$, fixing $a_k$. Writing $c_0=o$, the cycles
of $Y$ are $(c_{i-1},a_i,b_i)$ and a singleton. The two sets of
triples connect all indices. For $k\ge2$, $HY$ has cycles
$$
 (b_1),\quad(o,b_2),\quad
 (a_i,c_i,b_{i+2})\quad (1\le i\le k-2),\quad
 (a_{k-1},c_{k-1},a_k,c_k).
$$
For $k=1$ they are $(b_1),(o,a_1,c_1)$. Thus (1) holds.
Set $y_i=p_{S^2 i}$ in (2), giving
$y_{H^{-1}i}y_{S i}y_{S^2i}=1$.
At $a_k$ this gives the ordinary triple product one. Comparing
its cyclic shifts with the other two rows makes $y$ constant
on the $H$ cycle through $b_k,c_k$, including $a_{k-1}$.
Descending inductively gives every triple product one and
constancy on every $H$ cycle. The fixed row gives $y_o^3=1$,
then the triples in increasing order force $y_{a_i}=y_o$.
The group is $C_3$.

Insert at every $j_i=b_i$ with $\pi=1$. Equation (3) gives
$3k+1$ cycles, as required at the new $t=3k$. For comparison
$P S^{-1}P S$ with $P=XH$ is $X H A Y$, and for $P=HX$ its
cycle count is that of $X Y A H$ by cyclic permutation.
**Both still have just $k+1$ cycles.** To see this, first add
the new triples and transpositions with every $4_i$ fixed by
$H$, before inserting in old arrows. On each set of six the
two products have cycles respectively
$$
        (0,5,2)(1,3,4),\qquad (0,5,3)(1,2,4).
$$
The insertion right multiplies $H$ by $(j_i,4_i)$ and $Y$ by
$(u_i,3_i)$. In the first product the induced right switches
join old indices to $2_i$ and $3_i$, in the second to $5_i$
and $4_i$. Indeed the first switch is conjugated back through
$A Y$ or $A H$, respectively, before the second is applied.
Each switch joins a distinct new cycle to the old indices.
All the added cycles disappear in both products.

The [verifier](verify_klein_six_index_extensions.py) checks the
extension on free letters, the first returns, and the order in GAP
using the original four blocks.
