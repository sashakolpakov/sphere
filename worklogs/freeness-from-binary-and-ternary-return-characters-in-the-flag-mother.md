# Freeness from binary and ternary return characters in the flag mother

Let \(Y=\Gamma/J\) be a finite transitive action of the [flag mother](mother-group-permutation-coordinates.md), with \(P=\langle b,t\rangle\) transitive on \(Y\). Put \(p=b^{-1}t\), \(h=ab\), and let \(R\) be the normal closure in \(J\) of all based first returns of \(p\). No freeness is assumed.

**Theorem.** If \(Y\) has more than one site and \(J/R\) admits no nonzero character into either \(\mathbb F_2\) or \(\mathbb F_3\), then the two finite factors \(A_4=\langle a,b\rangle\), \(S_3=\langle a,t\rangle\) both act freely. The modular pair \((b,t)\) has genus zero. In particular both conclusions hold whenever \(J=R\), including on quotient blocks where freeness was not known beforehand.

## Cycle and rank formulas

Use the following data:
\[
 \,n=|Y|,\qquad B=|\operatorname{Fix}(b)|=|\operatorname{Fix}(a)|,\qquad
 T=|\operatorname{Fix}(t)|=|\operatorname{Fix}(hp)|,\qquad
 A=|\operatorname{Fix}(h)|.
\]
The first equality comes from conjugacy of the order-three subgroups of \(A_4\); the second from conjugacy of \(hp=at\) and \(t\) in \(S_3\). Write \(u_i,v_i\) for the numbers of size-\(i\) orbits of \(A_4,S_3\) respectively. In the connected modular rotation let \(g\ge0\) be specified by \(c(b)+c(t)+c(p)=n+2-2g\), with \(c\) counting all cycles. Thus
\[
                   c(p)=n/6+2-2B/3-T/2-2g .
\]
The involutions \(h,hp\) induce the same permutation of the \(p\)-cycles, since both invert \(p\). Each preserved cycle hosts two fixed sites counted with multiplicity across the two involutions: the two maps on a cycle of length \(l\) read \(j\mapsto d-j\) and \(j\mapsto d-1-j\). The other cycles host none. The number of preserved cycles is therefore \(s=(A+T)/2\). Based returns of paired cycles are conjugate inverses in \(J\). For a preserved cycle its own return is conjugate in \(J\) to its inverse: the reflected basepoint on that cycle differs by a power of \(p\). Hence the returns can span dimension at most \((c(p)+s)/2\) over \(\mathbb F_2\), and at most \((c(p)-s)/2\) over \(\mathbb F_3\).

The amalgam graph of \(J\) has the \(A_4,S_3\) orbits as its vertices, with one edge per \(a\)-orbit. Its free graph rank is
\[
 \beta=1+(n+2B)/3-(n+8B+3A)/12-(n+2B+3T)/6
       =n/12+1-B/3-A/4-T/2 .
\]
The two subtracted quantities are the orbit-averaging formulas in the finite factors. In abelianization the vertex groups contribute in addition to \(\beta\) dimensions, subject to the identifications of the edge groups. This follows by choosing a spanning tree in the connected amalgam graph and abelianizing its stabilizer presentation.

Over \(\mathbb F_2\) the edge groups have zero dimension. On the \(A_4\) side the only contributions come from stabilizers \(V_4,C_2\) of orbits of sizes three and six. Their total dimension is \(2u_3+u_6=(A-u_1+u_3)/2\), since \(A=u_1+3u_3+2u_6\). On the \(S_3\) side the binary contributions are one dimension each from stabilizers \(S_3,C_2\), totalling \(v_1+v_3=T\). Subtracting the return budget gives
\[
 \dim H_1(J/R;\mathbb F_2)\ \ge\ g+(T+u_3-u_1)/2.             \tag{1}
\]

Over \(\mathbb F_3\) the \(A_4\)-side contributes \(B=u_1+u_4\) dimensions, one each from stabilizers \(A_4,C_3\). Each such orbit has exactly one \(a\)-fixed site. Its edge stabilizer \(C_3\) maps isomorphically onto that vertex's one-dimensional ternary abelianization. These \(B\) edge identifications solve for the \(B\) distinct \(A_4\)-side coordinates regardless of their other endpoints. Every other edge stabilizer is trivial. The remaining vertex dimensions come from the \(v_2\) orbits with stabilizer \(C_3\) on the \(S_3\) side. In particular \(\dim H_1(J;\mathbb F_3)=\beta+v_2\). Subtraction of the ternary return budget gives
\[
                      \dim H_1(J/R;\mathbb F_3)\ \ge\ g+v_2.   \tag{2}
\]

## Eliminating the last stabilizers

Vanishing in (2) gives \(g=v_2=0\). All \(a\)-fixed sites now belong to size-one \(S_3\) orbits, since the only other possibility is size two. An \(A_4\)-fixed site would therefore be fixed by \(t\) as well, contrary to nontrivial transitivity. Thus \(u_1=0\). Vanishing in (1) gives \(T=u_3=0\), and then no \(a\)-fixed sites exist. The \(S_3\) action is free. The only possible nontrivial stabilizers in \(A_4\) are now the \(k=u_6\) copies of \(C_2\).

Suppose \(k>0\). The amalgam graph has trivial edge groups, hence \(J\) is a free product of a free group of rank \(\beta\) and these \(k\) copies of \(C_2\). Here \(s=k\), and the number of pairs of distinct \(p\)-cycles is exactly \(\beta\). Each preserved cycle has even length \(2e\), because \(hp\) has no fixed site. Its two \(h\)-fixed sites are opposite. At either one, the return \(p^{-2e}\) is the product
\[
                       (p^{-e}h p^e)h .
\]
After transport to the root, both factors are nonidentity vertex involutions, each conjugate in \(J\) to the generator of one of the \(k\) copies of \(C_2\). To see this directly, both fix the corresponding \(A_4\) vertices in the amalgam tree; all nontrivial vertex stabilizers have just been listed. Thus every preserved-cycle return has zero free coordinate and even total parity among the \(k\) involution coordinates. Together these can span at most \(k-1\) dimensions over \(\mathbb F_2\). The other returns span at most \(\beta\), leaving a nonzero binary character on \(J/R\). The contradiction proves \(k=0\).

The nontrivial-action hypothesis is essential: on the one-site action the two factors fix the site and the quotient by the normal closure of \(p\) is trivial. The [period-six exclusion](no-period-six-coset-quotient-in-the-flag-mother.md) is also immediate from the theorem and its affine description: that action has a unique \(p\)-fixed site, necessarily fixed by \(h\), whereas here \(h\) acts freely.

[Direct Schreier character checks in both characteristics](verify_flag_return_character_freeness.py)
