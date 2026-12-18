# Five fixed path blocks carry every sphere

In the [fixed odd-path cubic mother](opening-the-polygon-in-the-cubic-mother.md), impose a single fixed quotient on five points. In the numerical coordinates of the full cycle $t=UV$ the quotient maps are
$$
      U(i)=-i,\qquad V(i)=-i-1,\qquad T(i)=-i
      \qquad (i\in\mathbb Z/5).
$$
There is a subfamily in which one permutation is repeated across the blocks, and whose passing inventory already gives the unrestricted sphere-growth question. The proof below uses first returns in a free mother, followed by the cubic fixed-path transfer.

Let $P_m$ count the successful named pure-triple records on $3m$ sites of the [recoverable circuit construction](recoverable-mergers-and-the-pure-triple-sphere-fraction.md). Write $I_{5,k}$ for the passing named matchings on the $2k+1$-point path inducing the indicated quotient. Then
$$
 P_m\le I_{5,15m+22},\qquad
 S_N\le\sum_{12N\le m\le19N-1} I_{5,15m+22},\qquad
 I_{5,k}\le48S_{4k+2}.
$$
In particular these actions are genuinely imprimitive on the variable cubic fibre. The quotient has size five independent of the input. The possible maps inside its blocks need not be affine in the sense of the [block descent theorem](imprimitive-quotients-of-the-fixed-odd-path.md).

### Repeating one row in consecutive numerical slots

In the pure mother $F(L,M)$ fill $L,M,[L,M]$ at all first returns. On $n$ labels with numerical forward cycle $t$ take any permutation $L$. Enlarge the numerical order by replacing each label $i$ by $b$ consecutive sites $(i,s)$, $0\le s<b$. Define
$$
   \widehat L(i,s)=(Li,s),\qquad
   \widehat M=\widehat L^{-1}\widehat t ,
$$
where $\widehat t$ is the enlarged forward cycle. The enlarged filled stabilizer is isomorphic to the pure filled stabilizer on $n$ sheets for
$$
                       L,\qquad L^{-1}t L^{-(b-1)}.                 \tag{1}
$$

Indeed at $s<b-1$ the $\widehat M$ arrow advances $s$ and applies $L^{-1}$ to $i$. At the last position it advances to position zero and applies $L^{-1}t$. Rename each label at position $s$ by $L^s i$. Now all $\widehat L$ rows are $L$, the first $b-1$ transitions are the identity on labels and the last transition is the second permutation in (1). Contract the forest of the $b-1$ identity transitions on each label. The commutator squares across these transitions have one-step return and identify the two copies of every $L$ arrow. The remaining commutator returns are exactly those across the last transition, giving the commutator in (1). Each $\widehat M$ return goes around the positions and is the corresponding return of the final transition. The multiple copies of the $L$ returns are identical after the square eliminations. This proves an isomorphism before any homology quotient.

Suppose an input uses the pair $X,Y$ with $XY=t$ full and $X^3=1$. Choose $b=5$ and $L=X^{-1}$. Then (1) becomes $(X^{-1},X^{-1}YX)$, conjugate to $(X^{-1},Y)$. Inverting the first generator preserves its singleton returns and changes the commutator only by conjugacy and inversion. Thus this fivefold expansion preserves the full native group.

### The marked pair and the five-block quotient

The pure-triple source has a full numerical cycle $t=xy$, where $y$ consists of triples and the filled group for $x,y,[x,y]$ is trivial. Use $X=y$, $Y=y^{-1}xy$. Their product is still $t$, their singleton families are the original ones up to conjugacy, and their commutator is conjugate to the inverse of the original commutator. Hence $X$ is the moving polygon record in these coordinates.

First enclose this record in the first gap of a forward three-cycle with the two other gaps empty, and append one singleton. The enclosure has type R for every passing input, and the singleton has type B, so their concatenation passes by the [interval exchange table](interval-substitution-in-the-three-involution-mother.md#an-exact-rule-for-exchanging-two-arrows). Write $X$ for this prepared permutation on $n=3m+4$ sites. All cycles have length one or three, the last site is fixed, and deleting the known four positions recovers the source.

Inflate $L=X^{-1}$ in five-slot packets as above. The record passes, and the last site of its last packet is fixed by $\widehat L$. At that gap the two cut face indices are the same since $\widehat L i=i$. The passing record thus has type B there. Insert a pair of consecutive singleton sites. Their permutation is itself type B, so the join passes. In the cyclic list give one of those two sites label $0$ and the other label $k-1$, where $k=5n+2$. The complete polygon record $\Pi$ fixes both of these, and otherwise has
$$
       \Pi(1+5q+s)=1+5L(q)+s,\qquad 0\le q<n,\quad 0\le s<5 .
$$
Rotating the numerical origin only relabels the action. The prescribed $\Pi(0)=0$ now permits the [odd-path opening](opening-the-polygon-in-the-cubic-mother.md), preserving the full group. Removing the two specified positions and reading the common packet images gives $L$ back exactly. Inverting and undoing the four-position preparation proves the named injection.

It remains to check the action on the actual path, since the numerical order of the polygon and the order of the path clock have different lengths. Write a path point as $t^x e$, $-k\le x\le k$. Its negative magnitudes are the $u$ sites, its positive magnitudes the $v$ sites. On either half, magnitude $z$ corresponds to the original polygon name $1-z\bmod k$. The magnitudes $1,2$ are therefore fixed as magnitudes and exchanged in sign. Every other positive magnitude is uniquely $5q+i$ with $1\le q\le n$ and $-2\le i\le2$. Its polygon name is $1+5(n-q)+(2-i)$. Hence the negative site of that magnitude is matched to the positive site of magnitude
$$
                       5\big(n-L(n-q)\big)+i .
$$
This both proves $T(x)\equiv-x\bmod5$ and exhibits the same underlying permutation on the $q$ labels in every block. The zero block contains the distinguished fixed $e$, and the preassigned pair of path points $-1,1$ is retained. The other two quotient reflections follow directly from the path coordinates.

The [checker](verify_five_fixed_path_quotient.py) checks the free-mother dilation on passing and failing inputs and the entire preparation, cubic word test, decoding and fixed block images on two passing records.
