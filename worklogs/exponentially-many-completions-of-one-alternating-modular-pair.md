# Exponentially many completions of one alternating modular pair

For every sufficiently large \(N\), fix one pair \((b,t)\) on \(12N\) sites generating \(A_{12N}\). The pair can be chosen so that **at least \(2^{N/6-O(1)}\) different involutions \(h\)** complete it to passing actions of the flag mother. All these actions have free restrictions to both finite factors, and are inequivalent under simultaneous conjugacy. Here \(a=hb^{-1}\) and \(p=b^{-1}t\). The construction keeps the actual labelled permutations \(b,t\) fixed at each size.

## Two choices on twelve sites

Use \((A,B,C)=(a,h,at)\). Start with
\[
\begin{split}
 b&=(0\ 8\ 1)(2\ 6\ 9)(3\ 5\ 11)(4\ 7\ 10),\\
 t&=(0\ 8)(1\ 6)(2\ 7)(3\ 11)(4\ 9)(5\ 10).
\end{split}
\]
The two choices of \(a\) are
\[
\begin{split}
 a_0&=(0\ 7\ 3)(1\ 9\ 10)(2\ 8\ 11)(4\ 6\ 5),\\
 a_1&=(0\ 9\ 3)(1\ 10\ 2)(4\ 8\ 11)(5\ 6\ 7).
\end{split}
\]
These are the two [one-tetrahedron completions](the-first-nontrivial-block-period-in-the-flag-mother.md). Each has two paired \(A\)-triples, called its two physical faces. In either choice 0 and 1 belong to distinct faces. Both systems have one \(A,B\) orbit, and the based graph of paired triples has two loop letters. Of the two opposite pairs of \(p=BC\) words, one is a single letter and the other has exponent \(\pm1\) in the remaining letter. Killing the singleton first gives the trivial group. The displayed tables give widths one and five, each twice. The verifier derives the native words directly.

## A sixty-site connector with two ports

On the even permutations \(g\) of \(\{0,1,2,3,4\}\) let \(s_j=(j\ j+1)\). Use right multiplication by the inverses of \(s_0s_1,s_0s_2,s_0s_3\) for \(A,B,C\), respectively, so products of the resulting permutations act rightmost first. This is the regular \(A_5\) action. The \(A,B\) orbits are indexed by \(g(4)\); the \(b,t\) orbits by \(g(0)\). Each of the latter five orbits is a regular twelve-site tetrahedral modular action. A physical face has the two \(A\)-triples with a common set \(\{g(0),g(1),g(2)\}\) and the two orders of its complementary pair. Select the two physical faces 012 and 034. At each choose a root \(w\) for which the site \(A^{-1}w\) belongs to the modular orbit numbered 0.

To attach this port at site \(i\) of a host face, let \(u=A^ji\), \(v=A^{-j}w\) for \(j=0,1,2\). Make the three pair replacements
\[
                 (u,Cu),(v,Cv)\quad\longmapsto\quad (u,v),(Cu,Cv).
\]
The two raw triples stay paired in reversed order, so the finite factors continue to act freely. On the modular pair this cuts the host \(t\)-pair at \(u,tu\) and the connector \(t\)-pair at \(A^{-1}v,Cv\), joining the first listed endpoints to each other and the second listed endpoints to each other. In particular the \(j=0\) connection always uses the host endpoint \(i\) and the connector modular orbit numbered 0.

## The common modular pair

Put \(k+2\) twelve-site hosts in a line. Fix choice zero at both ends and choose either of the two tables independently at every internal host. Between each consecutive pair put one connector; attach its 012 port at site 1 of the left host and its 034 port at site 0 of the right host. All attachments use distinct physical faces. The size is \(12(6k+7)\).

Inside a connector the modular orbit numbered 0 joins the designated \(t\)-edge at one host to the designated \(t\)-edge at the next. This twelve-site component has two distinct \(t\)-pairs opened. It stays connected: on contracting its \(b\)-triples the original graph is \(K_4\), which remains connected upon deletion of any two edges. Both marked host edges and their near endpoints are prescribed sites for all bit choices.

The other four modular orbits have one opened \(t\)-pair apiece. As directed modular graphs with ordered ends they are all identical, even after reversing either pair of ends. Indeed on the closed orbit the modular action is regular, and an equivariant renaming can take any one site to any prescribed site, carrying its \(t\)-mate along with it. Cutting that pair gives the required rooted renaming.

It follows that every input choice gives exactly the same modular pair in a common naming. Keep the original host names and the sites of the two-port modular component numbered 0. At each internal host both physical faces are used. Its two designated \(t\)-edges stay the same for both choices of \(a\), going to the prescribed neighbouring two-port components. Every one of its other four original \(t\)-edges gets precisely one identical two-terminal component, which can be named by the old edge and an endpoint chosen in the fixed original coordinates. This description does not require knowing which two of these edges belonged to each old physical face. The end hosts have fixed tables. Connectivity of the two-terminal components preserves connectivity within each old modular orbit, and the two-port components join consecutive ones. Thus the common pair is transitive. The \(k\) bits are still read from \(h=ab\) on the old named host sites.

## The complete group after joining

In the regular connector the graph of \(A,B\) orbits and paired \(A\)-triples is \(K_5\); a physical face gives the edge joining its two complementary indices. A \(p\)-cycle traces a triangle of this graph on the complement of the first two values of a flag, since \(p\) cyclically permutes the last three positions. Both orientations give the paired returns. The opened graph deletes its two disjoint edges 34 and 12. No triangle contains both. The twelve \(p\)-circuits through these ports all meet exactly one exposed site. The four triangle words surviving internally are the triangles \(0ij\) for \(i\in\{1,2\},j\in\{3,4\}\). Pin the star at 0. Each surviving word now kills one distinct nontree edge; this eliminates every internal connector letter.

After those eliminations the remaining graph has one vertex per old host and one per connector. Each attachment between them has two parallel connecting edges in place of its old host loop. Pin one edge of every parallel pair: these choices form a tree because the hosts and connectors alternate in a line. Each cut host loop has now been replaced by precisely one unpinned letter. Each of its two directions reads the old letter with the corresponding orientation. Indeed a \(p\)-return entering the connector at \(v\) continues on the original circuit at \(BCv\); since that circuit meets no second exposed site it exits across \(Cv\) through the other connection and continues at the site \(BCu\) it would have visited in the old host. All intervening internal letters have been eliminated. Unused host loops are unchanged. Hence the remaining presentation is the free product of the original host presentations. Every bit choice passes the full normal-generation test. Every visit to an opened site adds three to its old return length, so all widths are at most \(4\cdot5=20\).

## Alternating image at every large size

The unused face of the left end host, with its fixed table, is a common rooted port. Use the [width-47 alternating marker](full-alternating-image-already-in-the-modular-subgroup.md) there. It takes six basic five-tetrahedron tables. For exact sizes write
\[
                   N=6k+7+5s,\qquad 6\le s\le11 .
\]
There is such an integer \(k=N/6-O(1)\) at every sufficiently large \(N\). If \(s>6\), first insert \(s-6\) basic tables successively, each time at site 1 of the newest table after the first. Place the width-47 piece at site 1 of the last one. The [nested-table width calculation](alternating-image-at-every-sufficiently-large-degree.md) shows that only the first insertion touches old host widths, increasing them by at most eight. All widths introduced by the intermediate tables are at most seventeen; the two final width-47 circuits remain isolated. The same permutations are used in the common modular naming for every choice of bits. The modular pair now generates \(A_{12N}\). Its centralizer on the sites is trivial, so the \(2^k\) distinct named completions are also distinct up to simultaneous conjugacy. Forgetting orientation costs at most two.

[Direct checks of the two presentations, the open connector and the common rooted modular pair](verify_same_alternating_modular_pair.py)
