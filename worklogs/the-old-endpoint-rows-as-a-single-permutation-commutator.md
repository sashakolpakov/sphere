# The remaining endpoint rows in the reflected mother action

In the [reflected two-half family](reflection-on-the-two-half-imprimitive-family.md), extend the registration \(g\) to \(\{0,\ldots,h\}\) by \(g(0)=0\). Set \(u=(0\,1\,\cdots\,h)\), \(Y_0=1\), and use rightmost-first function composition. The entire set of outstanding endpoint rows is precisely

\[
 W(K;Z),\qquad K=u g^{-1}u^{-1}g,\qquad Z_i=Y_{u^{-1}i}^{-1}Y_i .
\]

Here \(W\) reads one product of the listed words per permutation cycle. The formula applies to every \(g\), even before imposing the two reflection systems.

Indeed the original row permutation on block indices is \(i\mapsto f(i)+1\) modulo \(2h+1\), with \(f(i)=-g(i)\) and \(f(-j)=g^{-1}(j)\) on the positive and negative halves. Represent the original zero by \(-0\). Insert a dummy \(+0\), bearing the unit word, immediately after \(-g(h)\) on its step to \(-h\). On the two copies of the interval the permutation now alternates

\[
       +i\longmapsto -(u^{-1}g i)\longmapsto +(K i).
\]

The weights at \(+i,-j\) are respectively \(Y_i,Y_{g^{-1}j}^{-1}\). Each two-step word is \(Y_iY_{u^{-1}Ki}^{-1}\). Shifting the cyclic starting point by one factor gives the asserted rows. In particular, when \(g\) permutes equal-length numerical intervals with zero shift, every interior index \(i\) of such an interval satisfies \(K i=i\). Already the endpoint returns force \(Y_{i-1}=Y_i\) throughout each interval. An arbitrary permutation of \(b\) such intervals leaves \(b!\) recoverable inputs with only \(b\) transitions between distinct first-half names to address, spaced by the interval length.

## The factorial budget for arbitrary square roots

This estimate does not assume that the square has interval or noncrossing cycles. For \(t=(1\,\cdots\,h)\), set
\[
        2\delta=h+1-c(g^2)-c(tg^2),\qquad e=\#\{\text{even cycles of }g\}.
\]
Before the commutator rows the group in the reflected construction is free of rank \(\rho=2\delta+e\). For fixed \((\delta,e)\), the number of registrations is at most
\[
                             C^h (2\delta)!\,e! .
\]
In particular at most \(C_1^h r!\) inputs at size \(h\) have \(\rho\le r\). Thus even counting all square shapes gives only exponentially many inputs at \(r=O(h/\log(h+1))\). A larger stock must use the commutator rows or another word system to reduce an initially larger rank.

Indeed the pair \(((g^2)^{-1},g^2t)\) has full product \(t\), and defines a one-face rotation map of genus \(\delta\). Mark a spanning tree. Its plane order, the locations in its corners of the remaining \(4\delta\) loose ends, its root and the vertex colours have at most exponentially many descriptions in \(h\). The other \(2\delta\) edges are specified by at most \((4\delta-1)!!\le 2^{2\delta}(2\delta)!\) pairings. The fixed full face determines all sheet numbers once an origin has been chosen. This gives the inventory of possible squares. [Full-cycle rotation-map encoding](five-block-imprimitive-lifts-of-the-four-positive-cycle-systems.md#how-far-apart-the-fixed-pages-must-be)

On a fixed square select the \(2e\) constituent cycles that are paired by the root. There are at most \(2^h\) selections and \((2e-1)!!\le 2^e e!\) pairings. For two matched cycles of common length \(a\), the image of one chosen point has \(a\) possible phases. Commutation with the square determines its action on the first cycle, and the square equation determines its action on the other. All phase factors together are at most \(2^h\). Each unpaired cycle must have odd length and has exactly one root on its own support. Multiplication proves the estimate, with \((-1)!!=1\) in the empty cases. Sum over the at most \((h+1)^2\) parameter pairs and use \((2\delta)!\,e!\le \rho!\) to get the rank bound.

## Exact count on the paired square roots

Let \(h=2s\ell\), with \(\ell\ge2\). Take \(g^2\) to be the product of reverse numerical cycles on \(2s\) consecutive intervals of length \(\ell\). Pair all these intervals, and on each pair choose any of the \(\ell\) interleavings into one even \(g\)-cycle. Exactly

\[
        \binom{2s}{s}\quad\text{of the}\quad (2s-1)!!\,\ell^s
\]

registrations have trivial filled stabilizer. Every other registration in this stock has infinite abelianization.

The two reflection systems leave one free generator per pair. The \(Y_i\)'s are constant on each interval, and inverse on its partner. Regard 0 as its own interval. Write \(b\) for the product of forward cycles inside the intervals and \(D\) for the full cycle of their starts in numerical order. Then \(u=Db\) and \(g\) commutes with \(b=g^{-2}\). Consequently \(K=D(g^{-1}Dg)^{-1}\). All nontrivial weights \(Z_i\) are at numerical starts. On restricting the rows to these starts, \(K\) becomes \(DE^{-1}\), where \(E\) visits, in order of their images, those starts that \(g\) sends to starts. Indeed each excursion off the numerical starts uses only \((g^{-1}Dg)^{-1}\) until it returns. The common start 0 guarantees that no whole cycle of this latter permutation is lost.

Call the set of common starts \(A\). Every paired set of intervals contributes at most one member of \(A\), since the two shifts of its starts add to \(-1\bmod\ell\). If \(a=|A|\), then \(a-1\) different free generators are visible there, since \(0\in A\). Write \(P\) for the numerical cycle on \(A\). On leaving \(E^{-1}(i)\) for \(i\in A\), the numerical run of weights telescopes to \(Y_{E^{-1}(i)}^{-1}Y_{P E^{-1}(i)}\). With \(x_j=Y_j^{-1}Y_{Pj}\), the surviving rows are \(W(E^{-1}P;x)\). Expressing the \(a-1\) visible generators by these \(a\) differences imposes just \(W(P;x)\), since \(Y_0=1\). The other \(s-a+1\) generators are free factors.

In the two visible word families the joint cycle incidence graph is connected, since \(P\) is full. Their signed abelianized relation matrix is its incidence matrix. The abelianization of the visible group thus has rank \(a-c(E^{-1}P)\), and the abelianization of the entire group has rank \(s+1-c(E^{-1}P)\). More precisely the two-word-family presentation is the [one-vertex surface presentation](positive-cycle-presentations-on-tree-shore-maps.md#two-closed-surfaces-in-the-presentation) of genus \((a-c(E^{-1}P))/2\), since \(P^{-1}E^{-1}P\) is full.

Finiteness therefore requires every pair to supply one aligned start and \(E=P\). These conditions suffice, since \(W(E^{-1}P;x)\) then consists entirely of singletons. Choose the \(s\) intervals supplying aligned starts. The fixed origin 0 and \(E=P\) require \(g\) to carry their starts to the remaining \(s\) starts in increasing order. This determines their partners. The aligned directions have zero shift and the opposite directions have shift \(-1\), giving exactly one registration per choice of the \(s\) intervals.

## A square consisting entirely of fixed points

For \(g^2=1\) there is a separate criterion. The reflection relations give one independent generator per transposition of \(g\), with opposite signs at its two ends and the unit at fixed points. Put the two matchings \(g\) and \(ugu^{-1}\) on \(\{0,\ldots,h\}\), omitting their fixed points. On any joint component the sum of all \(Z_i\) in abelianization is zero. The positive terms cancel in pairs under \(g\), and the negative terms cancel under \(ugu^{-1}\). The product of the two matchings, which is \(K\), has one cycle on an alternating path (including an isolated point) and two on an alternating circuit (including a doubled edge). Therefore each path supplies zero new rank and each circuit supplies at most one. To kill as many generators as there are \(g\)-edges requires a separate circuit per edge. Every edge must then be doubled. The second matching has the same number of edges, so \(ugu^{-1}=g\). Commuting with the full cycle while fixing 0 forces \(g=1\). Conversely this registration has all its generators killed. Thus the identity is the only finite case on this entire involution stock for the specified reflection.
