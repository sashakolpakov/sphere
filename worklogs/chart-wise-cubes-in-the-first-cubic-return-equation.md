# Chart-wise cubes in the first cubic return equation

Use the [exact two-equation quotient](the-exact-quotient-by-the-first-copy-transport.md) of the split flag action, with right permutations. Let $X=srs$, $B=rsA$, $U=BC^{-1}$, $R=Us$, $V=X C^2 U^2 X$ and $G=s C V s r C^{-2}s$. Assume the numerical relative equations, including $B X B^{-1}=s$. Here $s,r$ have identity labels. In the first full equation $G r G^{-1}=R$, the labels of $A$ and $C$ are unrestricted. In particular the labels of $C^3$ need not be trivial even when the relative label group is trivial, and the different triangular components can carry independent cubes.

## Two involutions

Any solution of the first equation satisfies $sUs=U^{-1}$ with labels, since $R$ is an involution. Conversely, assuming this labelled reflection, put
$$
        c=C^3,\qquad K=C X C^{-1},\qquad M=c U^2s c^{-1}.
$$
Both $K,M$ are labelled involutions. Numerically they are $Us$ and $U^2s$ respectively. Since $Xsr=s$, one has
$$
                G=s K M C s.
$$
Conjugating the first equation by $s$ therefore gives exactly
$$
                         K M K M K=sU .
$$

## Labels indexed by triangular components

Choose one element $h$ of any coefficient group per $\langle U,B\rangle$-component and write $h_i$ for its value at site $i$. In particular $h$ is constant under $U$, $B$ and $C$. On the $C$ arrow starting at $i$ put the label $h_i$, and on the $U$ arrow put $h_{is}h_i^{-1}$. These prescriptions give $B=UC$ the label $h_{is}$, and the induced label on $A$ at $j$ is $h_{jX}$. The labelled reflection holds, because the pair of values $(h_i,h_{is})$ stays the same under $U$ and reverses under $s$.

For $a=h_i,b=h_{is}$ write $x=a b^{-1}$. The output of $K$ at $i$ has label $x$, using numerically $K=Us$. The output of $M$ has label $j=a^3 x^{-2} b^{-3}$. Both involutions reverse $(a,b)$, and at exchanged pairs the respective labels are $x^{-1},j^{-1}$. Finally $sU$ has label $x$. Thus the first equation holds **if and only if** the following word vanishes for all pairs encountered:
$$
     (xj^{-1})^2=1
     \quad\Longleftrightarrow\quad
     \bigl(b^2(a b^{-1})^2a^{-2}\bigr)^2=1 .
$$
Here the word on the right is the conjugate by $a^{-1}$ of the expression on the left. The $C^3$ label at $i$ is exactly $h_i^3$.

All abelian groups satisfy the displayed law for arbitrary $a,b$. More generally in a group of class at most two put $k=b a b^{-1}a^{-1}$. Then $(a b^{-1})^2=k^{-1}a^2 b^{-2}$ and $b^2 a^2 b^{-2}a^{-2}=k^4$. The word is $k^6$, so arbitrary chart labels work whenever the commutator subgroup has exponent dividing six. For example one can choose different reflections in the dihedral group of order eight, producing different noncentral $C^3$ labels. In the [factorial thirteen-residue family](factorially-many-inequivalent-rigid-second-cubic-transports.md), over the rationals the first equation alone therefore admits independent scalar cubes on every triangle chart even though the pure action is transitive and the relative group trivial.

## The remaining clock equation on these labels

Put $Y=A\ell$, $p=\ell^{-1}I$. At site $i$ the label on $V$ is
$$
                 v_i=d^2(e d^{-1})^2,\qquad
             d=h_{iX},\quad e=h_{iA^{-1}Xs}.
$$
Indeed $C^2$ starting at $iX$ contributes $d^2$. At the subsequent site $j=iXC^2$, one has $h_j=d$ and $h_{js}=h_{jU^2s}=e$ because numerically $V=A^{-1}$. This gives the second factor.

Consequently the last full equation on this family of label assignments is $h_{iX}h_{iYX}=v_{ip}$, deleting the first factor at $i=0$. With additive abelian labels it becomes
$$
        h_{iX}+h_{iYX}=2h_{ip A^{-1}Xs}
$$
with the same shortening. Over $\mathbb F_2$ these particular chart labels always vanish if $\ell$ is full and $Y$ fixes $0$. The unshortened equalities identify the $Y$ neighbors of the chart function $i\mapsto h_{iX}$; the omitted self-comparison at $0$ is tautological. This function is already constant under $A$ since $XAX=B$, so the full $\ell=A^{-1}Y$ connects every value, and the shortened equation sets the common value to zero. Over other coefficient groups the transport on the right still enters the test.

These identities describe one explicit family of unrestricted labels. They give necessary tests for a full pass at any prescribed clock. Vanishing of this family alone does not establish a full pass.
