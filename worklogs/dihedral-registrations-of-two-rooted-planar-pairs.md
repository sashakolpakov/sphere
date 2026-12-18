# Dihedral registrations of two rooted planar pairs

Consider two prescribed transitive permutation pairs, black $(X,R)$ and white $(Y,S)$, rooted at a common sheet $0$. A registration fixes black coordinates and places the rooted white pair on the same sheets. The compatibility equation is $S=RY^{-1}X$. Assume both pairs are planar, meaning that each satisfies $c(P)+c(Q)+c(PQ)=n+2$, where $c$ counts cycles. The filled point stabilizer then has generators $e_i$, tree relation $e_0=1$, and one square per sheet,
$$
       e_i e_{Y^{-1}i}^{-1} e_{RY^{-1}i} e_{X^{-1}i}^{-1}=1.       \tag{1}
$$
This is the connected-colour case of the [square presentation](two-prescribed-planar-maps-with-components-of-size-at-most-eighteen.md#from-planar-pairs-to-a-square-presentation). A registration passes when this group is trivial. We count simultaneous relabelling classes. A connected rooted black pair has trivial automorphism group.

## Exactly which odd dihedral registrations pass

Take $n>1$ odd and prescribe the same rooted type on both sides. In black coordinates $i\in\mathbb Z/n$, let $X(i)=i+1$ and $R(i)=1-i$. These maps are planar because $X$ is full and each of $R,XR$ has $(n+1)/2$ cycles.

**Theorem.** All passing compatible registrations have the form
$$
               Y(i)=i+a,\qquad S(i)=a-i,
               \qquad \gcd(a,n)=\gcd(a-1,n)=1.                    \tag{2}
$$
Each still passes if any one of the squares (1) is deleted. Consequently the number of passing rooted registrations is
$$
                L(n)=\prod_{p^e\parallel n}p^{e-1}(p-2).
$$
In particular two identical rooted models of prime size $p$ admit exactly $p-2$ distinguishable passing registrations.

**Rewriting the rows.** Put $d_i=e_{i-1}^{-1}e_i$ and $B_r=e_{1-r}^{-1}e_r$. Equation (1) at $i$ reads $d_i=B_{Y^{-1}i}$. The definitions alone give
$$
                B_{1-r}=B_r^{-1},\qquad B_{1/2}=1,\qquad
                B_{r+1}=d_{1-r}B_r d_{r+1}.                       \tag{3}
$$

The white type forces $Y$ to be full and $S$ to be an involution reversing $Y$. Compatibility gives $Y=XSR$. Since $YS=X(SRS)$ is an involution, the involution $SRS$ reverses $X$. Hence $SRS(i)=c-i$ for some $c$, and $YRY^{-1}=X(SRS)X^{-1}$ is another reflection of the $X$-circle. In cyclic sheet order the entries $b_i=B_{Y^{-1}i}$ pair with their inverses across this reflection, with entry $1$ at its unique fixed site. The ordered product is identically $1$. Indeed, starting at the fixed site, the second half of the remaining list is the reverse inverse of the first half. Cyclically permuting a product equal to $1$ preserves that equality. Also $\prod_i d_i=1$ in cyclic order by telescoping. Thus any one row follows from the others in the free group quotient.

**Affine registrations.** For the listed residues $a$, multiplication by $a$ is a rooted conjugation from $(X,R)$ to $(Y,S)$, and (2) gives $S=RY^{-1}X$. Its square rows read $B_r=d_{r+a}$ and hence $d_{2a+1-i}=d_i^{-1}$. In (3) substitute these identities to obtain
$$
                d_{r+2a}d_{r+a+1}=d_{r+a}d_{r+1}.
$$
It follows that $v_i=d_i d_{i+1-a}$ is invariant under $i\mapsto i+a$. This shift is transitive, so all $v_i$ equal one element $v$. With $b=a-1$ the relations give $d_{i+b}=v d_i^{-1}$ and $d_{i+2b}=v d_i v^{-1}$. Since $d_{a+1/2}=1$ by (3) and $2b$ generates the circle, all $d_i=1$. The tree relation now kills all $e_i$.

**Other registrations.** Put $K=SR$. We have $Y=XK$, $RKR=K^{-1}$ and $K^2=(SRS)R=X^{\ell}$, where $\ell=c-1$. If $g=\gcd(n,\ell)=1$, then $K$ commutes with the full cycle $X^\ell$, so $K=X^{a-1}$ for some $a$. Consequently $Y=X^a$ is full and $\ell=2(a-1)\bmod n$ is a unit. This gives precisely (2).

Suppose $g>1$. The cycles of $X^\ell$ are the residue classes modulo $g$. On these classes $K$ induces an involution $k$. The induced reflection $r(i)=1-i$ commutes with $k$ because $RKR=K^{-1}$. The induced permutations $x(i)=i+1$ and $y(i)=k(i)+1$ are full. Projecting sheet labels modulo $g$ maps (1) onto the corresponding presentation on $g$ sites. We construct a nonzero character of this quotient into $\mathbb F_2$.

The unique fixed site $t=1/2$ of $r$ is fixed by $k$. Take any other orbit $O$ of $\langle k,r\rangle$ and write $G_i$ for its indicator. Its size is even because $r$ exchanges its sites in pairs. Set $e_0=0$ and $e_{i+1}=e_i+G_i$ in $\mathbb F_2$, consistently around the circle. Then $d_{i+1}=G_i$. We have $B_t=0=G_t$, and (3) gives
$$
 B_{i+1}=G_{-i}+B_i+G_i=G_{i+1}+B_i+G_i
$$
using $r(-i)=i+1$. Induction gives $B_i=G_i$ throughout. Finally $d_{y(i)}=G_{k(i)}=G_i=B_i$, verifying every row. Some $d_{i+1}$ equals $1$, so this character is nonzero. Thus no registration with $g>1$ passes. Counting the permitted slopes modulo each prime power proves the formula.

## Cyclically joining independent registrations

For any collection of $s$ disjoint rooted registrations with both pairs connected and planar, suppose each passes with its root square omitted. Write $\rho_j$ for the root in copy $j$, where $j\bmod s$. Set $h=(\rho_0\,\rho_1\cdots\rho_{s-1})$ and take $X'=hX$, $Y'=hY$, leaving $R,S$ alone. Compatibility follows directly from $(Y')^{-1}X'=Y^{-1}X$. In each of $X,XR$ the cycles meeting roots concatenate, so each loses $s-1$ cycles. All former sites remain connected within the joined black action since every former $X$-cycle stays within a single new $X'$-cycle. The union now has $sn+2$ cycles across the three black permutations for equal size $n$, which gives planarity. The same argument applies to white, and also works with $sn$ replaced by total size for unequal copies.

The nonroot squares retain their old lists of indices. Write $e_u=t_j f_u$ in copy $j$, where $t_j=e_{\rho_j}$ and $f_{\rho_j}=1$. Every retained old row is conjugate to its row in the $f$ generators. Its copy therefore has all $f_u=1$. Square $\rho_j$ in the joined system has first edge in copy $j$ and its three remaining edges in copy $j-1$. Its relation is $t_jt_{j-1}^{-1}=1$. Killing $t_0$ as a tree edge kills every generator. Dropping any one of these $s$ new root squares also leaves the group trivial.

For fixed rooted black and white models, independent choices from $L$ distinguishable passing registrations give $L^s$ distinct joined registrations with root $\rho_0$. The black chart is common. The white charts are also isomorphic because the per-copy rooted white relabellings commute with $h$. Fixing $\rho_0$ leaves the connected black chart rigid, and the joined named pair recovers $Y=h^{-1}Y'$ on the prescribed copies.

For the dihedral family, $X'$ and $Y'$ are both full. The full $X'$-cycle lists each block of $n$ sheets consecutively. The $s$ fixed sites of $R$ occur exactly $n$ steps apart. Hence any black automorphism is translation in this cycle by a multiple of $n$, and every such translation is a black automorphism. The unrooted registrations in this stock are precisely the necklaces of length $s$ on $L(n)$ slopes. There are
$$
                  \frac1s\sum_{d\mid s}\varphi(d)L(n)^{s/d}.
$$
Their per-sheet logarithmic rate for fixed $n$ is $\log L(n)/n$. In this construction varying $n$ alone yields no unbounded rate, since $L(n)\leq n$. The [general rectangle transfer](two-planar-schreier-pairs-with-one-square-relation.md) carries this stock to unmarked sphere triangulations, giving $S_{1728ns}\geq (2304s)^{-1}\sum_{d\mid s}\varphi(d)L(n)^{s/d}$.

## A three-sheet seed with two choices

One can use a smaller alphabet-bearing pair when full $X,Y$ cycles are unnecessary. Take $X=(0\,1)$, $R=(0\,2)$ and either $(Y,S)=(X,R)$ or $(Y,S)=(R,X)$. The transposition $(1\,2)$ exchanges the two connected rooted white charts. After imposing $e_0=1$ and deleting row $0$, the surviving rows of the first seed give $e_1e_2=1$ and $e_2^{-1}=1$; those of the second give $e_1=e_2=1$. The cyclic join therefore gives $2^s$ rooted registrations on $3s$ sheets. In the sewn black chart $X'$ alternates the old sites $0,1$ and fixes sites $2$. The involution $R$ fixes sites $1$ and exchanges each site $0$ with its site $2$. Its joint automorphisms with $X'$ are exactly block rotations. Thus this stock has precisely the binary necklace count after forgetting the root.

[Targeted checks of the square presentations](verify_rooted_dihedral_registrations.py)
