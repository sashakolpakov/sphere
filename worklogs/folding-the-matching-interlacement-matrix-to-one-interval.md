# Folding the matching interlacement matrix to one interval

Use the [three-block fibre construction](four-fibre-permutations-and-a-quadratic-return-on-a-three-sheet-path.md) on $m=2s+1\ge3$ sites. Let $P,Q$ have $j_P,j_Q$ transpositions and put $k=j_P+j_Q>0$. Its signed rows are read on one switched circle. The first Betti number over $\mathbb F_2$ below bounds the number of passing numerical pairs with $k=m-1-t$ by $m^{7t+5}$. At $t=0$, the number that actually pass the nonabelian group test is exactly the number of residues $p$ for which both $p$ and $p-1$ are units modulo $m$.

## Boundary charges

On the circle of $4k$ slots let $K$ be the symmetric binary interlacement matrix of its $2k$ switch chords, with zero diagonal. Each transposition occurs as two chords. Let $T$ be the $k$ by $2k$ matrix adding their two coordinates. Then
\[
  c(LD)=1+2k-\operatorname{rank}K,\qquad
  b_1(\mathbb F_2)=\operatorname{rank}K-\operatorname{rank}(TK).
\]
In particular vanishing is equivalent to
\[
               \operatorname{rank}(TKT^{\mathsf t})=\operatorname{rank}K.       \tag{1}
\]

Assign zero or one to every arc between successive slots, with equal values along each switched circuit. The two jumps at the ends of a chord are equal. Given a vector $v$ of these jumps and one starting value, the arc values are determined around the original circle. The value just before one end of a chord must equal the value just after its other end. This requires the sum of the jumps at the strictly intervening slots to vanish. Each chord with both ends there contributes twice, and the remaining terms give precisely $(Kv)_i$. Thus the possible jump vectors are $\ker K$, and the kernel of the jump map consists of constant assignments. The exponent charges on the separate chords are their jumps: the values at the two departures sum to the jump by the switched transition. Identifying the two copies of each generator gives the row span $T\ker K$. The dimension of its annihilator is $\dim(\mathrm{im}\,T^{\mathsf t}\cap\mathrm{im}\,K)$. Since $\mathrm{im}\,T^{\mathsf t}=\ker T$, this proves the Betti formula. When it vanishes $T$ is injective on $\mathrm{im}\,K$, and $KT^{\mathsf t}$ has image equal to $\mathrm{im}\,K$ by transposition. This proves (1) in both directions. Related formulas appear in [the tied circuit-partition calculation](tied-interlacement-matrices-for-four-dart-coset-actions.md) and [the two-order radical calculation](two-numerical-orders-for-the-directed-copies-of-an-involution.md).

## One interval for all mixed entries

The diagonal colour blocks of $TKT^{\mathsf t}$ vanish. Its $P,Q$ block $H$ is obtained by drawing just one chord per original transposition on the fixed line of classes
\[
                  Q_0,P_0,Q_1,P_1,\ldots,Q_s,P_s .                           \tag{2}
\]
Here $P_i=\{-i,i+1\}$ and $Q_i=\{-i,i\}$ modulo $m$, deleting repetitions within a class. These are the orbits of $B(u)=1-u$ and $A(u)=-u$ respectively. Use the $P$ classes for a $P$ edge and the $Q$ classes for a $Q$ edge. $H_{ef}=1$ precisely when their ends strictly alternate. A loop on a class has zero mixed row or column. Edges of different colours never tie, even when both move the same original site.

To check all orders, set $h=(m+1)/2$ and use the length-$m$ angular circle with coordinate $hx+h$ at slot index $x$. It runs in the required order since $2h\equiv1$. Perturb the four slots at a common position by $1/8,2/8,3/8,4/8$ in the prescribed order $P^+,P^-,Q^-,Q^+$. With $r=hu$ modulo $m$, the four coordinates for sheet $u$ are respectively
\[
                    h-r+1/8,\quad r+2/8,\quad r+3/8,\quad -r+4/8 .
\]
A $P$ pair consists of a chord $e$ and its image under $I(x)=h+3/8-x$. A $Q$ pair consists of $f$ and its image under $J(x)=7/8-x$. These reflections commute since $IJ$ is translation by $m/2$. Same-colour contributions cancel in pairs by the corresponding reflection; the diagonal is zero by alternation of $K$.

For a mixed entry sum the interlacement of $e$ against the four images of $f$ under $G=\{1,I,J,IJ\}$. For the ends $u,v$ of $f$ this is $\phi(u)+\phi(v)$, where $\phi(z)=\sum_{g\in G}\mathbf1_{(e_1,e_2)}(gz)$ modulo two. This function descends to the interval quotient of the circle by $G$, where it jumps precisely at the projected ends of $e$. Indeed in sixteenth units the quotient coordinate measures distance from $7$ modulo the half-circumference $8m$. Its values at the two data positions for sheet $u$ are
\[
    d_P(u)=\operatorname{dist}(8u-3,8m\mathbb Z),\qquad
    d_Q(u)=\operatorname{dist}(8u-1,8m\mathbb Z).
\]
The two values $d_P(-i),d_P(i+1)$ are $8i+3,8i+5$ in each two-element class. Likewise $d_Q(-i),d_Q(i)$ are $8i+1,8i-1$ for $i\ge1$. The singleton values are $d_Q(0)=1$ and $d_P(-s)=8s+3$. These are distinct, off the mirror endpoints, in precisely the class order (2). Thus $\phi(u)+\phi(v)$ gives the asserted alternation.

Let $E_P,E_Q$ be the binary vertex–edge incidence matrices on the respective $s+1$ classes, with loop columns zero, and put $U_{ij}=\mathbf1_{j\le i}$ for $0\le i,j\le s$. Testing endpoints in (2) gives
\[
                                  H=E_P^{\mathsf t}U E_Q.                       \tag{3}
\]
In particular its rank depends only on the two component partitions of the classes. When both graphs are connected, each incidence image is the full even subspace. Taking consecutive-class vectors for bases makes $U$ on these two spaces bidiagonal with unit diagonal, so $\operatorname{rank}H=s$.

## Almost every sheet moved in both matchings

Write $t=m-1-k$. Zero mod-two homology implies $c(R)\ge k+1=m-t$ by the row count, and $c(R)\le m$ because $R$ is a permutation of $m$ sites. Every cycle of $R$ meets the slot circle when $k>0$. Thus $\operatorname{rank}K=1+2k-c(R)\ge2(k-s)$. By (1) and (3) both incidence matrices have rank at least $k-s$. There are at most $t+1$ folded components of each colour. In the sheet action these are precisely the orbits of $\langle P,B\rangle$ and $\langle Q,A\rangle$.

Put $X=PBP$ and $Y=QAQ$. With rightmost-first permutation composition the quadratic return, or its inverse under the other convention, has the cycle type of $AXYB$. Therefore $S'=XY$ is at transposition distance at most $t$ from the fixed full translation $AB$. There are at most $m^{2t}$ possible $S'$, using padded lists of transpositions. Each has at most $t+1$ cycles. The involution $X$ reverses $S'$ and so one image on each of its cycles determines $X$, with at most $m^{t+1}$ choices. Then $Y=XS'$.

The involution $P$ exchanges $B$ and $X$ by conjugation. The orbits of $\langle B,X\rangle$ group into batches of at most two under $P$, so there are at most $2(t+1)$ of them. For fixed $B,X$, giving one image on each orbit determines the entire intertwiner $P$. The same reasoning applies to $A,Y,Q$. Multiplying gives $m^{7t+5}$. Thus the near-full sector is at most exponential whenever $t=O(m/\log m)$.

## Exact sphere classification at full support

When $t=0$ the passing pairs are exactly
\[
             P(u)=Q(u)=p-u,\qquad \gcd(p,m)=\gcd(p-1,m)=1.                     \tag{4}
\]
There are $m\prod_{\ell\mid m}(1-2/\ell)$ numerical pairs, the product over distinct prime divisors, by the Chinese remainder theorem.

For necessity, the mod-two conditions above give $XY=AB$ and both folded graphs connected. The involutions $X$ and $Y$ reverse the full translation, so they are affine reflections. The graph of $B,X$ consists of one alternating path (possibly an isolated common fixed point) and disjoint alternating cycles, since each involution has one fixed point. Interchanging $B,X$ by $P$ preserves that path. Transitivity of $P,B$ therefore forces the path to contain every site. Hence the translation $BX$ is itself full. Its inversion by $P$ makes $P$ an affine reflection; similarly $Q$. Writing their parameters $p,q$, the equality $XY=AB$ gives $2(p-q)=0$ modulo odd $m$. The two transitivity requirements give the stated coprimalities. Conversely (4) gives $c(R)=m$, two connected folded graphs and $\operatorname{rank}K=2s=2\operatorname{rank}H$, hence zero mod-two homology.

For nonabelian sufficiency, work in the abstract group
\[
  G=\langle A,B,P,Q\mid A^2=B^2=P^2=Q^2=1,\ A(PBP)(QAQ)B=1\rangle .
\]
In (4) these global relations all act trivially. Their lifted loops have been filled: on a two-cycle the squared generator is its first return, at a fixed site its one-step loop was filled, and every $R$-return is now a one-lap return. Thus the filled group is the stabilizer of sheet zero in $G$, modulo all access conjugates of the one-step fixed-point loops.

Let $\Lambda=\langle A,B,X,Y\rangle$ in $G$. It is generated by $A,T_0=AB=XY,W=AX$. Both $A$ and $X$ invert $T_0$, hence $W$ commutes with $T_0$; also $A$ inverts $W$. The translation subgroup generated by $T_0,W$ is therefore abelian and $A$ acts on it by inversion. The subgroups $\langle B,P\rangle$ and $\langle A,Q\rangle$ have path actions on the sheets. All their loops vanish after the individual first returns: the fixed loops disappear, the two arrows of each transposition become one undirected edge, and what remains is a tree. Their subgroups $\langle B,X\rangle$ and $\langle A,Y\rangle$ are also transitive, since $BX$ and $AY$ translate by $\pm2(p-1)$ and $\pm2p$ respectively. Hence any segment of a lifted walk using $B,P$ can be replaced, with the same endpoints, by a segment using $B,X$; their difference is a killed loop. Likewise replace segments using $A,Q$ by segments using $A,Y$. This makes every filled loop an image of the stabilizer of zero in $\Lambda$.

Finally $A$ fixes zero and is killed. Every element of this last stabilizer is a translation stabilizing zero, or such a translation times $A$. Killing $A$ makes the quotient abelian of exponent at most two, because $A$ inverts every translation. Its mod-two first homology has already vanished, so the full group is trivial.

[Binary matrix, fibre permutation and boundary-word verification](verify_folded_matching_interlacement.py)
