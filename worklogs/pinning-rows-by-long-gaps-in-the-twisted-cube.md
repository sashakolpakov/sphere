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

## Unit gaps can exchange an entire pair of slots

Now allow gap lengths \(d_i\in\{1,2,3\}\), and keep \(t=zu\), \(p=uf\), \(\Phi(i)=t^2zi\). For every cut site set \(x_i=g_{zi}g_{tzi}\). The exact cube row gives \(g_i=x_i x_{ui}^{-1}\), since \(ti=zui\). Private-site letters are still one. On a cut site define \(G_i=x_{fi}x_{pi}^{-1}\), the expression for \(g_{fi}\). Substitution gives the complete table:
\[
\begin{array}{c|c|c}
\text{type at }i & \Phi(i) & \text{row}\\ \hline
 d_i=3 & fi &x_i=1\\
 d_i=2 & zpi &x_i=G_i\\
 d_i=1,\ d_{pi}>1 & z^2pi &x_i=G_i\\
 d_i=d_{pi}=1 & z p^2i &x_i=G_iG_{pi}.
\end{array}
\]
For the last two cases, \(zi=fi\) and \(tzi=zpi\). This last site is itself a cut exactly when \(d_{pi}=1\), in which case it is \(fpi\). The order of multiplication in the table follows directly.

If exactly two successive sites \(i,pi\) on a \(p\)-cycle are unit and the following gap \(d_{p^2i}\) exceeds one, then \(x_{pi}=G_{pi}\). Substituting in the preceding row gives **\(x_i=x_{fi}\)**. The two visible sites \(\Phi(i),\Phi(pi)\) are consecutive, the first and second steps along the same subdivided arrow at \(p^2i\). If the two sites form a saturated transposition \((i,j)\) instead, their exact rows are
\[
 x_i^2=x_{fi}x_j^{-1}x_{fj},\qquad x_j^2=x_{fj}x_i^{-1}x_{fi}.
\]

## A fixed square determines each homologically passing root with finite site colours

Fix the coefficients \(y,z\), mark the cut sites and fix a permutation \(d=p^2\) on them. Colour every cut site by its row type in the table, and mark every site in \(\Phi(C)\) by the type of its preimage (other sites are unoccupied). **If a second distinct ordinary root has these same data, the material group of the first maps onto \(\mathbb Z/2\).** In particular at most one root with these data can pass. Across colour records there are at most \(4^{|C|}5^m\) passing roots for the fixed square and coefficients.

Here is the comparison. Put \(H=\{i:d_i=2\}\cup\{i:d_i=1,d_{pi}>1\}\). For another candidate \(p'\) with the same records define \(r=p^{-1}p'\) and \(\sigma=\Phi_p^{-1}\Phi_{p'}\); the two injections have the same image. On \(C\setminus H\) the table determines the site from \(f,z,d\), so \(\sigma\) is the identity. On \(H\), the two site colours specify the same one or two steps of \(z\) for both readings. Cancelling these in \(\Phi_p(\sigma i)=\Phi_{p'}(i)\) gives \(\sigma i=r i\). In particular \(r\) preserves \(H\).

The common square gives \(p^{-1}rp=r^{-1}\). The common \(y\), restricted to the occupied slots, gives \(p'f^{-1}=\sigma^{-1}p f^{-1}\sigma\). Consequently
\[
 f^{-1}\sigma f=(p^{-1}\sigma p)r
       =r\big|_{C\setminus p^{-1}H},
\]
where a restricted permutation acts as the identity off its displayed invariant set. Write \(B=\operatorname{supp}(r)\). It is \(p\)-invariant, and taking supports gives
\[
               f^{-1}(B\cap H)=B\setminus p^{-1}H.              \tag{2}
\]
Assign \(x_i=\mathbf 1_{i\in B\cap H}\) in \(\mathbb F_2\). Long sites receive zero. For \(i\in H\), equation (2) gives \(x_{fi}=x_i+x_{pi}\). For \(d_i=d_{pi}=1\), one has \(x_i=0\); applying (2) at both \(i\) and \(pi\) gives \(x_{fi}+x_{fpi}=x_{pi}+x_{p^2i}\). These are exactly the abelian word rows. If \(B\cap H\) were empty, \(p\)-invariance and (2) would force \(B\) empty. Distinct roots therefore give a nonzero assignment. The argument permits disconnected charts and arbitrary cycle lengths of \(p^2\). It leaves open the number of different squares.
