# An arbitrary parity-exchanging matching over the long return

In the [seven-block action of the flag mother](seven-block-lifts-of-the-twisted-square.md) put $w=k=K=hP$. Name two banks $E_i,O_i$ for $1\le i\le m$, choose the matching $P(E_i)=O_i$, and put $h=(a,b)$ on the banks. Then $K$ is a full cycle and $|h|+|P|=2m-1$ if and only if the cycle-incidence graph of $(a,b)$ is a tree. Indeed $K^2|_E=ab$, $|P|=m$, and the tree condition is exactly transitivity with $|a|+|b|=m-1$.

For a candidate $H$ let $L=hH$ and $C=HKH^{-1}$. The numerical equation for $H$ is $CLC^{-1}=P$. Consider every $L$ pairing the two banks, with $L E_i=O_{g i}$ for an arbitrary permutation $g$ and $H=h^{-1}L$. This allows arbitrary order for $s=ga$. Matchings with pairs within a bank are outside this parametrization.

Set $c=s^{-1}b$, $U=c^{-1}ac$ and $Q=bU b^{-1}U^{-1}$. The exact numerical parameter space consists of
$$
             c^3=Q,\qquad (U,c^{-1}bc)\text{ a tree}.                 \tag{1}
$$
The recovered permutations are $a=cUc^{-1}$, $s=bc^{-1}$ and $g=sa^{-1}$. The full quotient of the stabilizer by the based returns has the presentation
$$
 \left\langle y_j\ \middle|\ y_j=y_{Uj}\,y_{U c^{-1} b j}\,y_{U c^{-2} b j}\,y_{Q^{-1} b j}\right\rangle. \tag{2}
$$
This extends the [order-three computation](three-cyclic-rotations-over-the-long-seven-block-return.md).

## Checking the permutations and the words

The $E$-to-$O$ and $O$-to-$E$ parts of $C$ are $b^{-1}(ga)^2$ and $a^{-1}(g^{-1}b)^2$ respectively. The equality $CL=PC$ therefore reads $a^{-1}(g^{-1}b)^2g=b^{-1}(ga)^2$. Here $g^{-1}b=ac$, so the two sides are $c a c s a^{-1}$ and $c^{-1}s$. Equivalently $sas^{-1}=c^2ac$. On substituting $a=cUc^{-1}$ and $s=bc^{-1}$ this says $bU b^{-1}=c^3 U$; conjugating the tree by $c^{-1}$ yields (1).

Write $X$ for the site letters on the two banks. The original seven-block row with old index $H^{-1}j$ can be rearranged as
$$
 X_j=X_{H^{-1}j}^{-1}X_{K H^{-1}j}X_{K H^{-1}L j}^{-1}X_{H^{-1}L j}.
$$
The right side at $Lj$ is the inverse of the one at $j$. Eliminate $X_{O_{g i}}=x_i^{-1}$ with $X_{E_i}=x_i$. The row at $E_i$ becomes
$$
 x_i=x_{a i}\,x_{a g a i}\,x_{(g^{-1}b)^2g i}\,x_{g^{-1} b g i}
     =x_{a i}\,x_{a s i}\,x_{a c^{-1}s i}\,x_{c^{-2}s i}.
$$
The third index follows from the equation for $CL$ and the fourth from $a c s a^{-1}=c^{-2}s$. Setting $i=cj$ and $y_j=x_{cj}$ gives (2).

[Verification against the seven-block equation and native words, including orders of $s$ greater than three](verify_cyclic_long_return.py).
