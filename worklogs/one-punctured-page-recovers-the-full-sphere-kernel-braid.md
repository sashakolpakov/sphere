# One punctured page recovers the full braid in the sphere-cover kernel

The full stationary bridge-disk system in
[the degree-three point-push construction](free-point-push-words-in-a-degree-three-sphere-cover-kernel.md)
is unnecessary for the inverse. It can be replaced by:

* the actual braid axis and a regular tube about it;
* one meridional disk page, punctured by the closed braid;
* a rooted oriented fan on that page, fixing the based meridians;
* the oriented axis-meridian on the boundary of its tube, meeting the
  page boundary once.

The last curve fixes the temporal based path and removes a possible
central boundary-twist ambiguity. None of these marks is an interior
stationary bridge disk. A fixed initial/end chart carries the complete
marking with O(n) stock; in the balanced access mesh its one-time
refinement can instead be charged to the existing setup B_n.

## Exact nonabelian return from the cut exterior

Let B be an n-strand braid, and close it in the unknotted solid torus
complementary to the axis. Remove tubes of the closed braid and cut
its exterior along the punctured disk page F. The result X is a
product F times an interval. Its two boundary copies F_- and F_+
retain their literal identifications with the original marked page.
Let i_-,i_+ be the two inclusion isomorphisms on fundamental groups.

The oriented axis-meridian, cut at its one intersection with the
page boundary, is a specified path gamma in the outer boundary
annulus from the basepoint of F_- to that of F_+. Use gamma for the
basepoint change. The composition

\[
        (i_-)_*^{-1}\circ\operatorname{change}_{\gamma}\circ(i_+)_*
\]

is the Artin automorphism of B, or its inverse according to the fixed
side convention. The fan identifies its free basis. A homeomorphism
of the marked pair preserves these inclusion and basepoint maps,
so preserves this exact automorphism.

The Artin representation of the braid group in Aut(F_n) is faithful.
Thus the marked pair determines B itself, not only its permutation,
abelianization, conjugacy class, or a word modulo basis conjugations.
This uses the same inclusion-return idea as the homological inverse in
[the star-band page note](star-band-sphere-monodromies.md), but with
based fundamental groups and an explicit temporal peripheral path.
[Artin faithfulness, Corollary 1.8](https://dehornoy.lmno.cnrs.fr/Books/Ordering/Dhr.pdf#page=184).

If the chosen closure contains a fixed closing braid c, the recovered
braid is Wc in a fixed convention. Multiplying by the known c inverse
recovers W. For the one-moving-point source, the powers P_j^3 freely
generate, so every one of the g^r positive words is still distinguished.
No cyclic-word quotient is incurred.

## Geometric consequence and scope

In the degree-three sphere construction, keep only these marks
downstairs and pull them up with the common branched projection.
The total space remains S^3 by the existing local disk-lift proof.
The fixed-degree projection inverse and finite-palette mark encoding
still apply. It is therefore sufficient to mesh the actual closed
braid, axis, and this one marked page; all interior stationary bridge
disks and all intermediate time slices may be discarded.

More precisely, if the resulting marked target for g^r distinct
kernel words can be meshed in B_g+a_g r tetrahedra with
a_g=o(log g), the same superexponential sphere conclusion follows.
The relaxed retention requirement is proved here; the sublogarithmic
geometric cost is not.

The axis-meridian mark is material. Keeping only an unframed abstract
product or only the puncture set would not justify the exact based
return. Likewise an arbitrary tangle with the same endpoint matching
or linking matrix is not substituted for the required marked braid
exterior. The cut inclusions and the peripheral basepoint path are
the actual data used in the inverse.

## Independent audit

The words agent checked the based return independently. The two
boundary copies retain their identifications with the same marked
page, and the oriented material axis meridian gives the required
basepoint-change path in the outer annulus. Consequently the
construction retains the Artin action in `Aut(F_n)`, including the
central full-twist action, rather than only its outer class. The
faithful Artin action and removal of the fixed closing braid then
give the stated exact inverse. Keeping the fixed-degree branched
projection is a separate requirement, retained explicitly here.
The inverse alone supplies no improvement to the ambient mesh cost.
