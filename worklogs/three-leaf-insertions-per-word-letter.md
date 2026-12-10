# Three matched-leaf insertions per word letter

Every word on a fixed alphabet has a realizable pair of subcubic sphere
trees built with three new matched edges per letter. Only one quadrant
component has growing cycle rank. It is an explicit subcubic graph carrying
the entire word; all other components have cycle rank at most two.

This is a positive combinatorial construction and a reduction to one
geometric host. No subentropy host bound for the remaining graph is proved
here.

## An explicit linear seed

Fix an alphabet of size \(p\ge1\). Take the backbone
\(q_0,\ldots,q_{p-1}\), with its consecutive edges. At \(q_j\) attach a
pendant path of length one when \(j\) is even and length two when \(j\)
is odd; call its terminal leaf \(v_j\). Also attach the two-edge path
\(q_0-z-u_0\). Call this tree \(S_p\), colour \(q_0\) positive, and
alternate signs along edges. All \(v_j\) are negative leaves, while
\(u_0\) is a positive leaf. The maximum degree is three, and

\[
s(p)=|E(S_p)|=2p+\lfloor p/2\rfloor+1.
\]

Start \(T\) and \(U\) as identical copies of \(S_p\), matching each seed
edge to its copy. This registration is realizable. Each equal-sign
quadrant is a disjoint union of two-vertex graphs with \(\deg_{S_p}(v)\)
parallel edges; each opposite-sign quadrant is a copy of \(S_p\).
In particular every seed component has cycle rank at most two and has a
linear-sized cap.

Keep a current positive head \(u\) in \(T\), initially \(u_0\), and
one current negative representative \(v(j)\) in \(U\) for each letter,
initially \(v_j\). The head and all representatives are leaves.

## One query and refresh

To write letter \(j\), put \(v=v(j)\). All six vertices introduced in
the following table are fresh. Rows specify pairs of edges to match.

| Event | New edge in \(T\) | New edge in \(U\) |
| --- | --- | --- |
| 1 | \(u a\) | \(v b\) |
| 2 | \(a u'\) | \(v b'\) |
| 3 | \(u c\) | \(b v'\) |

Here \(a,c,v'\) are negative and \(u',b,b'\) positive in their respective
trees. Set the next head to \(u'\), and refresh just this input by setting
\(v(j)=v'\).

Use the quadrant graphs \(K_{\epsilon\eta}\) from
[the sphere-tree criterion](paired-sphere-trees-and-independent-chamber-fillings.md).
Attaching matched leaves at parents of signs \((\epsilon,\eta)\) is
legal precisely when those parents already belong to one component of
\(K_{\epsilon\eta}\). The first event is legal in the persistent component
\(A\subset K_{+-}\). The second is legal because the first has just
created the edge \(av\) in \(K_{--}\). The third is legal because the first
has just created \(ub\) in \(K_{++}\). Thus all three events preserve
realizability, without any cancellation or choice of a geometric finger.

The old head \(u\) and the selected representative \(v\) go from degree
one to degree three. Vertices \(a,b\) finish with degree two, while
\(u',v',b',c\) are leaves. Old vertices are otherwise unchanged. In
particular both trees remain subcubic and the leaf invariant is restored.
For a word of length \(b\), the common edge count is exactly

\[
n=s(p)+3b.
\]

## The exact active graph and the other chambers

Initially \(A\) is the copy of \(S_p\) whose positive vertices come
from \(T\) and negative vertices from \(U\). A query changes it by
adding exactly

\[
uv,\qquad vu',\qquad uv'.
\]

The first edge closes one cycle; the other two attach new leaves. Thus
\(A\) stays connected and subcubic, has \(s(p)+3b\) edges and
\(s(p)+1+2b\) vertices, and has cycle rank exactly \(b\).

The other three quadrants can be tracked literally:

* In \(K_{++}\), event 1 adds \(ub\), event 2 creates the isolated edge
  \(u'b'\), and event 3 adds a second parallel \(ub\). The component of
  the current head starts with one edge and is never used again after
  this query. Its resulting cycle rank is one.
* In \(K_{--}\), events 1 and 2 create the two parallel edges \(av\),
  while event 3 creates the isolated edge \(cv'\). A current representative
  is initially a seed leaf, or the endpoint of such a fresh isolated
  edge. Its component consequently has rank zero before its query and
  rank one afterwards.
* In \(K_{-+}\), the three events create the new path
  \(b'-a-b-c\). These paths never meet one another or the seed component.

Untouched seed components still have rank at most two. No component
mergers occur. Hence \(A\) is the only component whose rank can exceed
two. The ranks of all components together sum to
\(s(p)-1+3b=n-1\), as required.

There is also a useful direct description of where the information lives.
Let \(v^{(i)}\) denote the physical representative used at time \(i\).
The first two edges of each query form the simple chronological path

\[
u_0-v^{(1)}-u_1-v^{(2)}-\cdots-v^{(b)}-u_b.
\]

The refresh edge from time \(i\) joins \(u_{i-1}\) to the representative
used at the next occurrence of that same letter, or to a terminal leaf if
there is no further occurrence. The first occurrence uses its original
seed leaf. Thus the seed, chronological path, and refresh edges in
\(A\) alone already recover the full word. The construction does not split
the word's information among independent small chambers.

## A finite-palette inverse, with no letter names

Mark seed edges, backbone edges, and the two-edge start stem by fixed edge
bits. Mark the seed backbone root \(q_0\) in \(U\) and the clock start
\(u_0\) in \(T\). These are constant palette choices, not one colour or
number per letter. The rooted backbone orders its \(p\) attachment sites;
the unique nonbackbone, nonstart seed twig at each gives the corresponding
input leaf.

Starting at \(u_0\), the new part of \(T\) is a chronological comb. At
each head the next intermediate vertex \(a\) has degree two and the side
vertex \(c\) degree one. Following \(u-a-u'\) therefore reads the query
edges in order. Removing the seed edges from \(U\), every component of
new growth contains exactly one seed vertex. The \(U\)-edge matched to
the first edge \(ua\) of a query belongs to the component rooted at its
original input leaf. This reads its alphabet position. The inverse uses
neither birth numbers nor the stored sequence of active representatives.

Consequently there are exactly \(p^b\) distinct marked records for length
\(b\). Forgetting the fixed palette identifies at most
\(\exp(O(p+b))\) records on a fixed unmarked tree pair. A sphere carrying
the marked arrangement has at most \(\exp(O(N))\) such decorations when
its size is \(N\). There is no additional \(p!\) naming loss.

If fixed individual tree shapes are desired, take \(b=dp\) and exactly
\(d\) occurrences of every letter. The shape of \(T\) is always fixed,
and now every logical comb in \(U\) also has the same prescribed length.
The exact marked count is

\[
\frac{(dp)!}{(d!)^p}\ \ge\ \frac{p^{dp}}{(dp+1)^p}.
\]

The inequality follows because the balanced multinomial coefficient is
maximal and there are at most \((dp+1)^p\) count vectors.

## The geometric cost that remains

Let \(h_p(w)\) be the size of a supplied triangulated pair consisting of
a sphere and a material subdivision of the active graph \(A(w)\), including
the finite roles needed for its seed and chronological path. A bare PL
embedding without its material subdivisions is not a size bound.

The independent chamber-filling construction gives a sphere containing
the full paired-tree record with

\[
O\bigl(p+b+h_p(w)\bigr)
\]

tetrahedra. Indeed every other chamber has rank at most two and its
boundary inventories sum to \(O(p+b)\). All graph vertices have bounded
degree, so installing their actual planar vertex patches and edge annuli
in the supplied host of \(A\) costs linearly. The complement need not be
a handlebody. This uses the boundary registration and group-pushout
statement of the cited chamber-filling theorem.

In particular, for any family \(\mathcal W\subseteq\{1,\ldots,p\}^b\)
with supplied hosts \(h_p(w)\le t\), the number of unmarked spheres up
to size \(C(p+b+t)\) is at least

\[
|\mathcal W|\exp\bigl(-C'(p+b+t)\bigr)
\]

for absolute constants. The seed itself has linear setup. If a further
construction were to give
\(h_p(w)\le B(p)+a(p)b\) for every word, with arbitrary finite setup
\(B(p)\) and \(1+a(p)=o(\log p)\), then taking \(b\) large enough to
amortize \(B(p)+p\) would prove superexponential sphere growth. The same
conclusion holds for a subfamily of logarithmic size
\(\Omega(b\log p)\). No such geometric estimate is established here.

## Independent checks

[The standalone verifier](verify_three_leaf_word_construction.py) imports
only the existing sphere-tree test and Python's standard library. It checks
subcubic degrees, direct Avvakumov realizability, the exact active graph,
the rank bound on every other quadrant component, and the inverse after
independent vertex relabellings and a common permutation of edge labels.
It also checks each of the three intermediate events on a repeated-word
test. No output data files are needed.
