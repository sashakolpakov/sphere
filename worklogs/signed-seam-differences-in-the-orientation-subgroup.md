# Signed seam differences in the orientation subgroup

Let \(W\) be a compact connected nonorientable three-manifold with connected boundary. As in the [boundary image criterion](boundary-subgroup-images-and-simultaneous-sphere-fillings.md), leave \(k>0\) disjoint one-sided seam bands, with complementary surface \(F\). Let \(P=\pi_1W\), \(P^+=\ker(w_1:P\to C_2)\), and \(J=\operatorname{im}(\pi_1 F\to P)\). Suppose \(F\) is orientable. Choose one basepoint, one lift of it, and access paths **in \(F\)** to the seam cuffs. Each cuff represents \(b_i^2\) up to inversion, with \(b_i\) the corresponding based odd core. Choose the paths as a surface basing, so that the cuff loops and \(2g(F)\) handle loops generate \(\pi_1 F\).

Let \(Y_\epsilon\) use the two canonical short fillings on the one-sided cusps. Orient each chosen filling slope to cross \(F\) in the same positive direction. Its projection to the half is then \(c_i=b_i^{\epsilon_i}\), with the two choices labelled locally by \(\epsilon_i=\pm1\). Set \(a=c_1\). If \(U\subset P^+\) consists of the images of the \(2g(F)\) based handle loops, the exact presentation is

\[
 \pi_1Y_\epsilon =
 P^+ \big/
 \left\langle\!\left\langle
 c_i a^{-1}\ (2\le i\le k),\
 u a u^{-1}a^{-1}\ (u\in U)
 \right\rangle\!\right\rangle_{P^+}.
\]

In particular **a planar \(F\) leaves only \(k-1\) signed differences**, regardless of the index of \(J\). The resulting group is taken in the orientation subgroup. The \(c_i\) themselves are odd and need not define elements of that subgroup. The group is trivial exactly when the filled closed orientable manifold is a sphere.

## Where the relations come from

Folding the ordinary orientation cover over \(F\) joins two copies of \(F\). The graph-of-spaces presentation of the partial mirror has vertex group \(P^+\) and a stable letter \(t\), the first chosen positive crossing. It projects to \(a\). Conjugation by \(t\) identifies the two inclusions of \(\pi_1 F\), with relations \(tut^{-1}=aua^{-1}\) for \(u\in J\). Indeed the lifted copy on the far side is based back at the first lift using the path over \(a\). The first inclusion need not be injective on \(\pi_1 F\). Both inclusions have the same kernel, since projection to \(P\) identifies them up to this conjugation and \(P^+\hookrightarrow P\).

On each one-sided cusp the two positive crossings run from the same starting sheet to the same far sheet, projecting once in opposite directions around the Möbius core. The based \(i\)-th crossing followed by the reverse of the first crossing thus gives the loop \(c_i a^{-1}\) in the orientation cover. The access paths on either side agree on folding. The slope words are \((c_i a^{-1})t\). Filling the first kills \(t\); the others impose the signed differences.

For the cuff equalizers write \(q_i=c_i a^{-1}\) and \(r_i=a q_i a^{-1}\), both even. In \(P^+\),

\[
 c_i^2 (a c_i^2 a^{-1})^{-1}
      = [q_i,r_i a^2],\qquad [s,t]=sts^{-1}t^{-1}.
\]

Each cuff equalizer therefore follows from \(q_i=1\) in \(P^+\). This also treats the inverse cuff and the reference cusp \(q_1=1\). The remaining handle-loop equalizers give the formula. Arbitrarily conjugating individual seam words in \(P\) can change this presentation. A geometric change of access paths keeps the associated surface equalizers as well.

After any specified ordinary seam compressions and transverse restorations, the test applies to the resulting half when it satisfies the boundary hypotheses. Proof words used in the quotient add no tetrahedra. For a degree-\(d\) handlebody cover with total material seam length \(s\), the existing marked inverse still costs \(O(d+s)\). [Compression and cover inverse](cyclic-seam-presentations-give-linear-sphere-hosts.md)

## Two full crosscap systems

Take \(W=N\times I\), where \(N\) is the nonorientable genus-\(r\) surface with one boundary circle. Use a full system of \(r\) crosscap cores on each page. The complement on either page is planar with \(r+1\) cuffs, and the outer annulus joins the two pages into a single planar \(F\) with \(2r\) cuffs. Read an upper core basis \(x_i\) and the lower based words through the common outer collar.

Here is a direct free-word evaluation. After specifying upper signs, rename their signed words \(y_i=x_i^{s_i}\) with \(s_i=\pm1\). Killing the upper differences \(y_i y_1^{-1}\) in \(P^+\) leaves \(F_r\) on \(z_i=y_1y_i\), including \(z_1=y_1^2\). This follows by taking \(1,y_1\) as coset representatives. Read a word from either of two sheet states. Each \(y_i\) changes state, writing \(1\) from the plus state and \(z_i\) from the minus state. Its inverse changes state, writing \(z_i^{-1}\) from plus and \(1\) from minus. The product written by an odd word \(b\) starting on plus is the remaining relator for the choice \(b y_1^{-1}\). For the choice \(b^{-1} y_1^{-1}\) use the inverse of the product for \(b\) starting on minus. These are noncommuting words.

For example, take a once-punctured Klein bottle with crosscap generators \(x,y\), and let \(c=xy\). The two-sided circle \(c\) meets each crosscap generator once. Cutting along it gives a pair of pants. A choice of twist direction fixes \(c\) and sends \(x\) to \(xc\), hence \(y=x^{-1}c\) to \(c^{-1}y\). Use lower cores \(xc^n,c^{-n}y\) for any \(n\in\mathbb Z\). Orient the named generators \(x,y\) identically on both pages before selecting signs.

* With upper signs \(+,+\) and opposite lower signs, the remaining relations are \(z_x z_y^n\) and \(z_x^{-n}z_y\). They give the cyclic group of order \(n^2+1\).
* With upper signs \(+,-\) and opposite lower signs, the plus lift of \(xy\) writes \(1\). The two lower relations kill \(z_x,z_y\) separately. Every \(n\) gives a sphere.

Thus even for the same material twists the signs can change the topology by an unbounded amount. The [two-sheet verifier](verify_planar_mirror_seam_words.py) retains ambient presentation relators, rewrites in the actual index-two subgroup and checks the cuff identity and signed families. Its geometric inputs are supplied. It recognizes triviality in the regressions by explicit free-word eliminations.

The [graph construction using two crosscap systems](graphs-in-the-homology-of-two-crosscap-systems.md) uses the second sign choice in arbitrary rank and counts the underlying input types.
