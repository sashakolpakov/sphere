# Rooted gap custody in the canonical one-cut dipole induction

This concerns the sufficient reverse-extension rule in
[the paired-block dipole note](paired-block-dipoles-with-one-explicit-handlebody-bank.md).
It does not bound arbitrary second-bank triangle schedules.

The parent subsequently proved the stronger
[mixed-orientation history bound](mixed-rooted-dipole-extension-histories-have-exponential-count.md).
That bound covers arbitrary mixtures of both terminal fresh-letter
conventions in the rooted induction. The argument below supplies the
more direct interval-waste proof for the first convention alone.

Start with the genus-zero one-edge return map. At every stage insert a
fresh inverse pair a,b in the u order and b,a in the v order. The u
insertion gap is the fixed logical source gap, so the new pair is the
next block in one prescribed source order. The v gap can be chosen
arbitrarily among the surviving source block gaps. Lift the previous
schedule and finish by the canonical cut (a,a,d), where d is an OLD
zero-word edge joining the two new pair endpoints. Thus the FIRST new
u letter a becomes the bigon edge.

For this restricted construction, there are at most 4^g possible
g-step histories, and hence at most 4^g resulting rooted paired-block
sources. The bound comes from literal gap custody and an integer waste
budget, rather than from reconstructing all source orders on a final
unlabelled plane tree.

## 1. The logical root is a corner, not a fixed edge name

Write the old u cycle at its current root gap as

    (q_1,...,q_D),

with the gap before q_1. Insert a,b there and let d=q_k. The cut gives

    (a,b,q_1,...,q_k),  (z,q_(k+1),...,q_D).              (1)

The logical gap for the NEXT source block lies in the second daughter,
immediately before z. To check this without guessing a picture, insert
a test block c,e immediately before a before applying the cut. Its
second daughter is

    (z,q_(k+1),...,q_D,c,e),

while the first daughter in (1) is unchanged. Thus the new logical
gap is before z, even when k=D and the second daughter is the
singleton z. The physical old predecessor of the source gap need not
stay in this daughter.

It follows that the degree of the current root u vertex changes by

    D_new=D-k+1 <= D.                                  (2)

Initially D=1. It consequently stays ONE throughout this construction.
The edge d is therefore forced at every step: it is the unique edge
at that root vertex. This edge joins the root to one specific v vertex.
Choosing a different v vertex is not available in this induction.

## 2. Every nonlocal v choice consumes a finite interval budget

Let M be the degree of that neighbouring v vertex. A chosen v gap
writes its old cycle as (s_1,...,s_M), with the gap after s_M. Put
d=s_l. After inserting b,a and making the same cut (a,a,d), the v
cycles are

    (a,s_1,...,s_l),  (z,s_(l+1),...,s_M,b).              (3)

The root u vertex is the new singleton z. It is attached to the
SECOND v daughter, whose degree is

    M_new=M-l+2.                                       (4)

The first daughter is inaccessible to all later moves in this
restricted rooted construction: the root u vertex remains a leaf,
and later cuts only split its unique neighbouring v vertex. No
operation rejoins the discarded v daughter.

Given the current cyclic list and d, the integer l in {1,...,M}
determines the v gap uniquely. Some such gaps may not be logical
source block gaps; allowing all of them is an upper bound.

For precision, different logical source gaps cannot silently become
one uncharged current gap. A cycle split transports the old gap
before its start to the gap before z and the old gap after its end
to the gap after z; all other old gaps persist. If those two old
gaps coincide, they transport to the singleton z gap. This map on
old gaps is injective. The same check follows by inserting a test
pair in each gap before doing the split.

## 3. Entropy of the integer choices

Put w_i=l_i-1>=0. Starting with M_0=1, (4) gives

    M_i=1+i-sum_(j<=i) w_j.

In particular sum_(j<=g) w_j<=g. The number of nonnegative g-tuples
with total at most g is binomial(2g,g), at most 4^g. Each such tuple
determines at most one history, since d is forced and l_i determines
the current v gap. This proves the claimed exponential bound.

The sharper inequalities M_i>=2 for i>=1 reduce the count further;
they are unnecessary here. Any bounded choice of orientations or
finite local template variants only multiplies the bound by C^g.

## 4. Exact scope of the obstruction

The asymmetry is real. If the terminal cut selects the SECOND new
u letter b instead, the root u daughter has degree D-k+2 and can
gain one edge. That opposite orientation is outside (2). Mixtures
are nevertheless exponentially bounded by the linked ordered
v-genealogy proof. Independent changes in the logical u source gap
and cuts which are not the terminal one-cut lift remain outside both
arguments.

Thus the cyclic root can be retained exactly in the canonical
orientation, but its apparent large supply of v gaps does not give
an unbounded entropy-to-cost ratio. The interval loss in (4) pays
for their choice. A positive construction must escape this custody
rule through a different geometric operation or by rescheduling the
second-bank cuts. Merely alternating the two terminal conventions is
covered by the mixed-orientation bound.
