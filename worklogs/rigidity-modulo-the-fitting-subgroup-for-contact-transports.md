# Rigidity modulo the Fitting subgroup for prescribed transports

Fix the [contact equation](the-contact-permutations-of-a-paired-letter-action.md)
\[
                   \alpha[D\alpha_A]_B\alpha^{-1}=\omega.           \tag{1}
\]
Here \(D\) cycles each string of \(B\)'s followed by its \(A\) letter,
\(\alpha_A\) is the given permutation on the \(A\) indices and the
identity on \(B\), and brackets denote first return. Put
\(U=D\alpha_A,\ \beta=[U]_B\). Every cycle of \(U\) has both kinds of
letter. Products act right to left.

Use a finite group \(H\le\operatorname{Sym}(\Omega)\) for transports
on a set of sheets. Every arrow can carry a prescribed element of
\(H\) acting on the left on its sheet. The sheets at \(A_i,B_i\) use
the same indexing for the pair matching. Fix lifts of \(D,\omega\)
and the projected \(\alpha\). The unknown is one transport \(T_i\in H\)
for each arrow \(i\to\alpha i\), with the same transports used for
\(\alpha\) in (1) and on the \(A\)'s in \(\alpha_A\). A lifted
\(\alpha_A\) still fixes every \(B\)-site. Assume the prescribed \(D\)
is an actual string lift, so each lifted string ends at its own single
\(A\)-site. The transports within those strings, and on \(\omega\),
can be nontrivial.

**Theorem.** Let \(T\) be a solution of the lifted equation for which
the abelianization of the paired-letter group upstairs is trivial.
Let \(T'\) be any other solution with these same coefficients and the
same projection. Set
\[
   d_i=T_i^{-1}T'_i,\qquad M=\langle h d_i h^{-1}:i\in[m],\ h\in H\rangle,
   \qquad M'=[M,M].
\]
Then \(M'\) and \(M\) have exactly the same orbits on \(\Omega\).

In particular the passing lifts inject into the possible transport
tuples modulo the Fitting subgroup \(\operatorname{Fit}(H)\), the
largest normal nilpotent subgroup of \(H\). There are at most
\[
                       |H/\operatorname{Fit}(H)|^m                 \tag{2}
\]
such lifts. For a nilpotent transport group there is at most one.
The coefficients are fixed throughout this comparison. The quotient
in (2) is a group quotient, so no faithfulness on a smaller sheet
set is required.

## The linear map on a sheet module

For a prime \(p\) let \(V\) be any left \(\mathbb F_p H\)-module.
Use the paths in the left side of (1), with transports from \(T\).
There is one path for each input index. In the output for that path
of a linear map \(\mathcal D_V:V^m\to V^m\), sum the following terms.

* A forward use of \(T_j\) contributes \(P^{-1}v_j\), with \(P\) the
  transport from the input to the site just before the arrow.
* A reverse use contributes \(-P^{-1}v_j\), now taking \(P\) up to
  the site just after the reverse arrow.

Thus both terms use the sheet at the source of the **forward** arrow.
The path from \(\alpha i\) first uses \(T_i^{-1}\), then follows \(U\)
from \(B_i\) to \(B_{\beta i}\), then uses \(T_{\beta i}\).

Take \(E=\mathbb F_p[\Omega]\), the permutation module. On coordinate
\(s\) the vector \(P^{-1}v_j\) has value \(v_j(Ps)\). Consequently
\(\mathcal D_E\) is the scalar first-return matrix on the full lifted
list of indices. To see its kernel explicitly, use the lifted indices
temporarily, dropping the hats. A scalar vector \(x\) in the kernel
obeys
\[
 x_i=\sum_{A_t\text{ visited between } B_i,B_{\beta i}} x_t
           +x_{\beta i}.                                          \tag{3}
\]
The values \(x_i\) are constant along each nonempty string of \(B\)'s.
Write \(L_i\) for the index of the first \(A\) following \(B_i\)
and put \(x_i=u_{L_i}\). At the last \(B\) in a string, (3) says
that the difference between the value of \(u\) there and at the next
nonempty string is the sum of \(u_{L_t}\) along the intervening
\(A\)-path. Equivalently extend \(u\) uniquely to the empty strings by
\[
                     u_j=u_{\alpha j}+u_{L_j}.                     \tag{4}
\]
Indeed summing (4) starting at the current nonempty string and stopping
just before the next one gives exactly (3). Every \(\alpha\)-cycle
meets a nonempty string, so this is reversible.

The reduced group equations at a string
\((B_{j_1},\ldots,B_{j_s},A_i)\) are
\[
                   x_{\alpha^{-1}i} x_{j_1}\cdots x_{j_s}=x_i
\]
in multiplicative generator notation, by successively eliminating
the \(B\)-variables. Thus (4) is the transpose kernel of the
abelianized relation matrix. The hypothesis on the lift makes
\(\mathcal D_E\) invertible over every prime field.

Every block of \(\mathcal D_E\) is a sum of signed actions of elements
of \(H\). Therefore it preserves the product of \(m\) copies of
every \(H\)-submodule. Its restriction is invertible by finite
dimensionality, and the induced quotient maps are invertible as well.
In particular \(\mathcal D_V\) is invertible on every \(H\)-subquotient
of \(E\). The map itself need not commute with the whole \(H\)-action.

## Comparing two solutions

Suppose \(\chi:M\to(V,+)\) is a homomorphism with
\(\chi(hdh^{-1})=h\chi(d)\) for all \(h\in H,\ d\in M\).
Put \(v_i=\chi(d_i)\). In a path, substitute \(T_j d_j\) for \(T_j\)
at each occurrence. This puts \(d_j\) just before a forward arrow
and \(d_j^{-1}\) just after a reverse arrow. Moving each difference
back to the path input conjugates it to \(P^{-1} d_j^{\pm1} P\)
with exactly the prefix \(P\) used above. This follows also by
successive multiplication of the prefixes, comparing new and old
transports at each step. The full difference is the identity because
the output transports are prescribed. Applying \(\chi\) therefore gives
\[
                             \mathcal D_V v=0.
\]
If \(V\) is an \(H\)-subquotient of \(E\), invertibility gives
\(\chi(d_i)=0\) for every \(i\). Equivariance and normal generation
now force \(\chi=0\).

## A quotient detecting changes of orbits

For an \(M\)-module \(W\), denote by \((M-1)W\) the span of the
differences \(dw-w\) with \(d\in M\). Use
\[
              I=(M-1)E,\qquad V=I/(M-1)I .
\]
Both subspaces are \(H\)-invariant because \(M\) is normal. Pick one
sheet \(s_O\) per \(M\)-orbit \(O\). The map
\[
 \chi(d)=\sum_O(e_{d s_O}-e_{s_O})\pmod{(M-1)I}
\]
is independent of the representatives, since two basis vectors in the
same orbit differ by an element of \(I\). It is \(H\)-equivariant,
and is additive on products by expanding
\(d_1d_2-1=(d_1-1)+(d_2-1)+(d_1-1)(d_2-1)\).

If \(M'\) fails to act transitively in the orbit of a sheet \(s\),
the abelian quotient \(M/(M_s M')\) is nontrivial. Here \(M_s\)
denotes the sheet stabilizer. Choose a prime \(p\) and a nonzero
homomorphism \(\theta:M\to\mathbb F_p\) vanishing on \(M_s M'\).
The functional on \(E\) assigning \(e_{d s}\mapsto\theta(d)\)
and zero on the other orbits is well defined. It annihilates
\((M-1)I\) because the difference of its values under a given group
element is constant within each orbit. Its composition with \(\chi\)
is \(\theta\), contradicting the preceding paragraph. This proves
the orbit assertion.

Finally, if \(T_i,T'_i\) agree modulo \(\operatorname{Fit}(H)\)
at every site, then \(M\) is nilpotent. A nontrivial orbit would
have \(M_s<M\). In a finite nilpotent group every maximal subgroup
is normal with quotient of prime order, so a maximal subgroup
containing \(M_s\) also contains \(M'\). This contradicts
\(M_s M'=M\). Hence all orbits are singletons and faithfulness gives
\(M=1\), proving (2).

[Verifier for nontrivial coefficient transports and the sheet-module calculation](verify_contact_transports.py)
