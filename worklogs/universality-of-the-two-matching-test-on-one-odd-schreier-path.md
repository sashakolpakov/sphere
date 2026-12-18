# The two-matching test on one odd Schreier path is universal

In the flag mother $\Gamma=A_4*_{C_3}S_3$ use the [three-block action](four-fibre-permutations-and-a-quadratic-return-on-a-three-sheet-path.md) with $A(i)=-i$, $B(i)=1-i$ modulo odd $m$. Require the two variable permutations $P,Q$ to be involutions. Let $I_m$ count the passing numerical pairs and $M_m$ count the distinct [partial partitions on independent alternating circuits](retaining-only-the-coset-sets-of-independent-alternating-circuits.md). Then
$$
 I_m\le1728 S_{72m},\qquad
 S_N\le \sum_{12N\le l\le19N-1} I_{12l+1},\qquad
             C^{-m} I_m\le M_m\le C^m I_m .                  \tag{1}
$$
Thus either growth question for unrestricted unmarked spheres is equivalent to that question for this single path family. The reverse construction below needs just **one varying matching** in the reduced test, since the other is an explicit function of the first. The reduction preserves the entire filled group, including when it is nontrivial.

## A fourfold permutation construction with one extra site

Compose rightmost first. Take permutations $p,q$ on $n$ names with $t=q p^{-1}$ a full cycle and fix $h$ moved by $p$. On the doubled names $E j,O j$ define
$$
 a(O j)=E j,\quad a(E j)=O(t^{-1}j),\qquad
 x(E j)=E(pj),\quad x(O j)=O(pj),\qquad y=x a^{-1}.
$$
In particular $a$ is a full cycle and $a^{-2}$ acts by $t$ on both copies.

On two banks $+i,-i$ of these doubled names and one more site $*$, first put four involutions $B,A_0,X,Y$ taking $+i$ to the negative copy of $i, a i, x i, y i$ respectively. All four fix $*$. In $A_0$ alone replace the pair
$$
                       (+O h,-E h)\quad\text{by}\quad(+O h,*)
$$
and fix $-E h$. Call the result $A$. The $A,B$ graph is a single alternating path, since $A_0,B$ away from $*$ made one alternating circuit. There is exactly one renaming taking it to the prescribed numerical $A,B$ at $m=4n+1$. This renaming depends on $t,h$ alone. In particular for those fixed data the numerical $X$ recovers the original $p$.

We claim the [reduced matching presentation](eliminating-both-fibre-permutations-by-two-schreier-forests.md) $G(X,Y)$ is the sheet stabilizer for $p,q$ modulo all based first returns of $p,q$ and their commutator. Recall its generators are the $X,Y$ edges. Impose the alternating circuit words of $B,X$ and $A,Y$, and the words obtained by walking $X,Y,B,A$ to first return. This is a change of cyclic origin from $A,X,Y,B$.

## Eliminating the short returns

Use $\xi_i,\eta_i$ for the steps of $X,Y$ starting at $+i$. Negative steps read the inverse of the corresponding positive step. To see the effect of replacing $A_0$, first compute the $X,Y,B,A_0$ returns.

* From $+i$ the walk is a singleton and reads $\xi_i\eta_{a i}^{-1}$.
* From $-x j$ the walk reads $\xi_j^{-1}\eta_j$ and ends at $-x j'$ with $j'=x^{-1}a x a^{-1}j$.
* The extra site is an empty singleton.

In the second line $j=E i$ gives $j'=E i$, and $j=O i$ gives $j'=O(f i)$ where $f=p^{-1}t^{-1}p t$. Put $d=p^{-1}h$. The three singleton outputs $+O h,-E h,*$ are cyclically permuted by $A A_0$. Thus exactly three singleton returns merge. The merged row, up to cyclic origin, is
$$
                 \xi_{O h}\eta_{E h}^{-1}
                 \xi_{E d}^{-1}\eta_{E d}=1 .
$$
Set $z_i=\xi_{O i}$ and $w=\eta_{E h}z_h^{-1}$. Since $d\ne h$, all positive and negative-even rows, including the merged row, are equivalent by elimination to
$$
 \eta_{E i}=w^{[i=h]}z_i,\qquad
 \xi_{E i}=w^{[i=h]}z_i w^{-[i=d]},\qquad
 \eta_{O i}=\xi_{E(t i)} .                                      \tag{2}
$$
Here brackets denote zero or one. Indeed the unmerged positive rows give the first formula off $h$ and the last formula everywhere. The unmerged negative-even rows give $\xi_{E i}=\eta_{E i}$ off $d$. The merged row gives $\xi_{E d}=\eta_{E d}w^{-1}$.

There remains one word per $f$ cycle. Its factor at $i$ is
$$
                    z_i^{-1}w^{[t i=h]} z_{t i}w^{-[t i=d]} .    \tag{3}
$$

The $B,X$ circuits read the $p$ cycles on $z_i$ and on $\xi_{E i}$. These give the same cyclic words after free reduction because the extra factors at $d$ and $h=pd$ cancel. The $A_0,Y$ circuits starting on the positive bank follow $a^{-1}y=a^{-1}x a^{-1}$. Reindex a positive site by $+a j$. The successor on $j$ is $a^{-2}x$, acting by $q$ on both copies. For $j=O i$ the factor $\eta_{a j}$ is $w^{[i=h]} z_i$, and for $j=E i$ it is $\xi_{E i}$.

Replacing $A_0$ by $A$ opens only the circuit through $+O h$, which is the second copy through $i=t h=q d$. Its loss has no effect. All words of the first copy remain, and in the surviving second copy none uses $i=d$, so (2) gives precisely the same factors. Thus the $A,Y$ rows give just the $q$ cycles on $w^{[i=h]}z_i$.

## Reading the original subgroup

In the free group change from $p,q$ to $p,t$ by writing each $q$ step as a $p$ step followed by a $t$ step. In the Schreier graph contract all $t$ arrows except the arrow ending at $h$. Call this surviving letter $w$, and the $p$ steps $z_i$. The $p$ words are as above, and the $q$ words read $z_i w^{[p i=t^{-1}h]}$ around their cycles. Move that final $w$ to the start of the next factor. This gives the $A,Y$ words.

A commutator walk from $i$ reads $p^{-1},q,p,q^{-1}$ in walking order. Its first two arrows together are $t$. The word ends at $f i$ and reads
$$
               w^{[t i=h]} z_{t i} w^{-[t i=d]} z_{f i}^{-1},
$$
since $q f i=p t i$. Moving the last letter to the start of the next factor gives (3). This proves the full group isomorphism.

## Counting and the independent sets

Take the [pure-triple inequality](recoverable-mergers-and-the-pure-triple-sphere-fraction.md) on $n=3l$ names. In its notation put $p=y^{-1}$ and $q=x$, so $q p^{-1}$ is the numerical full cycle. Exchanging and inverting the original generators leaves the filled group unchanged since the three word classes are the same up to conjugacy and inversion. Fix $h=0$, which is moved by every such $p$.

The construction is injective on this numerical stock. The [path-tree choice of the two conjugators](signed-intersections-of-alternating-coset-cycles.md#no-loss-of-logarithmic-rate-from-requiring-involutions) realizes each reduced pair with actual involutions $P,Q$ on $4n+1=12l+1$ sites. Those involutions determine $X,Y$ so no two inputs receive the same pair. Applying the inequalities for the pure triples and for the three-block transfer proves (1). On this stock all $B,X$ components except the singleton are six-site circuits.

Here is a consequence for arbitrary $p,q$ as above. Write $M$ for the matrix $M_{CD}=|C\cap D|$ between $p$ and $q$ cycles. The reduced parameter satisfies
$$
        2g=n+2-c(f),
$$
since the fourfold construction has $3n+c(f)-1$ returns after the three singletons merge. Its binary overlap matrix is obtained from $M\bmod 2$ by duplicating every row and column and omitting one column copy. Indeed the $B,X$ cycles consist of the two signs of $E C$ or the two signs of $O C$. The first $A,Y$ copy on $D$ comprises $+E D$ and $-O(t^{-1}D)$. The other comprises $+O(t^{-1}D)$ and $-E(t^{-1}D)$. In every entry the size is the same since $pD=t^{-1}D$ and $pC=C$. Signs can even be made constant on each bank of sites by making every positive site positive and every negative site negative.

For passing inputs the rank is $g$. Retain just the unordered sets of names of any $g$ rows and $g$ columns of $M$ forming an odd minor. No other cycle data are needed to limit the multiplicity to $C^n$ at fixed $t,h$. Indeed these sets give the two partial partitions in the odd-path count, using the first $A,Y$ copy and one fixed $B,X$ copy. The assertion also holds for zero binary first homology. In the pure-triple criterion the number of distinct such pairs of partial partitions arising from successful inputs therefore suffices, up to exponential factors, for **both** unrestricted growth questions.

[Direct verification of the two presentations, cycle counts and overlap matrices](verify_odd_path_universal.py)
