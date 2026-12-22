# A bound linear in the switch width in the twisted square

Fix permutations \(D,Y,Z\) on \(n\) sites with \(D^2=YDZ\), using
rightmost first products. Consider the **union** of results
\[
                          Dp_1\cdots p_s
\]
over arbitrary ordered lists, of arbitrary finite length, with the
following assumptions for \(b\ge 2\).

* Each \(p_i\) moves at most \(b\) sites. Each \(V=Dp_i\) satisfies
  \(V^2=YVZ\) and has only the zero binary solution of
  \(x_j+x_{Vj}=x_{Zj}\).
* For \(i<j\) the permutation \(V=Dp_i p_j\) satisfies just the
  numerical equation \(V^2=YVZ\).

Then the cardinality of this union is at most
\[
                             \exp(O(nb)).
\]
The constant is absolute. This strengthens the
[ordered switch bound](ordered-switches-in-the-twisted-square.md).
For menus at consecutive stages offering the identity and passing
under all independent choices, apply this result to one choice from
each stage. There is no charge for specifying the menus or the length.

## The permutations and the orbits to record

Let \(J\) join all pairs within each triple \(j,Dj,Zj\), so its degree
is at most six. Use
\[
          \alpha(p)=D^{-1}pD,\qquad \beta(p)=Z^{-1}pZ .
\]
Substituting \(Dp_i\) and \(Dp_i p_j\) and cancelling gives
\[
 \beta(p_i)=\alpha(p_i)p_i,\qquad
                 [p_i,\alpha(p_j)]=1\quad(i<j).                \tag{1}
\]
A step of \(p_i\) in either direction has distance at most \(b-1\)
in \(J\). To recall the argument, for \(p=p_i\) give the components
of the induced graph on its support independent bits. Let \(u_j\)
be the common bit on moving positions in the triple at \(j\), or
zero if there are none. Set \(x_k\) to the bit difference from \(k\)
to \(pk\) at moving sites and zero elsewhere. Then
\[
 x_j=u_j-u_{pj},\quad
 x_{Dpj}=u_{pj}-u_{\beta(p)j},\quad
 x_{Zj}=u_j-u_{\beta(p)j}.
\]
Indeed \(pDp=D\beta(p)\) and \(pZ=Z\beta(p)\), and for a fixed
position the corresponding two row indices coincide. Thus binary
rigidity makes the bits agree along every step, giving the distance
bound.

At times \(t=0,\ldots,s\) use the two groups
\[
     P_t=\langle p_i:i\le t\rangle,\qquad
     Q_t=\langle p_i:i>t\rangle .
\]
Call an orbit small if its size is at most \(b\). Prefix orbits
coarsen with increasing time and suffix orbits with decreasing
time. Record the maximal small orbits over all times for each of
the two families separately. Each family is a partition since
singleton orbits occur at one end and any two intersecting orbits
of a family are nested. Each maximal small orbit has a spanning
tree with edges of \(J\)-distance at most \(b-1\), using the
generating arrows at a time when the orbit occurs. Both partitions
therefore cost \(O(nb)\) bits by recording at each site either a
root or a walk of length at most \(b-1\) to its parent. The walks
can use the fixed ordering of the neighbors in \(J\).

Use the following marks, initially on the time positions of sites.

* A prefix mark \((i,v,-)\) at time \(i-1\) means
  \(|P_{i-1}v|\le b<|P_i v|\).
* A suffix mark \((i,v,+)\) at time \(i\) means
  \(|Q_i v|\le b<|Q_{i-1} v|\).

There are at most \(2n\) such marks, at most one of each kind
per site. Their times will not need to be recorded.

## Translated trajectories

Read the inverse of \(p_1\cdots p_s\). The trajectories
\(x_i=p_i^{-1}x_{i-1}\), one per starting site, occupy every
site exactly once at each time. A step interval \([a,c]\) uses
the positions at times \(a-1,\ldots,c\). Let
\[
      k=\lceil\log_2 b\rceil,\qquad
      \mathcal W=\{\text{words of length at most }k
                         \text{ on } Z, ZD^{-1}\}.
\]
The identity word is included.

For each trajectory, a step incidence \((i,-)\) or \((i,+)\)
is eligible if some \(w\in\mathcal W\) sends its position at time
\(i-1\) or \(i\), respectively, to a mark of that step and kind.
This includes incidences even if the translation does not give
another trajectory. At any fixed site, over all times and both
kinds, there are at most \(2|\mathcal W|<8b\) eligible incidences,
since each word and kind refers to at most one mark at the image
site.

Call an interval of a trajectory good if it is stationary, or
if for some \(w\in\mathcal W\) the positions \(u_t=w x_t\)
form a trajectory on that interval entirely inside one recorded
maximal small orbit, prefix or suffix. Otherwise it is bad.

For a bad interval, start with the original trajectory on the interval.
At each node we have a translated trajectory \(u_t=w x_t\), with
the root word empty. Use the following rules.

1. If \(\alpha(p_i)\) moves \(u_{i-1}\) at some step of the
   interval, the \(P_{i-1}\) orbit of that site is small, since
   the support of \(\alpha(p_i)\) is \(P_{i-1}\)-invariant by (1).
   All earlier positions of the interval are in this orbit.
   As the trajectory advances its prefix orbits are nested.
   It must encounter a prefix mark on the interval, possibly at
   step \(i\) itself, since otherwise the whole trajectory is
   in a recorded small orbit. Stop here and choose such a mark.
2. If \(p_i\) moves \(D^{-1}u_i\) at some step of the interval,
   the \(Q_i\) orbit of \(u_i\) is small. Indeed \(D p_i D^{-1}\)
   commutes with \(Q_i\) by (1). The same reasoning backwards in
   time gives a suffix mark. Stop and choose such a mark.
3. If neither applies, the two sequences \(Z u_t\) and
   \(ZD^{-1}u_t\) are trajectories on the same interval.
   In fact
   \[
      p_i^{-1}Z=Zp_i^{-1}\alpha(p_i)^{-1}
   \]
   gives the first assertion because \(\alpha(p_i)\) fixes
   \(u_{i-1}\). For the second, \(\alpha(p_i)^{-1}D^{-1}u_{i-1}
   =D^{-1}u_i\) and this site is fixed by \(p_i\). Use these two
   translated trajectories as children.

If both stopping rules apply choose either. At every moving
step \(j\) all descendants move as well. Moreover a child's
pre-step position \(v\) uniquely determines the branch and the
parent position at that step. In the first branch \(Z^{-1}v\)
is fixed by \(\alpha(p_j)\), and in the second it is moved
since it equals \(D^{-1}u_{j-1}\) and \(p_j\) moves \(u_{j-1}\).
The respective parent positions are \(Z^{-1}v\) and
\(D Z^{-1}v\). Thus at a fixed depth all nodes have distinct
pre-step positions at any one moving step.

For this argument take the tree through depth \(k\), **allowing
unstopped nodes at depth \(k\)**. All the stopped leaves refer
to eligible incidences. Give a node at depth \(d\) weight
\(2^{-d}\), so the terminal weights sum to one. Each unstopped
node at depth \(k\) could produce two distinct moving positions
at depth \(k+1\). As there are at most \(b\) moving sites, the
unstopped weight is at most \(b/2^{k+1}\le1/2\).
Therefore the stopped weight is at least one half and every bad
interval contains an eligible incidence.

## Selecting only linearly many cuts

On each trajectory order its eligible incidences by step, with
the pre-step incidence before the post-step one. A bad interval
specifies a nonempty consecutive sublist, counting both kinds at
all of its steps. Choose the sublist with earliest last incidence,
select that incidence and discard every sublist containing it.
Continue to exhaustion. The sublists chosen as witnesses are
pairwise disjoint on this trajectory. Indeed any remaining sublist
starts strictly after the last selected incidence.

Apply the weighted stopping tree above to all the witnessing bad
intervals across all trajectories. Charge each stopped weight to
the chosen prefix or suffix mark in the translated trajectory.
Fix one mark, including its step and kind. In a leaf charging it,
take the nearest moving step in the interval before the marked
time, or if none, the nearest moving step after the marked time.
These mean respectively a step ending at or before the marked time,
or one starting at or after it. Such a step exists since the
interval is moving. There are at most two possibilities for that
step and its pre-step position. Indeed the whole trajectory through
the mark is unique, and if the interval includes a moving step
on a side it includes the nearest one on that side.

At fixed depth and for either possibility, recover the branch
sequence by the unique predecessor rule at that moving step.
This determines the original trajectory, the word and the step
incidence in the original trajectory which translates to this mark.
Only one witnessing sublist can contain that incidence. Hence the
total weight charged to the mark is at most
\(2\sum_{d=0}^k2^{-d}<4\). Since there are at most \(2n\)
marks and each witnessing interval supplies at least one half,
there are at most \(16n\) selected incidences in all.

Cut each trajectory at its selected incidences, at the specified
pre- or post-step time. Include times zero and \(s\), merging
coincident cuts. Between consecutive cuts, drop the first and
last step temporarily, or all steps if there are at most two.
Any nonempty remaining interval is good. Otherwise its selected
incidence would have cut the trajectory strictly inside the
segment. This use of both omitted boundary steps also handles
a threshold crossing at the very first or last step.

## The code

Assume \(s>0\), the empty list being immediate. There are
\(O(n)\) cut positions including the initial and final ones.
Number them locally at each site in chronological order. There
are \(O(b)\) per site by eligibility. Record the counts, marking
the first and last as the initial and final positions. For each
nonfinal cut position describe the segment starting there.

* At most two boundary steps cost \(O(b)\) bits by walks in \(J\).
  Use a separate flag for a segment of only one or two steps.
* For the good interior use either equal endpoints or a word
  \(w\in\mathcal W\), one of the two partitions, and the index
  of the translated endpoint in the recorded orbit containing the
  translated start, in increasing order of names. Applying \(w^{-1}\)
  gives the unshifted endpoint. This costs \(O(\log b)\) bits.
* Give the final cut's local serial at the destination site
  using \(O(\log b)\) bits.

This determines directed paths from the initial positions to the
final ones, so recovers \((p_1\cdots p_s)^{-1}\) without any
global ordering of the cuts. The partitions and segments together
cost \(O(nb)\) bits, as claimed.

[Checks](verify_short_switches.py)
