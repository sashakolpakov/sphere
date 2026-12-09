# Terminal promotion credit in the weighted-median routing problem

This note concerns the actual unmarked, far-list policy in
[weighted-median consolidation](weighted-median-consolidation-of-the-newborn-far-list.md).
It is a cost identity and a choice of input law, not a traffic bound.
All depths are numbers of lookup edges; ordinary fan cost additionally
has two sectors per query. Start after the fixed first query at rank zero,
so the working root has no native target payload.

## The negative term omitted by the one-target inequality

Just before a query q, let D be its depth, v its terminal lookup node,
and m the number of pending keys in v's complete subtree. In particular
m includes v's old children, not just the consecutive native gap that
contains q. We have D>=1. Let Phi be the sum of depths of all pending
keys. In the temporary accounting partition used in the median note,
all children of the newborn far list are regarded as separate root
slots before their weighted-median consolidation.

Every key y in the old subtree of v, other than q, lies in one of the
two detached terminal copies. All old children of v lie wholly on one
side of q because q is in v's native gap. Their internal routes are
unchanged. Each nonempty terminal copy is a root child after header
normalization. Therefore the depth of every such y drops by exactly
D-1 before consolidation. The queried q itself removes D from Phi.
For every other surviving key the same accounting partition preserves
or shortens its route; in particular, the temporary promotion of the
far-list children removes the far wrapper rather than adding depth.

Write m_j for the child masses in the newborn far list and a_j for the
number of other old children above child j in its final median tree.
Define A=sum_j m_j a_j, or A=0 for an empty far list. Consolidation
increases the accounting partition's total depth by exactly A. Hence

    Phi_after - Phi_before <= -D - (D-1)(m-1) + A
                            = -1 - (D-1)m + A.

With M=sum_j m_j, the median property also gives

    A <= sum_j m_j log_2(M/m_j).

Summing until all targets have been queried proves

    sum_q D_q + sum_q (D_q-1)(m_q-1)
        <= Phi_start + sum_q A_q.

The positive promotion credit matters: replacing it by the weaker
statement that routes never lengthen during the split discards the
benefit of accessing a node with a large remaining subtree. Neither
the displayed entropy bound on A nor the O(k) number of median links
currently bounds their weighted sum at the required scale. One link
can affect many pending targets.

## A factorial input family with an exact conditional query law

On the k-1 ranks above the initial dummy rank zero, fix a recursively
middle-split Cartesian tree. Allow all linear extensions in which each
node is queried after its parent. If s_u is the original subtree size,
their number is

    (k-1)! / product_u s_u = (k-1)! exp(-O(k)).

The product formula follows by interleaving the two child extensions;
the balanced shape gives sum_u log s_u=O(k). This is the same elementary
entropy argument as in
[balanced leaf priorities](balanced-leaf-priority-entropy.md), here
applied to the entire ordered lookup input. It places no level-by-level
restriction on those interleavings.

Conditioned on any observed prefix, the unqueried Cartesian forest
consists of the current native gaps. A gap G is exactly the descendant
subtree of its next available query, and has some size g_G. The number
of completions that next query its root is g_G/n times the total number
of completions, where n is the number of pending keys. This follows
either by the forest version of the same product formula or by counting
interleavings of its component extensions. The conditional law remains
valid when the routing state is a deterministic function of the prefix.

Let D_G be the common depth of all keys in gap G, and m_G the complete
lookup-subtree mass at its native node. Then

    E[D_next | prefix] = (1/n) sum_G g_G D_G = Phi/n,

and the preceding one-step inequality implies

    E[Phi_after-Phi_before | prefix]
      <= -1 - (1/n) sum_G g_G m_G (D_G-1)
         + E[A_next | prefix].

The native query bisects G, and its two possible new native gaps are
the original child subtrees. This law supplies an entropy-rich test
family and an exact drift expression. It does not identify m_G with
g_G: imported lookup children may make them very different. It also
does not show that median joining costs are dominated by the displayed
negative term. That comparison, or another global estimate, is still
needed for a superexponential sphere lower bound.

Root checked the one-step inequality directly against the implemented
MedianRouting recurrence on the existing eighteen-query physical
fixture's order and on one sixty-four-query balanced-heap extension.
All eighty post-initial inequalities passed; twenty-six had a strictly
positive terminal-subtree credit. The joining term was measured as the
actual depth-sum change in consolidation plus the temporarily removed
far-wrapper mass. This is a recurrence check, not a growth experiment
or an asymptotic estimate.

The inverse agent independently audited the all-size argument. In
particular, children imported on both sides of a median node do not
invalidate the terminal credit: the query is in its native gap, so
each child remains wholly on one side and retains its internal route.
The agent also checked the telescoping identity and the conditional
g_G/n law for uniform heap extensions, including the distinction
between native gap mass g_G and complete terminal mass m_G. The
geometry agent independently confirmed the terminal-credit argument.
