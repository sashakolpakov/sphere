# Few coefficient cycles in the opposite-conjugation test

In the [two-coefficient quartic action](opposite-conjugations-on-four-quartic-residues.md), write $T$ for the full successor on $k$ sites, with products acting on the right. Set
$$
       B=PVP^{-1},\qquad D=P^{-1}UP,\qquad BD=T,\qquad Q=PT^{-1}.
$$
Let $u=c(U)-1$, $v=c(V)-1$, $e=u+v$, with $c$ the cycle count. For every passing input,
$$
             c(P^3)\le 4e+6v+3 .
$$
The number at fixed coefficients is at most $k^{8e+6v+4}$. Allowing the coefficients to vary contributes at most $16^k$. This gives an exponential inventory whenever $c(U)+c(V)=O(k/\log(2k))$, including the range where the excess cycle rank in the preceding reduction is close to $k$.

## Two almost equal cubes

Write $|\pi|=k-c(\pi)$ and $\operatorname{dist}(f,g)=|fg^{-1}|$. Since $U,V$ are inverse noncrossing coefficients, their distances to $T^{-1}$ are $u,v$. Replacing both coefficients by $T^{-1}$ changes the product $BD$ by distance at most $e$. The new factors are $B_0=QP^{-1}$ and $D_0=P^{-2}QP$. As $T=Q^{-1}P$, bi-invariance gives
$$
       e\ \ge\ \operatorname{dist}(Q^{-1}P,QP^{-3}QP)
                   =\operatorname{dist}(P^3,Q^3).
$$
Write $Z=P^3$. It commutes with $P$ and satisfies $|[Z,Q]|\le2e$ in the transposition metric, by replacing it by $Q^3$ in both places in the commutator. In particular $|[Z,T]|\le 2e$. One can specify $Z$ using at most $2e$ transpositions for $ZTZ^{-1}T^{-1}$ and the image of one site, since $T$ is full. There are at most $k^{4e+1}$ possibilities using a padded list of site pairs that permits identities.

## Characters supported on the cube orbits

Consider additive assignments $\lambda_i$ to the native letters $z_i$ over $\mathbb F_3$. First require them constant on the joint orbits of $Z$ and $Q^3$. This leaves dimension at least $c(Z)-e$, as $Q^3 Z^{-1}$ is a product of at most $e$ transpositions. Adding all those transpositions to the $Z$ orbits joins at most $e$ pairs of components.

An ordinary native row reads $z_i z_{iB}^{-1} z_{iBP^{-1}}^{-1}z_{iTP^{-1}}$. Except on at most $2v$ sites where $iB\ne iB_0$, replace $B$ by $B_0$ and set $j=iQ$. Since $TP^{-1}=Q^{-1}$, its additive equation becomes
$$
          \lambda_{jQ^{-1}}+\lambda_{jQ^{-2}}
                  =\lambda_{jP^{-1}}+\lambda_{jP^{-2}} .
$$
On the chosen subspace a cycle of $P$ or $Q$ with length prime to three has a constant assignment. On a cycle of length divisible by three its assignment has period dividing three. Impose zero sum on a triple of consecutive sites of the latter cycle. This ensures zero sum on every triple of that cycle. All triples on the former cycles already sum to zero in $\mathbb F_3$. The displayed row now follows by adding $\lambda_j$ to both sides. If $a(F)$ is the number of $F$-cycles of length divisible by three, this step costs at most $a(P)+a(Q)$ dimensions.

Finally impose the actual rows on the exceptional sites and $\lambda_{k-1}=0$. The native group therefore admits a space of $\mathbb F_3$ characters of dimension at least
$$
 \begin{aligned}
  c(Z)-e-a(P)-a(Q)-2v-1
    &\ge c(Z)-e-\tfrac13c(Z)-\tfrac13(c(Z)+e)-2v-1\\
    &=\tfrac13(c(Z)-4e-6v-3).
 \end{aligned}
$$
Indeed $3a(F)\le c(F^3)$ and $c(Q^3)\le c(Z)+e$. A passing input has zero such characters. Once $Z$ is specified, $P$ commutes with it, so the images of one representative per $Z$-cycle determine $P$. This proves both bounds.

When $U=V=T^{-1}$, the exposure condition requires $(k-1)P=0$, so $Q$ fixes $k-1$. The common cube $P^3=Q^3$ commutes with $T$ and fixes this site. Hence both cubes are the identity. The triple-sum argument then gives nullity at least $k-a(P)-a(Q)-1$. For $k=3$ the fixed site of $Q$ gives $a(Q)=0$. For $k=2$ both permutations are trivial, contradicting fullness of $T$. For $k>3$ the lower bound is at least $k-2\lfloor k/3\rfloor-1>0$. Consequently both full coefficients cannot give a pass at any $k>1$.

## One full coefficient precludes long cyclic fibre lifts

Fix just $V=T^{-1}$, allowing arbitrarily many cycles of $U$. Then $P=QT$ and $U=P^2Q^{-2}$ by the numerical equation. The exposed condition is $oQ=o$, where $o=k-1$. The native rows away from the omitted one have the short form
$$
                  z_i z_{(iQ)T}=z_{iU}z_{iUQ}.                          \tag{4}
$$
Indeed the comparison above with $B_0$ is now exact before any cube-orbit restriction: the two ordered words ending at $j$ are $z_{jQ^{-2}}z_{jQ^{-1}}$ and $z_{jP^{-2}}z_{jP^{-1}}$. Set $i=jP^{-2}$, with $j\ne o$.

Suppose this action descends to a base of degree $b$ and degree-$m$ fibres, and that the transports on the fibres all act by translations on $\mathbb Z/m$. In the numerical coordinates the base successor advances the copy once at its wrap. Suppose the full coefficient upstairs is still the inverse full successor. Then $m\le3$, already from the noncrossing condition on the other coefficient.

For details, write $\sigma(F)$ for the sum modulo $m$ of a lifted permutation's translation amounts at its $b$ source sites. This sum is additive under composition since the base action permutes the sites. Write hats for lifts. Thus
$$
                      \sigma(\widehat T)=1,\qquad
                      \sigma(\widehat U)=2,\qquad
                      \sigma(\widehat U\widehat T)=3
$$
by $P=QT$ and $U=P^2Q^{-2}$. Over each cycle $E$ of a base permutation $F$, a full circuit has some translation amount $s_E$. Its contribution to the defect $m c(F)-c(\widehat F)$ is the transposition length $m-\gcd(m,s_E)$ of that translation. The sum of these lengths is at least $m-\gcd(m,\sigma(\widehat F))$ by the triangle inequality.

Noncrossing upstairs gives $c(\widehat U)+c(\widehat U\widehat T)=bm+1$. Downstairs $c(U)+c(UT)\le b+1$ by the full base cycle, while each base cycle has at most $m$ lifts. These two inequalities force equality downstairs. Hence the two defects sum to exactly $m-1$. The resulting inequality
$$
                   m+1\le\gcd(m,2)+\gcd(m,3)
$$
allows only $m=1,2,3$. This holds equally on a cyclic intermediate fibre quotient carrying the induced full wrap: noncrossing descends by the same cycle-count argument. The assertion concerns cyclic transports, not general imprimitive actions.
