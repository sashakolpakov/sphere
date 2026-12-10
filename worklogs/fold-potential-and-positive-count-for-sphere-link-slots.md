# A positive count over slots of spherical vertex links

This version of the [Johansson graph criterion](planar-permutation-extensions-for-johansson-spheres.md#an-explicit-graph-subgroup-that-certifies-the-sphere)
counts face registrations directly. It keeps the two resources separate:
the genus of a plane graph under construction, and the number of vertex
identifications still needed in a graph fold. The estimates below are
sufficient conditions for the sphere lower bound. Their required
probability estimate is open.

## A uniform random experiment

Fix an even \(d\ge4\) and a triangulated oriented sphere with \(d\)
triangles, allowing generalized triangles. Take \(k\) named copies on
each of two sides and put \(p=dk\). On the first side order the \(p\)
triangle slots once. Match them by a uniform bijection to the second
side, choosing independently one of three opposite-order corner
registrations per slot. There are \(p!\,3^p\) equally weighted inputs.

Let \(G\) have the \(2k\) copies as vertices and the \(p\) matched
triangle pairs as edges. The bipartite graph \(\Gamma\) has as vertices
all the local vertices of the sphere copies. Each matched pair gives
three edges between corresponding corners; their common image is an
edge of \(G\). The vertex rotations of the two link systems, with the
second part reversed in the normalization plane map, prescribe the
ribbon structure of \(\Gamma\). The particular rotations matter.
Each vertex of \(G\) has its supplied triangulated sphere as extreme
link. Let \(F\) be the event that \(\Gamma\) is connected and planar
with these rotations and that folding the three lifts of each edge
gives \(G\). Every input in \(F\) gives a triangulated \(S^3\) with
exactly \(6p\) tetrahedra. One may enlarge \(F\) by testing normal
generation in place of folding onto the whole graph.

There is a constant \(C_d\) such that
\[
          S_{6p}\ \ge\ \frac{p!}{(k!)^2 C_d^p}\Pr(F).             \tag{1}
\]
Indeed the six monotone tetrahedra determine the cubes once four ranks
are chosen (at most 24 possibilities). In the ranked complex the
vertices of ranks zero and three recover the two extreme link systems,
and every cube recovers its two extreme triangles and their three
coordinate directions. Alternatively marking the three local axes
separately in every cube costs at most \(6^p\). Numbering the \(k\)
components on either side costs at most \(k!\) each. On each named
component one chooses an isomorphism from the fixed template, at most
its automorphism order times two. All remaining slot and phase data
are then determined. These are the losses absorbed in (1); there is
no additional \(p!\) for naming the matched face pairs.

For fixed \(d\),
\[
 \log\frac{p!}{(k!)^2}=(1-2/d)p\log p+O_d(p).
\]
Thus even
\[
 \log\Pr(F)\ \ge\ -(1-2/d)p\log p+p\,u(p),\qquad u(p)\longrightarrow\infty
                                                                    \tag{2}
\]
on a subsequence suffices. The template, with its two systems of named
slots, is geometric input. Formula (2) does not assume that abstract
subgroup choices yield a planar normalization.

## An integer potential for the actual folds

Assume \(\Gamma\) is connected. During folding the graph map into \(G\)
count
\[
              D=\sum_{v\in V(G)}(\#\{\text{current vertices over }v\}-1).
\]
Initially \(D=p+|V(G)|\), since a sphere with \(d_v\) triangles has
\(d_v/2+2\) vertices and \(\sum d_v=2p\). A fold identifies two edges
with a common endpoint and the same image, respecting their orientation.
If their other endpoints differ, it lowers \(D\) by one and preserves
the rank of the connected graph. If the other endpoints coincide, it
preserves \(D\) and lowers the rank by one. These two cases exhaust
ordinary Stallings folds, including incoming folds. Reaching \(D=0\)
forces the final folded graph to be \(G\): every target edge is
represented and its lifts at the same vertex fold to one.

In a successful run the edge count decreases from \(3p\) to \(p\).
Precisely \(p+|V(G)|\) of the \(2p\) folds lower \(D\), and the other
\(p-|V(G)|=b_1(G)-1\) lower the free rank. These totals are independent
of fold order. Some sphere completions have a proper normally generating
image, so a positive terminal \(D\) in the fully folded graph need not
exclude \(S^3\).

One must allow folds that become available after earlier identifications
to hope for a surplus from the following particular local rule. Suppose
every slot has exactly two equal corners and the two equal pairs of a
matched triangle are different at its two ends. Its three edges in
\(\Gamma\) then form a path of length three. It is possible to recover
all the paths from only exponentially many choices on a fixed plane
\(\Gamma\). At a local vertex mark the occurrences that belong to
repeated pairs. Within the corresponding sphere link remove a small
disk about that vertex. For each relevant triangle, its two corners
can be joined inside that triangle outside the small disk; different
triangle interiors are disjoint. The pairing on its marked cyclic
subsequence is consequently noncrossing in a disk. It has at most
a Catalan number of possibilities, and the sum of all subsequence
lengths is \(O(p)\). Pairing those ends at both sides recovers every
connected three-edge packet. This applies to the immediate two-fold
rule, including its latitude-cylinder templates. More general
slot patterns can include disconnected three-edge packets joined by
later folds or by normal relations; that is where this reconstruction
ceases to apply.

## Revealing triangles with their actual rotations

Begin with the isolated local vertices of \(\Gamma\), using a disk
for each one. For the next first-side triangle and a proposed second-side
slot and phase, insert its three ribbons at the prescribed cyclic
positions. Partial cyclic orders are the restrictions of the complete
local rotations; unused corners retain their places. Attaching one
oriented ribbon to two different components joins the components.
In a single component it splits one boundary circle when its ends
belong to that circle. When its ends lie on two different circles of
the same component, it increases genus by one. Genus never decreases
under subsequent insertions. Thus discarding that choice is exact for
the plane target. A planar final registration passes the test in every
prefix (and in any order of the three disjoint ribbons).

Run the folds of the revealed labelled edges separately. Previously
forced identifications continue to hold under every extension. If
all the local vertex fibres have been identified before the last
step, every remaining completion with connected planar \(\Gamma\)
satisfies the subgroup certificate. Each elementary fold still changes
the displayed potential by at most one; revealing a triangle can
enable a sequence of folds.

For an exact positive counting identity, at stage \(i\) choose uniformly
among the \(b_i\) unused slot-and-phase choices passing the ribbon test
at the current state. Stop if there are none. With \(K\) the number
of complete inputs passing \(F\),
\[
             K=\mathbb E\!\left[{\bf1}_F\prod_{i=1}^{p} b_i\right].
                                                                    \tag{3}
\]
Give a stopped path weight zero. Each successful path is counted once
because its probability is the reciprocal of the displayed product.
If the success probability of this *sequential* experiment is \(q>0\),
Jensen gives
\[
            \log K\ \ge\ \log q+
                  \mathbb E\!\left[\sum_i\log b_i\ \middle|\ F\right].
\]
This probability differs from \(\Pr(F)\) in the uniform experiment.
The unbounded rate must survive the two component-numbering factorials
in either count. The linear total drop of \(D\) alone gives no estimate
for the available \(b_i\). An abundance proof needs states where many
distinct registrations stay planar while making the required folds or
normally generating the residual group.
