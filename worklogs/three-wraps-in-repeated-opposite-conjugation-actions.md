# The three wraps in repeated opposite-conjugation actions

Fix a numerical [opposite-conjugation action](opposite-conjugations-on-four-quartic-residues.md) on $d$ sites. On $m$ consecutive copies repeat the positive noncrossing coefficients $H=TU$ and $K=TV$ unchanged. Permit an arbitrary permutation of the copies at each source of $P$, with the original $P$ as its quotient. The exact filled group has one normal generator per copy except at the marked copy, together with two distinguished elements. Passing forces a precise integral transfer identity. In a passing affine action every local transport has order dividing three even if the base permutations have arbitrary orders.

## A presentation independent of the number of copies

All words act on the right. Write $T$ for the base successor, $o=d-1$, and
$$
        B=PVP^{-1},\quad D=P^{-1}UP,\quad BD=T,\qquad
        b_i=iB,\quad c_i=iBP^{-1},\quad f_i=iTP^{-1}.
$$
Let $t$ advance the copy and let $x_i$ be the copy transport at site $i$ of $P$. On the fine numerical set the successor advances the copy only at its base wrap. Its inverse advances the copy by $t^{-1}$ at base residue zero. The fine coefficients are $\widehat U=\widehat T^{-1}\widehat H$ and $\widehat V=\widehat T^{-1}\widehat K$, so each contains one such inverse wrap. They are inverse noncrossing because the positive coefficients are noncrossing on each separate copy.

Set $\alpha_i=[iP=0]$, $\beta_i=[c_i=0]$, $\gamma_i=[i=o]$ and read
$$
     r_i=x_i t^{-\alpha_i} x_{b_i}^{-1} x_{c_i}^{-1}
                         t^{-\beta_i}x_{f_i}t^{-\gamma_i}.
$$
These are the transport words of $PVP^{-2}UP T^{-1}$. The first wrap occurs on the $V$ step, the next on the $U$ step and the last on the terminal $T^{-1}$. Thus the fine permutation equation holds precisely when every $r_i$ fixes every copy. Put
$$
   F=\langle t,x_0,\ldots,x_{d-1}\mid r_i,\ i\ne o\rangle,\qquad
   l=r_o,\quad G=F/\langle\!\langle l\rangle\!\rangle_F,\quad
   \epsilon=[oP=0],\quad \mu=x_o t^{-\epsilon}.
$$
No power restriction on $P$ or $PT^{-1}$ enters this presentation.

Use right cosets $M\backslash F$, with the final numerical copy as $M$. The element $t$ acts by an $m$-cycle and $Mt^j$ has numerical copy $j-1\bmod m$. Require $l$ in the core of $M$. The other full-clock test is made by reading $\widehat U\widehat D\widehat V\widehat D^{-1}$ on the resulting action. The fine exposure test is equivalent to base exposure and $\mu\in M$. In fact the two sites to compare on a $\widehat V\widehat T$ cycle are 0 and the image under $\widehat P$ of the final site. Walking back by $\widehat T^{-1}$ puts them on a $\widehat K$ cycle. The first site is now the final site, and the second has base residue $oPT^{-1}$ and copy $M x_o t^{-\epsilon}$. A $\widehat K$ cycle stays inside a single copy.

## The native group on the right cosets

For any such numerical action the full native group equals
$$
       M \big/ \big\langle\!\big\langle
             t^m,\ \mu,\ t^j l t^{-j}\ (1\le j<m)
            \big\rangle\!\big\rangle_M .                              \tag{1}
$$
Use the Schreier graph with one arrow per generator at every copy and put independent group labels on its arrows. The $r_i$ rows for $i\ne o$ give the lifted defining relations of $F$. Take as tree the first $m-1$ successive $t$ arrows from $M$. Collapsing it leaves the usual presentation of $M$. The relation $t^m=1$ sets the remaining $t$ update equal to one, as required for the numerical successor and the two coefficients to carry empty labels. Each nonmarked row over $o$ reads the loop $l$ at its own copy, giving the displayed conjugate on return to $M$. The omitted original row is exactly the one at the final copy. Its ground condition sets the label on the $x_o$ arrow from $M$ to one. Its endpoint is $Mt^\epsilon$ by exposure. Returning from there gives the based loop $\mu$, modulo $t^m$. This proves (1) and its converse for arbitrary sheet labels.

## The integral transfer at the omitted copy

If (1) is trivial, the $m+1$ displayed classes are an integral basis of $M_{\rm ab}$. The index-$m$ cover of the displayed presentation for $F$ has $md+1$ generators after tree choice and $m(d-1)$ relators, hence rational first Betti number at least $m+1$. Generation by those same $m+1$ elements gives the assertion over $\mathbb Z$.

Adding all $r_i$ in abelianization cancels the four $x$ columns, since each position runs through all the sites. The inverse wraps contribute exactly $-3[t]$. It follows that $[l]=-3[t]$ in $F_{\rm ab}$. Also $F=M\langle t\rangle$ since $t$ is full. Thus $[t]$ and $[\mu]$ generate $F_{\rm ab}$ by the preceding basis of $M_{\rm ab}$. The presentation of $F$ has deficiency two, so they form a free basis.

Transfer from $F$ to $M$ takes $[l]$ to the sum of its $m$ based lifts since $l$ fixes every copy. It takes $[t]$ to $[t^m]$. In particular the one omitted class is
$$
              [l]_M=-3[t^m]_M-\sum_{j=1}^{m-1}[t^j l t^{-j}]_M .
$$
Let $\bar M$ be the copy stabilizer in $G$. Passing gives
$$
        G_{\rm ab}=\mathbb Z[\mu]\oplus C_3[t],\qquad
   \bar M_{\rm ab}=\mathbb Z[\mu]\oplus C_3[t^m].
$$
Indeed passing to $\bar M$ kills all $m$ conjugates of $l$ in $M$. The formula above specifies their span in the integral basis, including the coefficient three. The group $\bar M$ is normally generated by $\mu,t^m$. Killing both normally in $G$ therefore gives the cyclic group of order $\gcd(3,m)$ generated by $t$. Because $[t]$ has odd order in $G_{\rm ab}$, its full permutation cycle has positive sign, so $m$ is odd.

## Affine actions

Suppose the transports are affine on $\mathbb Z/m$ and $t$ acts by $j\mapsto j+1$. The multiplier maps to the abelian group $(\mathbb Z/m)^\times$ and kills $t$. Modulo $[t]$ all $[x_i]$ equal $[\mu]$ in $F_{\rm ab}$. Indeed the homomorphism sending every $x_i$ to 1 and $t$ to 0 sends $\mu$ to 1, a generator of this infinite cyclic quotient. Consequently every transport has the same multiplier $\lambda$. Write $x_i(j)=\lambda j+a_i$. The translation in $r_i$ is
$$
       \lambda^{-1}(a_i-a_{b_i}) + a_{f_i}-a_{c_i}
                       -\lambda^{-1}\alpha_i-\lambda\beta_i-\gamma_i .
$$
Sum in $i$. The four offset sums cancel, giving
$$
                         \lambda^2+\lambda+1=0\pmod m.                 \tag{2}
$$
Thus $x_i^3=1$ on the copies for every $i$. This applies to the local transports; a base cycle can still have a nontrivial product of its transports. At a prime degree $p>3$, a passing affine image requires $p=1\bmod 3$ and $\lambda$ of order three. A reflection multiplier $-1$ is impossible in every nontrivial degree. With only translations the degree divides three. More generally the latter assertion applies to a cyclic intermediate copy action in which $t$ is full, directly by $3[t]=0$.

The verifier compares the complete finite action and ordered native rows against the three-wrap presentation and checks the marking at the final copy. [Verification](verify_repeated_opposite_conjugations.py)
