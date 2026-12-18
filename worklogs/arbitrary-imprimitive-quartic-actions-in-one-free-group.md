# Arbitrary imprimitive quartic actions in one free group

Work in the [quartic sector of the flag mother](a-quartic-permutation-equation-from-the-two-rails.md) $\Gamma=A_4*_{C_3}S_3$. Take $dk$ sites with $d$ residue classes modulo $d$. Allow **every** transport of both coefficients and the unknown permutation that preserves this block system. The two coefficients each have a free parametrization by a shortest factorization of the same full $k$-cycle into $d+1$ factors, identities allowed. At a fixed numerical base, all three lifted permutations come from one subgroup of index $k$ of $F_{2d+1}$. The subgroup test has a single altered Schreier generator word. Neither the degree nor the motion of the coefficients needs to be bounded.

Number a fine site by $dj+i$. Permutations on the $d$ residues compose rightmost first. Words on the $k$ copies act on the right in walking order. Write $R=(0,\ldots,d-1)$ on residues and $T=(0,\ldots,k-1)$ on copies. The full fine clock advances residues by one, using $T$ on the wrap only.

## The coefficient coordinates

Write $c$ for either coarse coefficient. A fine lift is specified by the transports $U_i$ for $i\to c(i)$. The criterion at any size for the doubled matching to be noncrossing is that the cycle counts of the coefficient and of the clock times the coefficient sum to the size plus one.

First $c$ itself must pass this criterion. For $f=Rc$ the sum of cycle counts at fine size is at most $k(\#c+\#f)$, where $\#$ denotes the number of cycles. The transposition triangle inequality gives $\#c+\#f\le d+1$, so the fine sum $dk+1$ forces equality at coarse size.

Construct a bipartite tree with vertices the cycles of $c$ and $f$ and an edge $i$ joining the two cycles containing $i$. It is connected since $f c^{-1}=R$ and has $d+1$ vertices. Root it at the $f$-cycle containing 0.

* At an $f$-vertex use the cyclic word of $U_i$ in forward cycle order. At the root start with 0 and append $T$ at the end, precisely the wrap after $U_{c^{-1}(d-1)}$.
* At a $c$-vertex use the inverse of the cyclic word of $U_i$ in forward cycle order.
* At every nonroot vertex rotate its word to put its parent edge last. Order the children by their occurrence in the resulting word.

Write $H_v$ for each resulting product. Its cycle count counts the fine cycles over that vertex. If $v_0,\ldots,v_d$ are the vertices in preorder, the complete conditions on these permutations are
$$
             H_{v_d}\cdots H_{v_1} H_{v_0}=T,\qquad
             \sum_v |H_v|=k-1,\qquad |h|=k-\#h .                  \tag{1}
$$
The length test is exactly the fine cycle sum. For the product, each nonroot word has the form $C E^{-1}$ with $C$ its child letters and $E$ the parent-edge letter as used at the parent. Substitute $E=H_v^{-1}C$ into the parent. Expanding all the way from the root gives
$$
                 H_{v_0}=H_{v_1}^{-1}\cdots H_{v_d}^{-1}T .
$$
In reverse, solve from the leaves for all the $U_i$. The root test then holds by (1). Every single transport or its inverse is the reversed product of the factors in one subtree, a contiguous subword in (1). All of this holds without commutation assumptions.

In particular the number of noncrossing lifts of any one coarse coefficient is exactly
$$
                       \frac{1}{dk+1}\binom{(d+1)k}{k}.         \tag{2}
$$
To see this put $q=d+1$ and make one vertex per site and one per factor cycle, including singletons. Join each site to its $q$ cycles. Order the cycles at a site by factor order in (1), and the sites at a cycle by that cycle. The graph is connected since the product is transitive. It has $qk$ edges and, by the length sum, $qk+1$ vertices. Conversely in any such rooted tree the product is full. Following a factor to its next site and advancing to the next factor there traces the unique contour of the tree. Deleting a leaf and reversing that deletion shows the contour is single. The first site is named 0 and the product uniquely names all the others.

Count these trees rooted at a site, with variable $z$ per site. Each child cycle carries an ordered list of further sites, read after the parent. A nonroot site has $q-1$ child cycles in the known order and the root has $q$. Thus the series satisfy $B=z/(1-B)^{q-1}$ and $F=z/(1-B)^q$, giving $F=z(1+F)^q$. Coefficient extraction gives (2).

For $k>1$ exactly $d+1$ lifts have every $U_i$ commuting with $T$. Indeed all factors would be powers of $T$, and any nonidentity power has length at least $k/2$. Hence a single factor is $T$ and all others are identities. Each placement works by the inverse. In the [unchanged repeated coefficients](one-normal-generator-for-a-repeated-quartic-block.md) this factor is at the root.

## One free group for the two changing coefficients

Fix a base solution and write $K=a^{-1}p^2$, $L=pK$, $b=pRL$ and $Q=Rp^2$. Work in the free group
$$
             F=F(T,A_0,\ldots,A_{d-1},X_0,\ldots,X_{d-1}).
$$
Here $A_i$ and $X_i$ act on the copies as the transports of $a$ and $p$. Use the following words for $b$ and the return of the second clock:
$$
 \begin{aligned}
       B_i&=X_i X_{pi} A_{Ki}^{-1} X_{Ki} T^{[Li=d-1]} X_{RL i},\\
       Z&=\prod_{j=0}^{d-1}
          \left(X_{Q^j0} X_{p Q^j0} T^{[Q^{j+1}0=0]}\right).
 \end{aligned}
$$
Take index-$k$ subgroups $H$ with $T,Z$ full on right cosets, and name $HT^j$ by $j$. Use (1) for the actions of $A$ and $B$ separately. Keep the fine exposure condition. These are exactly the numerical tests. Indeed $B_i$ reads the fine quartic product with the clock carry, and $Z$ follows $Rp^2$ until its residue returns. The coarse exposure condition follows by projecting the fine face containing the origin and the exposed pair to the corresponding coarse face.

For a word $W$ put $[W]_j=T^j W T^{-j'}\in H$ with $0\le j,j'<k$ and $HT^j W=HT^{j'}$. Set $s=L^{-1}(d-1)$ and let $j_*$ be the unique copy sent to 0 by $B_s X_0^{-1}$. The last condition is that the following elements normally generate $H$:
$$
 \begin{array}{ll}
 T^k,\quad [A_i]_j &\text{for all }i,j,\\
 [B_i]_j & (i,j)\ne(s,j_*),\\
 [B_s]_{j_*}[X_0]_0^{-1}.&
 \end{array}                                                       \tag{3}
$$
Indeed the Schreier basis for the tree $1,T,\ldots,T^{k-1}$ is given by $T^k$, all $[A_i]_j$ and all $[X_i]_j$. After the first line of (3) dies, rewriting the second line reads the four $X$ letters at exactly the sites of the positive fine rows. The last line cancels the final occurrence at the actual fine origin. This proves that the quotient by (3) is the filled stabilizer of the original flag action. The correspondence between subgroups and numerical actions is one-to-one, since $T$ supplies all the names.

Consequently if $J_{d,k}$ counts passing subgroups summed over numerical bases with these fixed $d,k$, then $S_{72(4dk+1)}\ge J_{d,k}/1728$. Each fine triple induces a unique base on this fixed system of residues. Counts over different divisors of the same size are not added here.

## A primitive lattice on every quotient

Let $G$ have the $d$ generators $x_i$ and the $d-1$ relations
$$
               w_i=x_i x_{pi} x_{Ki} x_{RL i}=1\quad(i\ne s).
$$
**For every passing lift, even with both coefficients changing arbitrarily,**
$$
                  G_{\rm ab}=\mathbb Z .
$$
In fact the exponent vectors of these $d-1$ rows extend to a basis over the integers. The $dk$ fine rows after the first line of (3) is killed are a basis of $\mathbb Z^{dk}$ on abelianizing, since their number is $dk$ and they generate. For each $i\ne s$ sum the $k$ rows lying above $i$. The sums are primitive together since they sum disjoint sets of basis vectors. On the other hand each sum is the pullback of the exponent vector of $w_i$, constant across copies. Each of its four slots runs through every copy exactly once. Therefore the coarse vectors are independent and span a saturated sublattice, as claimed.

Write $y=x_0 x_s x_{ps} x_{Ks}$, and let $\ell,a_0$ be the values of $y,x_0$ under an isomorphism of $G_{\rm ab}$ with $\mathbb Z$. Then $\gcd(\ell,a_0)=1$. Indeed collapsing all copies of each letter gives a surjection of the fine group onto $G/\langle\!\langle y,x_0\rangle\!\rangle$, so this latter group is trivial. Moreover $4\mid\ell$, by summing the exponent vectors of all $d$ unpunctured rows. The [based commutator](the-based-commutator-at-the-exposed-quartic-seam.md) gives $[x_0,y]=1$ already in $G$.

## Uniqueness for repeated coefficients

For fixed $a,b,p$ and $k$ there is **at most one** passing lift with $A_i=B_i=1$ in the action for all $i$. Indeed the commutator forces the cyclic action in the [single normal generator test](one-normal-generator-for-a-repeated-quartic-block.md). The subgroup there is determined by $1\le t\le k$, and now its index equation is
$$
                           k=|t\ell-a_0|.
$$
The torsion factor has just been shown to be one. When $\ell=0$, coprimality gives $k=1$. Otherwise two different $t,t'$ would give $(t+t')\ell=2a_0$, impossible since $4\mid\ell$ and $a_0$ is odd.

In particular, the total inventory in this repeated sector at fixed $d,k$, even varying the base, is at most $\mathrm{Cat}_d^2\,d!$. At $k\ge c\log(2+d)$ for fixed $c>0$ this is exponential in $dk$. Thus any superexponential growth from larger fibres over such bases must actually change one or both coefficients.

[Checks of (1)–(3) and the integral row sums](verify_imprimitive_quartic_factors.py)
