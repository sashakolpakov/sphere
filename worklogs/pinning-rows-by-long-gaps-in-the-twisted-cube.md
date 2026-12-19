# Pinning rows by long gaps in the twisted cube

Use left permutations and the [twisted-cube criterion](four-active-sites-per-copy-in-the-flag-mother.md#a-twisted-cube-with-two-common-prefixes). Its equation is \(t^3=yt^2z\), and its stabilizer presentation has one letter per site and one row
\[
             g_i g_{ti}g_{t^2i}=g_{zi}g_{tzi}.
\]
Here is a construction in which increasing one gap length from two to three deletes a specified row and pins its variable. The prefix condition must be checked after the change.

Choose permutations \(f,p\) of a finite set \(C\) of cut sites. Set \(u=pf^{-1}\), fix \(S\subseteq C\), and put \(D=C\setminus S\). In each arrow \(i\to fi\) insert one private site for \(i\in S\) or two private sites for \(i\in D\). Let \(z\) run along these subdivided cycles. It acts on \(m=2|S|+3|D|\) sites. Extend \(u\) by the identity on private sites and take \(t=zu\). Define an injection from \(C\) by
\[
 \Phi(i)=\begin{cases} zp i,&i\in S,\\ fi,&i\in D.\end{cases}
\]
Set \(y=\Phi u\Phi^{-1}\) on the image and fix the other sites. Indeed \(\Phi(i)=t^2zi\): after an initial \(z\) step, a short gap reaches \(fi\) on the second step and then takes \(zu(fi)\). A long gap reaches \(fi\) on the third step. Thus \(y=(t^2 z)u(t^2z)^{-1}=t^3z^{-1}t^{-2}\).

**Exact material group.** It has the presentation
\[
  \left\langle (x_i)_{i\in C}\ \middle|\ x_j=1\ (j\in D),\quad
              x_i x_{p i}=x_{fi}\ (i\in S)\right\rangle .       \tag{1}
\]
At a private site \(v\) we have \(tv=zv\), so its row freely eliminates \(g_v\). For a cut site \(i\), \(ti,z i\) are private. The third letter on the left survives precisely when \(u i\) has a short gap, and then is \(g_{fui}\). The second on the right survives precisely when \(i\) has a short gap, and then is \(g_{fi}\). Put \(x_i=g_{fi}\) for a short gap and \(x_i=1\) for a long gap. The remaining rows are \(g_i=x_i x_{ui}^{-1}\). Eliminating every \(g_i\) gives (1). Both substitutions work in an arbitrary group.

**Compressed prefix test.** For each \(a\in C\) write down the following list in the order shown:
\[
    [\ f^{-1}a\ \text{if }f^{-1}a\in D,\quad
       p^{-1}a\ \text{if }p^{-1}a\in S\ ].
\]
Concatenate along each \(f\)-cycle, dropping empty lists. The resulting nonempty cyclic lists define a permutation \(\delta\) on \(C\). In fact the first entry is the name of the site at \(a\) in \(\Phi(C)\), and the second is the name of the following private site when occupied. Thus \(\Phi\delta\Phi^{-1}\) is the first return of \(z\) to \(\Phi(C)\). The restriction of \(y\) there is \(u\). Outside that set the \(y\)-cycles are singletons. Removing each such site on a represented \(z\)-cycle decreases by one both the number of sites and \(c(y)\), leaving the other cycle counts and connectivity unchanged. An unrepresented \(z\)-cycle is a separate planar component.

Consequently, in the transitive sector the exact tests are that each \(f\)-cycle gives a nonempty list, \(\langle u,\delta\rangle\) is transitive, and
\[
             c(u)+c(\delta)+c(u\delta^{-1})=|C|+2 .
\]
On several components the same plane equality applies to each orbit. Common clocks on those components can be concatenated, by the [common-clock theorem](a-full-clock-for-the-unrestricted-nine-comparison-count.md). Given a marked set of cut sites, the output recovers \(f\) from the first return of \(z\), the set \(S\) from gap lengths, and \(u\) from \(z^{-1}t\). Forgetting these marks costs at most \(2^m\) possibilities. The full twisted-cube transfer uses \(30m\) tetrahedra.

When all gaps are short, \(\delta=p^{-1}f p\); the old twisted-square equation is \(p^2=(p^2 f^{-1}p^{-1})p f\) and (1) is its full group. In a mixed system, rows on \(D\) are absent altogether. In particular a pin whose old row is a consequence of the retained rows can remove a generator, provided the compressed chart passes the prefix test. Taking all gaps long makes (1) trivial but also makes the registration visible in \(\Phi u\Phi^{-1}\). An unbounded logarithmic rate still requires many distinct registrations satisfying both tests. The [direct verifier](verify_twisted_cube_gaps.py) compares both presentations by explicit substitutions and checks the compressed rotations.
