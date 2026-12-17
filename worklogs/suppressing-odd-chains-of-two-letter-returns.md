# Suppressing an odd chain of two-letter returns

Consider the positive one-bank presentation given by the variable rotation
$r$ on occurrences and the word permutation $f$. Each cycle of $r$ names
one generator. Each cycle of $f$ reads one positive relator. Assume $r$ and
$s=f^{-1}rf$ admit a common noncrossing order. The following substitution
creates a shorter **actual return** that can subsequently serve as a
template for aligned deletion.

Suppose the selected words include
\[
       (u_0,u_1),\ (u_1,u_2),\ldots,\ (u_{2j},u_{2j+1})
       \qquad (j\ge1).
\]
Assume these names are all distinct and each internal name occurs exactly
twice in the entire selected array, both times in the displayed chain.
Replace the chain by the single word $(u_0,u_{2j+1})$. At each endpoint
reuse its old occurrence slot in the variable rotation. Delete the
internal names. Both the group and the existence of a common
noncrossing order are preserved. The other cyclic words and their
per-variable slot orders are unaltered.

Indeed, form the plane bipartite ribbon graph with one black and one white
vertex for every name. An occurrence with name $a$ and next name $b$ in
its word joins black $a$ to white $b$. On each shore its cyclic rotation
is exactly the variable slot order, transported by $f$ on the white shore
(with opposite orientation conventions for the two disks). The displayed
bigons form two paths of odd length. The first goes from black $u_0$
through white $u_1$, black $u_2$, and so on to white $u_{2j+1}$. The second
traverses the complementary copies from black $u_{2j+1}$ to white $u_0$.
Every internal vertex has degree two. Suppress those vertices. The two
resulting edges occupy precisely the two pairs of endpoint slots of the
new bigon, including the old white slots belonging to its two successors.
The inherited planar rotation is therefore the one specified by the new
pair $(r',f')$ on the shorter array. A plane bipartite occurrence map
admits a common noncrossing order, componentwise and then by concatenation.
Algebraically $u_i=u_0^{(-1)^i}$ along the chain, giving exactly the
new endpoint relation. As a size count, $4j$ occurrences have been
removed and none of the occurrences in the other words have been
renumbered relative to one another within their rotations.
[Plane occurrence-map construction](realizing-selected-permutation-cycles-in-the-six-word-action.md#one-cyclic-order-for-every-input)

For example, in the guarded five-site schedule use unmarked $x_i,d_i$.
Once both variables appear only in the three words
$(c_i,x_i),(x_i,d_i),(d_i,c_{-i})$, suppression creates the literal
bigon $(c_i,c_{-i})$. This bigon can erase a consecutive copy in
another word when that copy is adjacent to the template on both
variable rotations. In a heavy sweep ordered by the opposite numerical
bank, an unprocessed moving site can put its registered $y_i$ between
$c_i$ and $c_{-i}$. That visit does not satisfy the consecutive-copy
test. The substitution alone therefore does not give a sublogarithmic
amortized cost for the arbitrary matching.
[Five-site schedule](an-anchored-five-site-schedule-and-its-insertion-cost.md)
· [Aligned-copy criterion](projecting-chord-relations-along-a-spanning-tree-of-pins.md#erasing-an-aligned-copy-of-an-arbitrary-relator)

## Identifying the endpoints of an even chain

For a chain of $2j$ bigons under the same distinctness and degree
hypotheses, assume at least one endpoint also occurs in another retained
word. Delete the chain and identify its two endpoints as one generator
in the remaining words. There is a prescribed rotation for this generator.
Cut each old endpoint's slot circle at its occurrence in the chain,
discard that slot, and concatenate the two residual linear orders. An
empty residual order is allowed.

The two paths now run between the two black endpoints and between the two
white endpoints, respectively. Contract each path, including all its
edges. The rotation of the merged black vertex is the stated
concatenation. On the white side the deleted slot at each endpoint is
the predecessor of the discarded black slot in its word. It is exactly
the slot transported to the white side by $f^{-1}$. Contraction therefore
makes the matching concatenation of the two white rotations. More
explicitly, reversing both endpoint rotations reverses each of the two
residual lists, and their concatenation is the reverse of the first
concatenation up to cyclic rotation. Thus the shorter word table gives
the contracted plane map with the specified slot identifications, and
its group is the original group since the two endpoint letters are
equal. A pair of marked occurrences formerly on different endpoint
variables can now be recognized as copies of the same variable.
