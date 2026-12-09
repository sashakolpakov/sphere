# Few exceptional cuts still give only exponentially many paired dipoles

Use the rooted growth procedure for the [paired dipoles](paired-block-dipoles-with-one-explicit-handlebody-bank.md).
Introduce the new maximum into the first return, put its pair in an
arbitrary source gap of the second return, and lift the entire old
successful second-bank schedule. Then perform ONE additional cofacial
triangle cut that gives a sphere. Repeating gives 12g+4 tetrahedra.

Call a step ordinary if it uses one of the [eight local rules](mixed-rooted-dipole-extension-histories-have-exponential-count.md).
Allow every other legal successful terminal cut at up to k steps.
For an absolute C, the number of histories, and hence the number of
rooted input permutations admitting any of them, is at most

    C^g (g+1)^k.                                      (1)

In particular k=O(g/log(g+1)) still yields only exponentially many
inputs. For each fixed epsilon in (0,1) the fraction of all g!
inputs admitting a history with k<=(1-epsilon)g tends to zero;
it is at most exp(-epsilon g log g+O(g)). This concerns the
induction which preserves the entire old schedule at each growth step.

## Root degrees through exceptional steps

Write U,V for the endpoint returns before a pair x,y is added, in
U order, and Q=V U^{-1}. Name the U gap by its predecessor p and
its Q-root by q=U(p). Let D,M be the respective root cycle degrees.
Placing the pair augments the root U vertex by two letters. It inserts
x in the old Q-root face and adds at most one further letter there.
A legal cut splits one U vertex and one Q face. Splitting a cycle by
a new letter makes two positive degrees summing to the old degree
plus one. Neither daughter can be larger than the old cycle.

The new U root gap p' after a cut with endpoint d is p unless p=d,
when it is the auxiliary z. It stays on the same augmented U vertex
or one of its daughters. The new Q-root satisfies

    U'(p') = (a z)x

for start a in U, from U'=(a z)U_aug(d z). If a=x, z lies on a
daughter of the augmented Q-root face; if a!=x, x stays there or on a
daughter. When a=b=x the face with x renamed z is one daughter and
x is a singleton. This accounts also for cuts splitting an unrelated
face. On every exceptional step D and M each grow by at most two.
By the ordinary-step degree calculation, the sum of all charged
ordinary deficits remains at most 4g. Their nonnegative values in
step order have only exponentially many possibilities.

## Recording a pair added outside the splitting vertex

Every terminal cut splits exactly one V vertex S. The two new letters
were added at some V vertex T. If S=T, the daughter degrees sum to
the pre-step S degree plus three. Otherwise they sum to the pre-step
S degree plus one, and T gains two letters without splitting.

For each of U and V store the ordered binary tree of all its splits.
The preceding degree calculation applies to either return, with the
U target always at the transported source root. In each tree mark each internal
node with its split increment, one or three. At each node also store
the number of pairs it received when another node split during its
lifetime. These counts are nonnegative with sum at most g on 2g+1
nodes, requiring at most binomial(3g+1,g) possibilities. Store the
final positive leaf degrees. The total inventory is exp(O(g)).

Compute birth degrees bottom-up. For a leaf take its final degree
minus twice its off-vertex count. For an internal node take the sum
of its two children's birth degrees, subtract its split increment,
and subtract twice its off-vertex count. Thus all daughter sizes at
ordinary steps are recovered without the timing of those increments.

## Recording exceptional corners

Mark the exceptional time steps. At each, record the original V gap.
At the lifted endpoint all old edge words are trivial and the fresh
letters have opposite words in the remaining free group of rank one.
If all three corners are old, the two fresh letters occur together
or not at all in either return interval. The triangle gives the
identity relation and cannot yield a sphere. Hence at least one
corner is fresh at each successful cut. Record which corner and
which fresh letter. Together with the original V gap this costs at
most 6(g+1) choices per exceptional step. The other corners need
no indices.

In fact, form the two augmented cycles using the known V gap and
the prescribed U gap. If the distinguished fresh corner is d, it is
already known. If it is a, the U vertex containing this fresh start
is the splitting vertex and hence an identified node in the current
U genealogy. The birth degree of its inclusive daughter equals the
length of [a,d]. Walking forward from a gives d. If b is the marked
corner, use the same argument in V. Now d identifies the split nodes
in both returns. Their respective inclusive daughter degrees specify
the two starts uniquely by walking backwards from d. This recovers
even three distinct corners, with arbitrary auxiliary slots.

At ordinary steps the root deficit and the previously established
ordinary-step code specify the V gap and triangle. Both genealogies
can now be updated at every step and the lift can be replayed.
Old-gap transport is injective, also across exceptional steps. This
reconstructs the history and proves (1). Comparison with Stirling's
formula gives the fraction estimate. In particular for a fixed input
word the two split trees and finite local marks allow only exp(O(g))
histories in the entire rooted terminal-cut model, even without a
restriction on k.

A thinner superexponential construction is still possible above the
g/log g scale. Unrestricted simultaneous schedules need not admit
this chronological representation.
