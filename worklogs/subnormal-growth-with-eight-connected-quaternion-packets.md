# Subnormal growth with eight connected quaternion packets

Let $C_n$ count the index-$n$ passing subgroups of the quaternion mother kernel $T$, up to conjugacy, for which all eight local triples are transitive and the sheet stabilizer is subnormal in $T$. For absolute constants,
$$
       \log(1+C_n)=O((\log(2n))^2),\qquad
       \log C_{2^r}=\Theta(r^2)\quad(r\longrightarrow\infty).
$$
Even the lower bound uses actions with finite 2-group image. The eight connected packet condition is significant: general subnormal subgroup growth of a finitely generated group has an exponential upper bound, and achieves exponential growth for nonabelian free groups. [Lubotzky–Segal, Chapter 2](https://math.huji.ac.il/~alexlub/BOOKS/subgroup%20growth/subgroup%20growth.pdf#page=52)

## Computing a normal step from the peripheral orders

Let $G$ have a fixed finite list of peripheral words and $\Delta$ a finite-index subgroup normally generated inside itself by their based first returns. For an intermediate $H$, let $r_j$ range over the based first returns at $G/H$. Put $D=\langle\!\langle\Delta\rangle\!\rangle_H$, and write $e_j$ for the order of $r_j$ in $H/D$. Then
$$
                     D=\langle\!\langle r_j^{e_j}:\text{all }j\rangle\!\rangle_H.
$$
The normal closure on the right is contained in $D$. Every final first return is an $H$-conjugate of a power of some $r_j$. Its exponent is a multiple of $e_j$ because it closes on $H/D$. The right side therefore contains the final first returns, hence $\Delta$ and its $H$-normal closure $D$.

Start at $H_0=G$ and iterate $H_{i+1}=\langle\!\langle\Delta\rangle\!\rangle_{H_i}$. If $\Delta$ has a subnormal chain, induction down such a chain proves that the canonical descent reaches $\Delta$. In fact reaching $\Delta$ is equivalent to the existence of a chain whose relative steps give **each old peripheral return uniform cycle lengths on that fibre**, even when the candidate chain steps are not assumed normal. To see the converse, let $B_i$ be such a chain. The normal closure in $B_i$ of the powers prescribed by that step lies in $B_{i+1}$ by uniformity and contains $\Delta$ by the preceding divisibility argument. Inductively $H_i\le B_i$ implies $H_{i+1}\le B_{i+1}$. The forward direction follows from regularity of each normal step. [Earlier canonical closure descent](regular-block-towers-in-a-relative-schreier-filling.md)

For arbitrary packets at a stage of absolute degree $k$ and relative degree $d$, choosing all the orders costs at most $O(k\log d)$ bits. Summing over the chain gives $O(n)$, since $\sum k\log d\le\sum kd\le2n$. This also follows directly from the general bound on subnormal subgroup growth. For the eight-connected sector one can encode only the orders that exceed one.

## At most three active returns per packet at each stage

In a passing eight-connected action every projected packet remains connected. Its corresponding rotation is planar at every intermediate level. Indeed a relative degree-$d$ projection between connected packet rotations has Euler characteristic
$$
           \chi_{\rm up}=d\chi_{\rm down}
                 -\sum_j (d-c(\rho(r_j))),
$$
where $j$ runs through the old peripheral cycles of that packet, and $\rho(r_j)$ is the transport on the relative fibre. This follows by subtracting $2kd$ from the upstairs cycle sum, with $k$ the old degree. A connected orientable rotation has Euler characteristic at most two and even. If its cover has characteristic two then the projected rotation also has characteristic two. Descend from the passing action to apply this to every successive canonical quotient.

The ramification sum at a relative degree-$d$ step is consequently $2(d-1)$ per packet. For the regular relative action, order $e_j$ contributes $d(1-1/e_j)$, at least $d/2$ if $e_j>1$. Hence at most three orders exceed one in each packet when $d>1$. At absolute degree $k$ each packet has $2k+2$ peripheral cycles, so describing at most 24 active indices and their orders costs $O(\log(2n))$ bits. The exact normal-closure formula recovers the next subgroup from those data. There are at most $\log_2 n$ strict steps. This proves the upper bound, including for rooted subgroups.

## Binary lower bound from the two-sheet section

Use the [two-sheet section](eight-connected-quaternion-packets-from-two-sheet-return-cycles.md) of the mother. On $m$ sites choose $A=X^{-1}$ for the numerical successor $X$, and $B=Z$, so the planarity requirement is $c(Z)+c(ZX)=m+1$. Write $L(m)$ for the number of such named $Z$ for which $\langle X,Z\rangle$ is a 2-group. Then
$$
             L(2^r)=\prod_{i=0}^{r-1}(2^i+1).
$$
Here is the binary voltage argument, also used with an additional support condition for the [full-cycle barbell](sharp-growth-of-the-subnormal-full-cycle-barbell-towers.md#recovering-a-positive-proportion-of-the-choices-at-every-doubling).

Put $m=2b$. Any 2-group containing the full $X$ contains a central involution. It commutes with $X$, hence must be $X^b$. Thus $Z'$ commutes with $X^b$ and descends modulo $b$ to a permutation $Z$. Conversely a lift of a 2-group on the $b$ blocks remains in a 2-group, since its kernel on the blocks lies in $(C_2)^b$. The connected rotation given by the full cycle and $Z'$ descends to a connected planar rotation by the Euler calculation above, using three peripheral cycles types $X,Z',Z'X$. Equivalently its Euler characteristic on $m$ sites is $1+c(Z')+c(Z'X)-m$.

Over a fixed planar parent $Z$, a lift is uniquely specified by $b$ bits $u_j$ with
$$
       Z'(j+bs)=Z(j)+b(s+u_j\bmod 2),\qquad 0\le j<b.
$$
Form the graph with vertices the cycles of $Z$ and $W=ZX$ on $b$ sites. Edge $j$ joins the $Z$-cycle of $j$ to the $W$-cycle of $X^{-1}j$. The two rotations on edge names are $Z$ and $XWX^{-1}=XZ$. They generate a transitive group because they generate $X$. The graph has $b$ edges and $c(Z)+c(W)=b+1$ vertices, so it is a tree. In addition to the full $X$-cycle, exactly one of the $Z$- and $W$-cycles must have nonzero voltage for the upstairs rotation to have Euler characteristic two. For a $Z$-cycle its voltage is the sum of the incident $u_j$. For a $W$-cycle add to that sum the contribution of the unique crossing $b-1\to0$ by $X$, which is one at the vertex containing $b-1$ and zero elsewhere. Any specified second active cycle gives an even-sum vector on the tree after this fixed contribution is removed. Leaf elimination gives exactly one set of edge bits. All $b+1$ choices work, so $L(2b)=(b+1)L(b)$ with $L(1)=1$.

The stabilizer of such an action in the rank-two section is subnormal because its permutation group is a finite 2-group. Taking preimages preserves subnormality in the index-two seed $H$, and $H$ is normal in $T$. In fact the image of $T$ is a 2-group as well: on the two blocks it lies in a wreath product of two copies of the relative image with $C_2$, after transporting the block coordinates. The section's recovery bound loses at most $2m$ classes. Thus
$$
   C_{2^{r+1}}\ \ge\ \frac{1}{2^{r+1}}\prod_{i=0}^{r-1}(2^i+1),\qquad
   \log C_{2^{r+1}}\ \ge\ \frac{\log 2}{2}r^2-O(r).
$$
This establishes the matching quadratic order in $\log n$ along powers of two.
