# The open split admits arbitrary binary coarse words

The [relative open-strip replacement](open-strip-alternating-hub-split.md) does not require alternation for its ball or boundary assertions. Let the q coarse intervals carry any word epsilon_0,...,epsilon_(q-1) in {0,1}. The alternating case is what makes every interior coarse station a genuine change of working child.

Use the same preliminary replacement by the ball

    ([A,U,V,B] * I) union (K * {l,r}),

where K is the pentagonal disk with triangles WUA,WUV,WVB. On interval xy of class zero replace UVxy+VBxy by UBxy+UBVx+UBVy; on a class-one interval use the symmetric replacement, leaving VBxy. Each such replacement is between two triangulations of the same labelled three-ball and fixes its boundary. The supports belonging to distinct coarse intervals have disjoint interiors. They may share two boundary faces when their classes agree, but the relative replacements still glue along those same faces. Thus every binary word gives a ball with the original outer boundary.

Before UV is subdivided, its link is the augmented coarse path

    z_0, beta_0, z_1, beta_1, ..., z_q, W,

with beta_i the A or B direction chosen by epsilon_i. Adjacent beta_i may now be equal as true vertices. Their occurrences and the intervening edge sectors remain distinct. The link is one physical circle with 2q+2 edges. Stellar subdivision at T makes the archive incident to every coarse station and to no fine interior station. Fine interior stations of interval i have exactly the intended active child pole, as before.

The exact surplus is still 4q+8 tetrahedra. The q two-to-three replacements add q cells regardless of their classes, and subdivision of UV adds 2q+2 cells. Common fine refinements still add exactly two cells per new fine station on both old and new sides. The old exterior order-transfer statement also remains unchanged: the only output cells containing the old W and B are WVB l and WVB r.

## A non-toggle checkpoint is not a ready live join

Suppose the intervals on both sides of an interior coarse station g have class zero. The two cap tetrahedra UVBg share UVg and VBg. Subdividing UV at T replaces each by UTBg and TVBg. The two TVBg cells can be removed by a two-to-zero move at Vg. The two remaining UTBg cells then share UTg and TBg. Removing them by a second two-to-zero move at Tg restores the single live UB rail across g but deletes the archive edge Tg.

Consequently an arbitrary class word by itself does not retain a record at every non-toggle station in a reusable working strip. Leaving the last pair in place splits the two intended live arms onto different physical UB edges; matching their endpoint names does not join those edges. The [disposable-pocket proposal](disposable-guard-pockets-and-clock-entropy.md) puts this defect inside material to be retired and requires a separate bypass for the active children.

These assertions follow from the relative local tables; they do not assume the desired bypass or the full sphere-counting induction.
