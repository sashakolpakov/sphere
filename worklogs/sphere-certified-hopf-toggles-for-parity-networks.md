# Sphere-certified Hopf toggles for parity networks

There is a relative three-ball block which toggles all cross-pair linking
parities between two actual strand packets of sizes \(p,q\), at
\(O(p+q+1)\) tetrahedral cost. It preserves every data strand's endpoint
pairing. The outside data may be knotted or may identify several packet
strands as parts of the same component. Arbitrarily many supplied blocks
compose without a new spherehood test.

The operation is an XOR update on pairwise linking, unlike the
four-component splitting tests of the
[Brunnian cable box](linear-cables-for-brunnian-biclique-patterns.md).
This is a positive parity-realization primitive. It does not give a
subentropy construction of an arbitrary collection of overlapping packets.

## The local sphere certificate

Inside a three-ball put a genuine standard Hopf link \(X\cup Y\), with
linking number \(+1\), and use preferred-zero surgery on both components.
Its exterior in \(S^3\) is \(T^2\times I\). The zero longitudes at the two
ends correspond to the two primitive torus directions which meet once.
Filling them therefore gives the standard genus-one splitting of \(S^3\).

The ball outside the chosen support is unchanged. Its complement in the
surgered \(S^3\) is a ball, so the replacement is a ball relative to the
original boundary parametrization. This certificate uses the actual
Hopf-link geometry. A pair of arbitrary components with the same linking
matrix would not provide the same conclusion.

In particular, inserting this replacement into any existing sphere
preserves the sphere. Knotting and linking of the unsurgered data strands
do not enter that argument.

## Exact parity effect

Let \(K_1,\ldots,K_m\) be the closed data components after the outside
strands have been connected, and set
\[
 a_i=\operatorname{lk}(K_i,X),\qquad
 b_i=\operatorname{lk}(K_i,Y).
\]
The surgery matrix and its inverse are both
\[
                     Q=Q^{-1}=
                       \begin{pmatrix}0&1\\1&0\end{pmatrix}.
\]
The usual surgery linking calculation gives, for distinct \(i,j\),
\[
 \operatorname{lk}'(K_i,K_j)
     =\operatorname{lk}(K_i,K_j)-a_i b_j-b_i a_j.
\]
One derives this by correcting a Seifert surface by surfaces for the
two surgery components: their boundary multiplicities are solved by
\(Q^{-1}\), and their intersections with the other data component give
the displayed correction. For the general surgery formula see
[Dehornoy, §2.6](https://ems.press/content/serial-article-files/29852#page=10).
Over \(\mathbb F_2\), the update is simply
\[
                        \Lambda'=\Lambda+ab^{\mathsf T}
                                               +ba^{\mathsf T}.       \tag{1}
\]
The diagonal vanishes automatically. No basing, orientation, or full
free-group word is needed to read this update.

For disjoint packets \(A,B\), arrange each \(A\)-strand to pass once
through a small meridian disk of \(X\) and not \(Y\), and vice versa for
\(B\). Then (1) toggles exactly the complete bipartite graph \(A\times B\).
If outside closures put several visits on one component, the entries
of \(a,b\) are their passage counts modulo two. In particular repeated
visits can cancel; the formula does not assume one visit per component.

## An actual linear mesh with fixed control-torus charts

Start with one fixed finite template containing the Hopf controls and
two proper data arcs. The first is a meridian passage of \(X\), and the
second a meridian passage of \(Y\). Their remaining short approaches
lead to four disjoint boundary port disks. Such a template can be drawn
as the finite Hopf-chain diagram, with the two outer components opened
at the boundary.

Choose disjoint product tubes around the two data arcs, disjoint from
fixed tubular neighbourhoods of \(X,Y\). Replace the first tube by
\(D^2\times I\) with \(p\) interior marked sites in its disk factor, and
the second with \(q\) sites. Triangulate each disk with a constant outer
rim and linearly many interior simplices. Its product has linear size
and carries the parallel strands as actual edges. The lateral tube
charts remain fixed; only the two end port disks acquire their linear
subdivisions. Boundary collars extend these refinements at linear
cost, with the lane order explicitly retained.

The two control-torus boundaries remain the original constant-size
charts throughout. Their meridians and preferred zero longitudes are
already supplied in that fixed template. Fill each with one fixed
relative solid-torus mesh having the required zero slope. Thus the
surgered ball, all data arcs and all end ports cost \(O(p+q+1)\),
including the fillings. It is not necessary to draw \(pq\) separate
crossing gadgets.

The original and surgered templates have the identical outer boundary
and identical endpoint pairing. Consequently the marked component
identities follow the actual data strands through any later block;
no inverse matching has to be guessed.

## What an assembled parity network would prove

Suppose a sphere contains a supplied, meshed data-strand host of size
\(W\), with disjoint boxes exposing the actual packet visits required
by \(r\) of these blocks. Let \(I\) be the total number of visits.
Replacing the boxes gives an actual sphere of size
\[
                              O(W+I+r)
\]
and parity matrix
\[
       \Lambda_{\mathrm{out}}
          =\Lambda_{\mathrm{in}}
             +\sum_{\nu=1}^r
                 (a_\nu b_\nu^{\mathsf T}
                           +b_\nu a_\nu^{\mathsf T}).
\]
The outside can include arbitrary knotted data, so every stage has the
same relative-ball certificate. The cost is in geometric visits and
host cells, not in the number of toggled pairs.

A rich family of matrices realized by hosts with cost
\(o(\log(\#\text{distinct unlabelled output graphs}))\) would therefore
give the desired lower bound through the linking decoder. Matrix
factorization alone supplies neither such a host nor its relative port
maps. In particular, merely specifying many partially overlapping
subsets \(A_\nu,B_\nu\) does not price the paths that make those subsets
refer to the same data components in the different boxes.

## Independent check

Words independently checked (1) using the inverse hyperbolic surgery
matrix. The sphere certificate above is geometric and separate from
that matrix calculation. No superexponential family or sublogarithmic
addressing bound is asserted.
