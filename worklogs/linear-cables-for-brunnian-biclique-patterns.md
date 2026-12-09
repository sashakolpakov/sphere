# Linear cable boxes for complete bipartite Brunnian patterns

A single material Brunnian box can realize p*q four-component tests with
O(p+q) tetrahedra. More generally, a paid zero-framed cable replacement
produces false-twin blow-ups of any existing split-pattern graph at
additive cost per new component. This avoids embedding every edge of a
dense blow-up graph separately. It does not yet supply a rich sparse
family with subentropy total cost.

## 1. The actual relative box

Take the fixed four-strand product-ball template from
[the Brunnian split-pattern construction](sphere-dual-graphs-as-four-component-brunnian-splitting-patterns.md).
Its stationary strands are U,V,P. The moving strand K follows

    [u,[v,p_0]],          [a,b]=aba^{-1}b^{-1}.

Here p_0 is the meridian of P; the integers p,q below are packet sizes.

Choose disjoint small product tube neighbourhoods of the stationary U
and V strands. The moving strand and the other stationary strand avoid
these tubes. Replace U by p straight parallel strands U_1,...,U_p inside
its tube and replace V by q strands V_1,...,V_q inside the other tube.
Keep K and P exactly where they were.

The two tube rims and lateral charts are unchanged. A disk with p interior
marked sites has a triangulation with O(p+1) triangles and the same
constant-size outer rim. Its product with the tube interval carries all
p strands as edges and costs O(p+1) tetrahedra. The other tube has the
analogous O(q+1) chart. Their end disks are the actual new port charts of
the box. No ordering or matching of separately supplied banks is assumed.
The entire relative ball therefore has O(p+q+1) tetrahedra.

A positive meridian of the old U tube is now, with the fixed access
convention, the product u_1...u_p; the V tube meridian is v_1...v_q.
The exact moving word is consequently

    [u_1...u_p,[v_1...v_q,p_0]].                        (1)

If only K,P,U_i,V_j are retained, (1) is [u_i,[v_j,p_0]]. If a retained
four-element set does not contain one component from each of these four
roles, its moving word is trivial; without K all strands were vertical
already. A null homotopy of the projected based loop gives an isotopy of
its time-monotone graph relative to the ends. Thus all sublinks on at most
three components, and all other four-component tests, return to their
initial trivial tangles.

Close the strands using their original mutually disjoint disk closures,
with parallel copies for each new packet. The only nonsplit four-component
sublinks are

    {K,P,U_i,V_j},       1<=i<=p, 1<=j<=q.               (2)

For such a set the leading Magnus term is the nonzero degree-three term
of [u_i,[v_j,p_0]]. Since all its proper sublinks are unlinks, it is nonsplit.
This is exactly the complete bipartite graph K_(p,q), with K,P common to
all tests when both packet sizes are at least two. A fixed extra edge on
two private station components makes the common intersection exactly
{K,P} also in the degenerate one-sided cases, at constant extra cost.

## 2. Global cable multiplicity can be charged additively

Suppose a triangulated sphere of size T carries a link

    K, P, C_1,...,C_h

whose sublinks of at most three components are unlinks, and whose nonsplit
four-component subsets are exactly {K,P,C_u,C_v} for edges uv of a graph H.
Assume disjoint tubular neighbourhoods of the C_v have been supplied with
actual meridian/preferred-zero-longitude charts of total size S. The two
curves on each boundary torus meet once and are part of the charged chart.
No globally disjoint spanning-disk system is assumed.

For any positive multiplicities p_v, replace C_v by p_v parallel preferred-
zero-framed copies. There is a sphere mesh carrying the resulting link
with

    O(T+S+sum_v p_v) tetrahedra.                        (3)

Here is the relative construction behind the additive estimate. Cut each
boundary torus along its supplied meridian/longitude graph. It becomes
a disk with O(S_v) cells and four paired sides. Across a fresh collar,
connect it to a fixed coarse square with the same four side roles. Each
side rectangle has linear mesh in its two boundary chains. The two disk
ends and these side rectangles form the boundary of a ball; a cone gives
a mesh linear in their total size. Reidentifying the paired side faces
gives the actual torus product collar. Its marked cut graph fixes the
relative meridian and longitude, so no Dehn-twist registration is omitted.

Inside the coarse torus use S^1 times a disk with p_v interior marked
sites. A constant-size S^1 mesh times the O(p_v) disk mesh costs O(p_v)
tetrahedra and carries p_v parallel core circles. Its boundary chart is
constant because the disk's outer rim is unchanged. The specified
longitude identifies these as the preferred-zero-framed parallels of
the old component. The replacement is inside the old solid torus and
does not change the ambient sphere. All the collars together cost O(S),
giving (3).

The framing hypothesis is quantitative. An unpriced assertion that some
preferred longitude exists does not supply its relative chart. In the
original disk-and-box source, the already meshed ribbon disks give these
zero-framing charts at O(T) total cost. Other sources must price them.

## 3. Exact four-component readout after cabling

The new split-pattern graph is the false-twin blow-up H(p): replace each
vertex v by an independent set of p_v vertices, and each old edge uv by
all p_u*p_v edges between the two packets.

Indeed, a sublink choosing one parallel from each of four distinct old
components is isotopic to the corresponding original sublink. A selection
involving at most three old components is a zero-framed parallel cable of
an unlink, and is again an unlink. These statements prove both absence
of extra tests within packets and all cross-packet tests. They do not
require the original station components to bound mutually disjoint disks
in the FULL link complement; the original small-sublink hypotheses suffice.

Thus the graph can be much denser than the tetrahedron count while its
four-component split decisions remain exact. For one fixed base edge,
the number of detected graph edges is p*q at linear geometric cost.

## 4. What remains for a superexponential family

For a fixed h-vertex seed, positive multiplicity vectors with total n
number at most binomial(n-1,h-1)<=2^n. Even before forgetting packet names,
pure cable multiplicities therefore add only exponentially many records.
This construction alone is not a thin superexponential lower bound.

To use many partially overlapping packets instead, the same actual
station component must reach the prescribed banks of several boxes.
Its component identity and all relative bank maps must be geometrically
installed. The present proof supplies no free permutation of those
incidences. A general biclique description has to include this host and
its routing cost; counting only sum(p+q) of abstract boxes would omit it.

The positive gain proved here is the material all-pairs cable box and
the additive framed-torus replacement (3). The missing gain is a rich
sparse pattern family whose overlapping packet incidences also admit a
subentropy mesh.
