# How many independent words a full-cycle Schreier construction needs

Let \(F=\langle a_1,\ldots,a_r\rangle\) be free, acting on \(n\) sheets with each named move an \(n\)-cycle. Write \(H\) for a point stabilizer. In \(H\) kill the based first returns of the named moves and of a list \(w_1,\ldots,w_s\) of words in them. Denote this quotient by \(Q\). A based return of \(w\) is the conjugate of \(w^j\) transported to the base sheet, with \(j\) the cycle length at the chosen sheet.

If \(s\le r-1\), the trivial quotient is possible only for a regular cyclic action. For fixed words and fixed numerical first clock there is at most one successful tuple of moves. More generally every finite \(Q\) of order \(t\) yields a cyclic quotient of the sheet action with blocks of size at most \(t/n^{r-s-1}\). These conclusions concern the standard based Schreier labels.

## Proof

Use the ambient finite abelian group
\[
 A=(\mathbb Z/n)^r\big/\langle {\rm exp}(w_i):1\le i\le s\rangle ,
\]
where \({\rm exp}\) lists exponent sums. Every named \(n\)th power and every \(w_i\) vanish there. Consequently the image \(B\) of \(H\) in \(A\) is a quotient of \(Q\). The preimage of \(B\) in \(F\) contains \(H\), so the regular action on \(A/B\) is a quotient of the sheet action. Each named move acts transitively because it does so upstairs. Thus \(A/B\) is cyclic of order \(d\mid n\). If \(Q\) is finite, then
\[
           d=|A|/|B|\ \ge\ |A|/t\ \ge\ n^{r-s}/t .
\]
The last inequality holds because each exponent-sum vector has order at most \(n\). There are \(n/d\) sheets per block. The estimate using \(|A|\) also applies to longer word lists.

When \(Q=1\) and \(s\le r-1\), we must have \(d=|A|=n\), so the quotient map of actions is an isomorphism. Every named generator has order \(n\) in \(A\). Its power of the first generator there specifies its unique action on the numbered clock. Indeed success in this range holds exactly when
\[
       \Gamma=F/\langle\!\langle a_1^n,\ldots,a_r^n,w_1,\ldots,w_s\rangle\!\rangle_F
\]
is cyclic of order \(n\) and each named generator generates it. In the regular action on \(A\) all \(w_i\) act identically. Their conjugates at all coset representatives are then based returns in \(H\). For \(a_j^n\) one based return suffices since its conjugates by powers of \(a_j\) coincide and \(a_j\) visits every sheet. Thus \(Q\) is the kernel of \(\Gamma\to A\) in that action. Conversely the regular action of the stated cyclic \(\Gamma\) has trivial \(Q\).

## Counting finite quotients

Normalize \(a_1\) to the numerical clock. Its cyclic quotient of size \(d\) has the congruence classes modulo \(d\) as its blocks. Each other named move shifts blocks by one chosen amount; within the \(d\) matched block pairs there are at most \(((n/d)!)^d\) choices for its bijections. For fixed \(r\), if \(|A|\ge n\) and \(|Q|=t\), the number of numbered tuples is at most
\[
       \sum_{\substack{d\mid n\\n/d\le t}}
          \left(d\,((n/d)!)^d\right)^{r-1}
           \ \le\ n^r\exp\!\big((r-1)n\log(\min(n,t))\big).
\]
An origin for a conjugating registration of a full cycle costs at most another factor \(n\) per move. For a fixed template of input size at least \(cn\), passing to an ordinary \(t\)-sheeted cover costs at least \(cnt\) tetrahedra. The displayed inventory, including exponential-in-input-size markings, is exponential in that cover size since \(\log(t)/t\) is bounded. This also applies across a collection of templates with exponential inventory in their size.

In the two-clock braid example the additional word, after inverting one generator, imposes \(xyx=yxy\). For every \(n\ge2\), \(\Gamma\) has a noncyclic image. Over \(\mathbb Z/n\) take \(x=\left(\begin{smallmatrix}1&1\\0&1\end{smallmatrix}\right)\) and \(y=\left(\begin{smallmatrix}1&0\\-1&1\end{smallmatrix}\right)\). Both have \(n\)th power one, their alternating length-three products coincide, and their length-two products differ on the diagonal. Thus none of these single-word registrations at \(n\ge2\) has trivial \(Q\). More generally a two-clock construction at prime \(n\) with the standard weights needs exponent-sum vectors spanning \(\mathbb F_n^2\) for any noncyclic successful action. Determining the successful fraction for two independent words is a separate problem.

## Two words with one occurrence of the same move

For two full cycles \(a,b\), suppose each of two additional words has one occurrence of \(b\) or \(b^{-1}\). By cyclically reordering or inverting each word, take them as \(a^u b,a^v b\). There is an exact forest test, uniform even in the exponents. Write \(X=a^u b,\ Y=a^v b\) on the sheets. Triviality holds if and only if the bipartite incidence graph of the cycles of \(X\) and \(Y\), with edge \(i\) between its two cycles, is a forest. Every other case has infinite abelianization.

Contract all but one edge of the \(a\)-cycle in the Schreier graph and kill the remaining \(a^n\) loop. Give the outgoing \(b\)-edge at \(i\) the independent name \(z_i\). The \(b^n\) return gives \(W(b;z)\). Reading a \(b\)-step followed by \(u\) or \(v\) steps of \(a\) gives \(W(X;z),W(Y;z)\). In abelianization the full \(b\)-cycle row is already the sum of all the \(X\)-rows. With one family negated, the other rows form the incidence matrix of the displayed bipartite graph. The abelian rank is its cycle rank. On a forest a leaf row kills its unique remaining generator. Pruning kills all of them in the group.

Each tree component has a single cycle of \(YX^{-1}=a^{v-u}\). Composing the inverse rotation at its \(X\)-vertices with the forward rotation at its \(Y\)-vertices follows its contour, which is one cycle on its edge labels. Thus the component supports are prescribed. On a component of size \(j\), the fixed face order admits at most \(\operatorname{Cat}_j\) choices of \(X\) by the full-cycle noncrossing criterion. The product over components is at most \(4^n\). Once \(X\) is known it determines \(b\), and one may discard the candidates for which \(b\) is not full. This bound allows exponents varying with \(n\), as long as they are specified at each size. By symmetry it applies if each word uses \(a\) once instead.
