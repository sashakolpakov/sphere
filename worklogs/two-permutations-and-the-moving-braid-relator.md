# Two arbitrary permutations and the moving braid relator

Let \(x,y\) be any two transitive permutation generators on \(d\) sheets. In the free group \(F(x,y)\) form the word
\[
                 r=xyx(yxy)^{-1}.
\]
There is a fixed linear-degree imprimitive construction whose native group is exactly the point stabilizer modulo the transported first returns of \(x,y,r\). The permutation of \(r\) is allowed to move sheets. Thus one can look for a superexponential inventory directly among pairs of permutations, using the braid word to impose relations on their coset graph. Simultaneous conjugation is the natural input equivalence.

## The private fixed sites

In the [exact four-word test](exact-four-word-stabilizer-test-for-two-independent-monogon-jumps.md) double the sheet set. On the first copy take \(A=x^{-1}, B=y\); on the second copy let both act trivially. Let \(n\) exchange corresponding sheets of the two copies. Transitivity follows from transitivity on the first copy. Fill the singleton returns on the second copy and contract each matching edge of \(n\). The four-word presentation is now on the original Schreier graph. With \(U=B^{-1}A^{-1}B, V=A^{-1}BA\), the returns of \([UnV,n]\) beginning on the first copy reduce to those of \(UV^{-1}\). Indeed, the first \(U\) acts on the original copy, the following \(V\) on the trivial copy, and the inverse half contributes only \(V^{-1}\) on the original copy. Starting on the other copy gives the inverse comparison up to cyclic rotation. In \(x,y\), the word \(UV^{-1}\) is conjugate by \(y\) to \(xyx(yxy)^{-1}\). Nothing else remains. Conversely choosing the original sheet copy and restricting its two named arrows recovers \(x,y\); there are at most two choices of shores if both arrows there are nontrivial somewhere, and the point-to-fixed-seed bound of the four-word construction applies in every degree. More directly the sites moved by either arrow identify the original member of every swap pair that has such a site; transitivity on the original copy propagates its identification for \(d>1\).

## A triangular group when the comparison map is planar

Use path products from left to right and set \(h=xy\), \(x'=hxh^{-1}\), so \(r=x'y^{-1}\). Write \(c\) for the cycle count. Suppose \(\langle x',y\rangle\) is transitive. The first returns of \(x,y\) leave the fundamental group of the bipartite incidence graph of their cycles, with rank \(d+1-c(x)-c(y)\). The last family supplies at most \(c(r)\) relations. Consequently finite residual requires \(c(x')+c(y)+c(r)\ge d+1\). The left side minus \(d\) is the Euler characteristic of the connected orientable rotation map with permutations \(x',y^{-1}\); it is even and at most two. Thus the comparison map must be planar.

In the planar case the complete residual has the balanced triangular presentation
\[
                  \langle e_i\ (1\le i\le d)\mid
                   e_i e_{ix}^{-1} e_{ixy}=1\ (1\le i\le d)\rangle .
\]
To see this, orient the old incidence edge \(e_i\) from the \(y\)-cycle at \(i\) to its \(x\)-cycle. The incidence graph for \(x',y\) has the same vertex sets after naming the \(x'\)-cycle at \(i\) by the \(x\)-cycle at \(ih\). Its edge at \(i\) maps to the path \(e_i e_{ix}^{-1}e_{ixy}\) in the old graph. It makes precisely the two turns of \(h\) between those endpoints. A move in the new \(x'\)-star is the conjugated old \(x\)-move, and a turn in a \(y\)-star agrees on both graphs. The boundaries of the comparison faces therefore give in the old graph the transported \(r\)-returns. On a connected planar map the boundaries normally generate its graph group. Use the images of a spanning tree of the new graph to choose paths to the old basepoint. The tree paths and all remaining edge loops of the new graph are then set to the identity. This leaves exactly the displayed rows in the old edge variables. In particular abelianization on such a chart is the cokernel of an integer matrix with one positive and one negative neighbour besides the diagonal term, with repeated entries added.

The [verifier](verify_braid_word_prism_transfer.py) compares 594 transitive two-generator inputs against the four-word stabilizer, including 215 whose groups simplify to the trivial group. It independently checks the triangular group in all 307 tested connected planar comparisons. These counts include labelled inputs and do not estimate the growth rate.
