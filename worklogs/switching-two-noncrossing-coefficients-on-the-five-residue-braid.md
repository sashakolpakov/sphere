# Simultaneous noncrossing changes on five residues

Use the [quartic Schreier equations](a-quartic-permutation-equation-from-the-two-rails.md) for the flag mother. On five residues take the successor as the coarse unknown, with coarse coefficients $(1\ 4)$ and $(2\ 4)$. Changing both coefficients preserves a large supply of numerical solutions and changes the *unpunctured* relations of their sheet stabilizers. The final group has a presentation with one letter per sheet and one relation per sheet.

## The modular permutation action

On an odd number $k$ of sheets take permutations $v,h$ with
$$
              v^2=h^3=1,\qquad f=vh^{-1}\text{ a full cycle}.
$$
Here and below words in lower-case *sheet* letters act in walking order on the right. Name the sheets so the numerical successor $T$ acts as $f^{-2}$. Use a site $5j+r$ for sheet $j$ and residue $r\in\{0,1,2,3,4\}$. The unknown $p$ advances the residue modulo five, changing the sheet by the following word, in residue order:
$$
        vh^{-1},\qquad vh,\qquad h^{-1}v^{-1}h,\qquad
                    h^{-1}vh^2,\qquad v^{-1}.                 \tag{1}
$$
Start with the two coarse coefficients $a_0,b_0$ acting within each consecutive group of five sites. For an involution $U$ on the sheets, let $\widehat U$ act as $U$ on residue one and fix all other sites. On the full numerical set write compositions in ordinary function order, with $R$ the numerical successor and $F=p\circ R\circ p$. Set
$$
          a=a_0\circ\widehat U,\qquad
          b=F\circ\widehat U\circ F^{-1}\circ b_0 .          \tag{2}
$$

The quartic equation holds identically. The permutation $R\circ p^2$ is full. Both coefficients are noncrossing precisely when both $U$ and $vUv$ are noncrossing in numerical sheet order. The prescribed seam pair is exposed precisely when the target switch $V=(F\circ\widehat U\circ F^{-1})|_4$ preserves the two intervals cut just before sheets $0$ and $0f$, where $0f=(k-1)/2$.

For the quartic equation, first use $U=1$. In the four-letter walks on the five coarse rows the residue sequences are respectively
$$
 (0,1,2,4),\ (1,2,3,0),\ (2,3,1,3),\
 (3,4,0,2),\ (4,0,4,1).
$$
Rows zero, three and four in (1) cancel freely. Row two gives $hv^2h^2=1$. On row one the copy successor intervenes between $vh^2$ and $vh^{-1}$, giving $fTf=1$. Changing the coefficients by (2) now preserves the equation by cancellation. The base return of $R\circ p^2$ visits residues $0,3,1,4,2$ in that order. Its sheet word takes the two successive letters of (1) at each of these residues, followed by $T$. In the free product $C_2*C_3$ this reduces to $v h v h^2 v h v$, conjugate to $(v h^2)^2=f^2$, which is full.

For the coefficient tests use the equality $c(a)+c(R\circ a)=5k+1$ for a noncrossing coefficient. Every switched pair of sites in residue one joins two old $a_0$ cycles, with all these joins disjoint. In $R\circ a_0$ the cycle visiting residue one visits all its sites in order $T$. The change in its cycle count therefore gives exactly the noncrossing test for $U$. On the other side use $b_0\circ R$ at residue four. The induced switch there is the transport of $U$ along $F$, whose sheet word is $(vh)(h^{-1}vh^2)=h^{-1}$. Pulling the target cycle back gives the order $h^{-1} T h=v T v$ in walking order. Finally the seam pair at residue one on sheet $0f$ stays a fixed-site pair of $b$. A switch joining two residue-four tags in sheets $i<j$ introduces an encompassing chord there exactly for seam sheets in $(i,j]$. This proves the interval test.

Even with $U=1$ these tests admit $\exp(\Omega(k\log k))$ different $p$ along a sequence. Start with the [one-face trivalent permutations](a-factorial-prism-registration-with-explicit-cyclic-and-trivial-quotients.md) on $12g-6$ darts. Replace one pair $(i,j)$ of the involution by $(i,r),(j,s)$, add the triple $(r,s,t)$ to the order-three permutation, and fix $t$ under the involution. In the word $vh^{-1}$ this inserts paths through the new darts into the two old transitions, retaining the one cycle. The unique fixed point of the involution recovers the modification, yielding $k=12g-3$. Numbering by $T$ costs at most a choice of origin. Conversely (1) determines $v$ from residue four and $h$ from residue one. For $U=1$, the seam word and marked generator commute in the sheet action, hence the [based seam test](one-normal-generator-for-a-repeated-quartic-block.md) excludes noncyclic examples. The switched rows below change that test.

## The full group after switching

Give arrows of $h,v$ independent labels $H_i,V_i$ and use the inverse label backwards. Subscripts on a word denote its labelled path from the indicated sheet. The following two row families present the complete group of the fine quartic registration:
$$
       H_i\,(v^2h^2)_{ihU}=1,\qquad
       (vh^2)_i\,(vh^{-1})_{if^{-1}}=1.                       \tag{3}
$$
In the second family omit the second factor precisely at $if^{-1}=0$.

Here is a free change of generators uniform across the sheets. Write the five raw transports as $a',x,c,y,e$. Rows zero, three and four impose $a' x c e= y e a' c=e a' e x=1$. Solving them gives $a'=e^{-1}c^{-1}x^{-1}$, $y=c^{-1}xc$, $e=xcx^{-1}$. Each step solves for one whole family of arrows by a word with the same endpoints. Take $h=xc$ and $v=e^{-1}$, with inverse $x=vh,c=h^{-1}v^{-1}h$. This gives exactly the five free words (1), prior to any involution or triangle relation on their *labels*. Row two then reads $cy=h$ before the switch, followed by $xy=v^2h^2$ in the new sheet. On the seam $xcy=vh^2$ is followed on sheet $ifT=if^{-1}$ by $a'=vh^{-1}$, unless the original site zero is omitted. All these changes have inverses on lifted arrows.

For the one-letter-per-sheet version set
$$
        C_j=H_jH_{jh}H_{jh^2},\qquad E_j=(vh^{-1})_j.
$$
Then $V_j=E_j H_{jf}$. The seam row reads $E_i C_{if} E_{if^{-1}}=1$. Its shortened row gives $E_{0f}=C_{0f^2}^{-1}$. The subsequent rows in forward $f$ order give $E_{if}=E_i^{-1}C_{if^2}^{-1}$ until every $E$ is eliminated. In the first family of (3) change the index to $j=ihU$. The group now has generators $H_j$ and the exact relations
$$
              H_{jUh^{-1}}\, E_j H_{jf}\, E_{jv} C_{jh^{-1}}=1,
                                 \qquad j\in\{0,\ldots,k-1\}. \tag{4}
$$
This uses $jvf=jh^{-1}$. The $E$ are the words just defined, so (4) also applies before imposing the triangle words.

There is an elementary necessary quotient of (4):
$$
     \left\langle H_j\ \bigg|\ H_jH_{jh}H_{jh^2}=1,\quad
                       H_{jUh^{-1}}H_{jf}=1\ \ (j=0,\ldots,k-1)\right\rangle .\tag{5}
$$
Indeed setting every $C_j=1$ makes every $E_j=1$. Thus the surviving letters alternate with their inverses on the orbits of $hUv h^{-1}$. When $Uv$ is full, the sole orbit has odd size, and the triangle relation kills its sole involution. This proves triviality of (5) in that case. However, if $Uv$ is full, the two noncrossing involutions $U,vUv$ determine $v$ up to at most $k$ choices. Their product $(Uv)^2$ is full, and any two involutions exchanging them differ by an element of its cyclic centralizer. Each choice of $v$ determines $h$ from the numerical $f$. The potential for larger inventories lies in multiple orbits and the full relations (4).

[Free-word and permutation checks](verify_quartic_braid_port.py) cover 306 simultaneous switches in odd degrees 9, 21 and 33. They compare every original punctured row to (3), both coefficient tests, the full return, exposure, and the reduction in (5).

## Simultaneously changing the seam on selected sheets

There is a second set of independent coefficient switches. Choose any set $K$ of sheets. In addition to the residue-one involution, include in $\widehat U$ the transposition of sites with residues two and three in each sheet $kh$, $k\in K$. Formula (2) still applies. The source coefficient is noncrossing exactly when $U$ is noncrossing. On the target side take the $3k$-site circle with slots $0_i,1_i,4_i$ in that order on each successive sheet $i$. On the 4 slots take the previously defined pairs of $V$. Also pair
$$
                       1_i\longleftrightarrow 0_{i h^{-1}T}
                         \qquad (i\in K).                       \tag{6}
$$
The target coefficient is noncrossing exactly when this partial matching is noncrossing. The seam exposure is tested on the resulting full coefficient as in the original quartic test.

Indeed the source pair at residues two and three splits the corresponding three-site cycle of $R\circ a_0$ inside its own copy, while joining two singleton cycles of $a_0$. At residues two and three the transport $F$ has sheet words $hT$ and $h^{-1}$ respectively. This gives (6) and puts all target pairs on distinct slots of the exterior $b_0\circ R$ cycle. Each slot belongs to its own $b_0$ cycle. Thus joining the pairs causes exactly the loss in $c(b)$ dictated by their number and the claimed noncrossing test follows.

For the full group use three independent families of sheet arrows $v,h,q$, with $q$ acting numerically as $h$. Write their labels as $V_i,H_i,Q_i$. Rows three and four eliminate $a',y$ as $a'=e^{-1}x^{-1}e^{-1},y=c^{-1}ex$. Set $v=e^{-1},h=ex,q=xc$. The five raw families now read, identically in free words,
$$
       vh^{-1},\quad vh,\quad h^{-1}v^{-1}q,\quad
                          q^{-1}vh^2,\quad v^{-1}.
$$
Row two is
$$
                        H_j (v h q^{-1} v h^2)_{jhU}=1.         \tag{7}
$$
For every sheet $i$ set $t=ivhv$ and put
$$
\begin{aligned}
   D_i &=(vh^{-1}vh)_t, & B_i&=(h^{-1}v^{-1}qv^{-1})_{ih},\\
   P_i &= Q_i,          & A_i&=Q_i^{-1}(vh^2)_i (vh^{-1})_{if^{-1}}.
\end{aligned}
$$
Omit the last factor of $A_i$ just when $if^{-1}=0$. If $i\notin K$ impose $D_i B_i=P_i A_i=1$. If $i\in K$ impose $D_i A_i=P_i B_i=1$. Together with (7) these are **all** the relations. The first two raw rows have prefixes arriving at residues two and three on sheet $ih$; the switch exchanges their suffixes there. This also assigns the unique puncture to the correct row when it moves.

In particular this second change genuinely pins individual letters in a quotient. Set $Q_i=H_i$, all triangle words to one, and all $(vh^{-1})_i$ to one. Then $V_i=H_{if}$, $A_i=H_i^{-1}$, $B_i=D_i^{-1}$, and $D_i=H_{ih^{-1}}H_i$. Thus (7) and the switched rows are exactly
$$
 \left\langle z_i\ \bigg|\ z_i z_{ih} z_{ih^2}=1,\quad
              z_{iU}z_{iv}=1,\quad z_j=1\ (j\in K)\right\rangle,      \tag{8}
$$
where $z_i=H_{ih^{-1}}$. Test (8) is necessary for a passing stock. Equations (7) and the paired words are sufficient as well as necessary when their complete group vanishes and the coefficient and exposure tests hold. The new numerical pair (6) specifies the partner of $i$ under the modular involution, since $iv=ih^{-1}f^{-1}$.

The full equations sometimes admit a useful elimination. If $K\cap Kv=\varnothing$, take the row ending in $B_i$ for each $i$. For $i\notin K$ it gives $Q_{iv}=H_{iv}$ by free cancellation. For $i\in K$, the other incidence of the same $v$ edge has already given $Q_i=H_i$. Then $Q_iB_i=1$ gives $Q_{iv}=V_{iv} V_{ivhv}$. Hence the exact system reduces to two arrow families just by substituting
$$
       Q_j=\begin{cases}V_j V_{jhv},& j\in Kv,\\ H_j,& j\notin Kv.\end{cases}
$$
This elimination accounts for all coset arrows, including the two ends of a fixed dart.

For $U=1$, when every $h$ cycle has length three, the second switch alone has only an exponential passing inventory. In (8) assign inverse labels to the two darts of each involution edge. On the graph of triples delete every edge incident to $K$. Any cycle of remaining ordinary edges supports an integer circulation and therefore a nonzero homomorphism from (8) to the additive integers. A pass forces the remaining ordinary edges to form a forest. The same argument works with loops or parallel edges. On the one-fixed-dart family above record separately the site of that fixed dart, at polynomial cost. The target noncrossing pairs already tell us $v$ on $K$ and hence on $Kv$. Since $h^{-1}=vf$, they supply the corresponding arrows of $h^{-1}$. Whenever two arrows of a triple are known, the third is forced. Its new value of $v$ forces the opposite dart's value. A leaf of any remaining forest has two known incidences, so this operation recovers all the missing arrows without specifying the forest. The noncrossing record (6) has at most exponentially many possibilities.

## A noncyclic modular action with trivial filled stabilizer

On the nine numbered sheets take
$$
 v=(0\ 2)(1\ 4)(3\ 6)(5\ 7),\qquad
 h=(0\ 7\ 6)(1\ 3\ 8)(2\ 5\ 4),\qquad
 U=(1\ 6)(2\ 4),\quad K=\{1,3\}.
$$
Both full-cycle tests, both noncrossing tests and seam exposure hold. In the complete 45-row presentation, successive unit substitutions remove all 45 generators. The [certificate](verify_quartic_braid_port.py) specifies each original row and its pivot letter. It checks that the pivot occurs exactly once with exponent $+1$ or $-1$ after prior substitutions, solves for it and freely and cyclically reduces the remaining rows. The script also checks all ordered original words against the two-port equations on 306 further switches in degrees 9, 21, and 33.

Thus the imprimitive registration retains a genuine noncyclic modular action through filling. Obtaining a superexponential lower bound from (2) requires a growing stock of these full stabilizer certificates.
