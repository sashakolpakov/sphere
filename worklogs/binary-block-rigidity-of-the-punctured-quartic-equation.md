# Binary block rigidity of the punctured quartic equation

In the [quartic test of the two-rail flag action](a-quartic-permutation-equation-from-the-two-rails.md) write $R(i)=i+1$ on $g$ letters. Suppose
$$
                p R p a^{-1}p^2=b
$$
and the positive native rows, with the one specified omission, have zero first homology over $\mathbb F_2$. The following test forces imprimitivity of the **unknown** $p$ from the actions of the coefficients. Noncrossing and the other filtering conditions may be imposed afterwards.

Let $2d\mid g$. Suppose $a,b$ induce permutations on the residue classes both modulo $d$ and modulo $2d$, and $p$ already induces a permutation $p_d$ modulo $d$. Reduction of any permutation in this statement means that its image residue depends only on the original residue. Then $p$ induces a permutation modulo $2d$ **if and only if**
$$
              \operatorname{sgn}(R_{2d})\operatorname{sgn}(a_{2d})
                         =\operatorname{sgn}(b_{2d}).                    \tag{1}
$$
When (1) holds, that induced permutation is uniquely determined by $p_d$ and $p(0)\bmod 2d$. In particular there are at most two possible continuations of a given $p_d$. The initial modulus $d=1$ imposes no condition on $p$.

Consequently if $g=2^s$ and the coefficients preserve this entire binary tower and satisfy (1) at each level, at most $g$ numerical permutations can pass for fixed $a,b$. The value $p(0)$ determines the entire permutation. Summing over the two noncrossing coefficients still costs only an exponential factor. More generally the argument determines the action on the largest such initial binary quotient of any $g$.

## The one missing occurrence and the coarse matrix

Put $h=Rp$ and $K=a^{-1}p^2$. The unpunctured word at $i$ is $(u_i u_{pi})(u_{Ki}u_{hKi})$. In ordinary permutation composition $hKi=p^{-1}bi$. Thus its binary exponent matrix acts by
$$
             (Nz)_i=z_i+z_{pi}+z_{Ki}+z_{hKi}.
$$
Every row and column has sum zero modulo two. The punctured matrix $N'$ differs in the one entry in column zero and row $b^{-1}p(0)$, even if the original letter occurred several times there. By the hypothesis $N'$ is invertible. It follows that $N$ has rank $g-1$, with both its right and left kernels equal to the constant line.

When $p$ and the coefficients descend to $d$, the space of block-constant functions is invariant under $N$. Identify the restriction with the same four-permutation matrix $N_d$ on $d$ sites. Its kernel is the constant line since the global kernel is. Each of its columns again has even sum, so its image consists of **all** even-total functions on those $d$ sites, including when $d$ itself is even.

## Testing the next bit

Choose any permutation $q$ on the $2d$ sites above $p_d$, with $q(0)=p(0)\bmod 2d$. In this paragraph all fixed coefficients in products with $q$ are their induced permutations at $2d$. The two permutations
$$
                      q R q a^{-1}q^2,\qquad b
$$
agree after reduction modulo $d$. Every permutation transporting a two-element block to another commutes with the involution exchanging the two sites in every block. The two displayed outputs therefore differ by a fibre bit $v_j$ that depends only on the input residue $j\bmod d$. The sum of these bits is zero exactly under (1), since a different bit contributes one transposition to their relative sign, and $q$ appears four times.

For a fine site $i$, define $z_i$ as the bit by which $p(i)\bmod 2d$ differs from $q(i\bmod 2d)$. This definition only presupposes that $p$ descends to $d$. In the quartic expression replace the four variable arrows one at a time by those of $q$, working backwards from the last one. A change made at a source reached by the true $p$ contributes its bit unchanged at the output: every remaining arrow is now a genuine two-fibre permutation. The successive true sources in forward order are $i,pi,Ki,hKi$. Comparing with the actual endpoint $bi$ gives
$$
                            N z=v^\uparrow ,
$$
where the arrow denotes pullback from the $d$ sites. At zero $z_0=0$.

Under (1), solve $N_d\theta=v$ with $\theta_0=0$. The image and kernel calculations give existence and uniqueness with that base value. Then $z-\theta^\uparrow$ is a constant in $\ker N$ and vanishes at zero. Hence $p$ at the next level is exactly $q$ followed on the input block $j$ by the bit change $\theta_j$ in the output. This is a permutation on $2d$ and depends only on the stated data. Conversely, if $p$ descends to $2d$, taking signs of its induced quartic equation directly gives (1).

For example, take the two reflections $a(i)=A-i$ and $b(i)=A+1-i$ on $2^s$ letters. They satisfy the sign test at every level because $b=Ra$. Every translation $i\mapsto i+c$ solves the unpunctured equation. For any passing $p$, choosing $c=p(0)$ and using that translation as $q$ at the successive levels makes every bit defect zero. Thus only translations can pass. For $b(i)=A-1-i$ the same argument with $i\mapsto c-i$ forces a reflection. The theorem applies to binary homology, so it supplies candidates before the remaining noncrossing, exposed-pair and nonabelian tests.

## Symmetric form of the noncrossing coefficients

Put $A=a^{-1}$, $B=Rb$, $u=Rp$ and $v=p^{-1}$. Then $A,B$ are both prefixes of $R$ in transposition length: the two given conditions $c(a)+c(Ra)=c(b)+c(Rb)=g+1$ give this by conjugating products where needed. The equation and the two full clocks become
$$
                 u^2 A=Bv^2,\qquad uv=R,\qquad uv^{-1}\text{ full}.
$$
Another form places $K$ simultaneously on two full transposition geodesics: between $p^2$ and $hp$, and between $(ph)^{-1}$ and $h^{-2}$. Indeed $a=p^2K^{-1}$, $Ra=hpK^{-1}$, $b=phK$ and $Rb=h^2K$. The distance between either pair of endpoints is $|R|=g-1$.

[Tests of binary descent, reconstruction and both rotation conventions](verify_quartic_binary_blocks.py)
