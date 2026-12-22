# A forced order-five quotient from even cycles in the signed action

Use the [signed list reduction](a-signed-permutation-and-one-relator-per-position-in-the-mother.md). For a signed
permutation \(s\) of \([k]\), put \(X(i)=-i,\ T(i)=i+1\) on
\(\mathbb Z/(2k+1)\) and let \(P\) have image list
\((s_1,\ldots,s_k,0,-s_k,\ldots,-s_1)\), starting at site 0. The two
tests considered here are
\[
 c(PX)+c(PT)=k+2,\qquad
 G(s)=\langle a_1,\ldots,a_k\mid a_{i-1}a_{s_i}a_i=1,\ 1\le i\le k\rangle=1
\]
with \(a_0=1,\ a_{-j}=a_j^{-1}\). We write \(c\) for cycle count, \(o\)
for joint orbit count, and multiply permutations right to left.

Take arbitrary \(p,\sigma\in S_m\), \(h=(1\,2\,\cdots\,m)\),
\(k=2m+1\), and set
\[
 s_1=-k,\qquad s_{2i}=-2\sigma(i),\qquad
 s_{2i+1}=2p(i)-1\qquad (1\le i\le m).                         \tag{1}
\]

**Proposition.** Suppose every cycle of each of \(p,\sigma\) has even
length. If the cycle count holds for (1), then \(G(s)\) has a quotient
of order two or five. More precisely, if the binary relation matrix
has full rank, \(p,\sigma\) both interchange even and odd numerals and
the order-five character is explicit. This includes all pairs of
perfect matchings, with no assumption on the cycle lengths of their
product. The conclusion concerns triviality. A group of bounded finite
order can still be used through the
[finite group transfer](sphere-growth-from-triangulations-with-finite-fundamental-group.md).

## Two return permutations and the group equations

Define
\[
 \Pi=\sigma h^{-1}p,\qquad C=\sigma p\sigma^{-1},\qquad
 B=h^{-1}\sigma h,\qquad Q=\sigma h\sigma^{-1}=C\sigma\Pi^{-1}.
\]
Then
\[
 c(PX)=1+c(\sigma)+c(C\Pi),\qquad
 c(PT)=c(p)+c(\Pi B).                                            \tag{2}
\]
To see this, write \(e_j=2j,\ b_j=2j-1\), with \(e_0=0,\ b_{m+1}=k\).
For \(PX\), one cycle is \((0,-k)\) and the \(e_j,\ 1\le j\le m\),
carry \(\sigma\). The remaining cycles have segments
\[
 b_{j+1}\longmapsto -b_{p j}\longmapsto -e_{\sigma p j}
       \longmapsto b_{p\sigma p j},\qquad b_1\longmapsto b_{m+1}.
\]
Removing \(b_{m+1}\) gives the return \(p\sigma p h^{-1}\) on the
first \(m\) positive odd sites. Its cycle count is \(c(C\Pi)\).

For \(PT\) the first \(m\) positive odd sites carry \(p\). Start each
other segment at \(e_{j-1}\) and take the steps
\[
 e_{j-1}\longmapsto -e_{\sigma j}
   \longmapsto -b_{p h^{-1}\sigma j}
   \longmapsto e_{\sigma h^{-1}p h^{-1}\sigma j}.
\]
Insert \(k\) after \(-e_1\) and \(-k\) after \(-b_1\). Replace a terminal
\(e_m\) by the two steps through \(e_m\) to \(0\). In the index \(j\)
the return is \(h\Pi B h^{-1}\), proving (2).

Set \(x_i=a_{2i-1},\ u_i=a_{2i}\) for \(1\le i\le m\). The first row
identifies \(a_k=x_1\). The remaining rows become
\[
 u_i x_i=u_{\sigma i},\qquad u_i x_{p i} x_{h i}=1.              \tag{3}
\]
Indeed the even row is \(x_i u_{\sigma i}^{-1}u_i=1\). Eliminating
\(u_i\) gives \(x_i=x_{p i}x_{h i}x_{h\sigma i}^{-1}x_{p\sigma i}^{-1}\).
Relabel by \(y_{\sigma i}=x_i\). Over \(\mathbb F_2\) the square
presentation on the \(y\)'s has rows
\[
 y_i+y_{C i}+y_{C\sigma i}+y_{Q i}+y_{Q\sigma i}=0.              \tag{4}
\]
The eliminations preserve nullity. Henceforth assume full binary
rank, since positive nullity supplies the order-two quotient.

## The orbit tree and a common parity

First \(o(\Pi,C,B)=1\). Indeed a function \(f\) constant on joint
orbits satisfies \(f\sigma p=f\sigma,\ f h^{-1}\sigma=f h^{-1}\)
and \(f\sigma h^{-1}p=f\). In the two rows of (3) use coefficients
\[
 \alpha_i=f_{\sigma i}-f_{h^{-1}i},\qquad
 \beta_i=f_i-f_{\sigma i}.
\]
The coefficients on \(u_i,x_i\) are respectively
\(\alpha_i-\alpha_{\sigma^{-1}i}+\beta_i\) and
\(\alpha_i+\beta_{p^{-1}i}+\beta_{h^{-1}i}\), both zero. Over the
binary field full rank forces \(\alpha=\beta=0\), so \(f\) is
\(h\)-invariant and constant.

Put \(r=c(\Pi),\ u=o(\Pi,C),\ v=o(\Pi,B)\). The bipartite incidence
graph with these \(u+v\) orbits as vertices and one edge for each
\(\Pi\)-cycle is connected. Thus \(u+v\le r+1\). The permutation
Euler inequality gives
\[
 c(\Pi)+c(C)+c(\Pi C)\le m+2u,\qquad
 c(\Pi)+c(B)+c(\Pi B)\le m+2v.
\]
By (2) the sum of the left sides is \(2r+2m+2\). Both inequalities
are equalities and the incidence graph is a tree.

Give each edge of this tree the parity of its cycle length. At every
vertex the sum of incident parities vanishes since its orbit is a union
of even \(C\)-cycles or of even \(B\)-cycles. Removing leaves proves
that every \(\Pi\)-cycle has even length.

On \([m]\times\mathbb F_2\) lift \(\Pi,C\) by flipping the second
coordinate at each application. Even lengths double both cycle counts.
The product also doubles its cycle count since it preserves the second
coordinate. The lifted Euler inequality therefore forces at least
\(2u\) joint orbits. There are at most two above each base orbit, so
each base orbit has a coloring flipping under both permutations. Take
the color at each site from either one of the two lifted orbits. The
same proof applies to \(\Pi,B\). On a shared \(\Pi\)-cycle the two
colorings differ by a constant. Flipping entire orbit colorings as
needed along the tree gives a single \(\epsilon:[m]\to\mathbb F_2\)
flipping under \(\Pi,C,B\).

## Binary dependence and the character

Use weights
\[
 w_i=\epsilon_{\sigma^{-1}Q^{-1}i}+\epsilon_i,\qquad
 d_i=w_i+w_{\sigma^{-1}i}.
\]
Since \(B=\sigma^{-1}Q^{-1}\sigma Q\sigma\) flips the coloring,
\(\epsilon_{\sigma^{-1}Q^{-1}i}+
\epsilon_{\sigma^{-1}Q^{-1}\sigma^{-1}i}=1\). It follows that
\[
 d_i=1+\epsilon_i+\epsilon_{\sigma^{-1}i},\qquad
 d_{Q^{-1}i}+d_{C^{-1}i}=w_i .
\]
The second equality uses \(Q^{-1}=\Pi\sigma^{-1}C^{-1}\) and the
flips under \(\Pi,C\). The coefficient of \(y_i\) in the weighted
sum of (4) is \(w_i+d_{Q^{-1}i}+d_{C^{-1}i}=0\). Full rank implies
\(w=d=0\), so \(\sigma\) flips \(\epsilon\). Thus \(Q\) flips as well,
as do \(h=\sigma^{-1}Q\sigma,\ p=\sigma^{-1}C\sigma\). Since \(h\)
is the numerical successor, the coloring is ordinary parity up to
a global flip.

In the additive group \(\mathbb Z/5\) set \(x_i=(-1)^{i-1}\),
\(u_i=2x_i\), \(a_k=x_1\). The first equality of (3) reads
\(3x_i=-2x_i\), and the second reads \(2x_i-x_i-x_i=0\). This
character takes value 1 on \(x_1\), as required.

## Changing only the first sign

Replacing \(s_1\) by \(+k\) transposes outputs \(k,-k\) in both
permutations. This lowers \(c(PX)\) by one since the two outputs
were on different cycles. The change in \(c(PT)\) is \(+1\) precisely
when
\[
 h^{-1}\sigma^{-1}(1),\qquad h^{-1}\sigma^{-1}h p^{-1}(1)
\]
belong to one cycle of \(\Pi B\), by the two inserted sites in the
\(PT\) return. Otherwise it is \(-1\). Binary rank is unchanged. For
full rank, the Euler argument before imposing equality bounds the
negative-sign cycle sum by \(k+2\). Thus a positive-sign success
requires equality for (1) and this common-cycle test. Under the
even-cycle hypotheses, both permutations must still interchange
parities. Now \(a_k=x_1^{-1}\), so the last row of (3) changes by
replacing its terminal \(x_1\) by \(x_1^{-1}\). This breaks the
displayed order-five character.

The [verifier](verify_even_signed_actions.py) compares both signs to
the original permutations, tests the relation ranks and dependencies,
and evaluates the character on the original signed rows. It checks
arbitrary pairs with a fixed random seed, all even-cycle pairs through
\(m=6\), and all matching pairs at \(m=8\).
