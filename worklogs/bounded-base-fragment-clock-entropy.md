# All variable entropy can be confined to bounded base fragments

Use the complementary family with B=2^h bases and h original slots per base, and put n=Bh. The unrestricted family has M=(h!)^(B/2) arrays. Either equal/opposite spatial-sibling restriction has M=(h!)^(B/4). The discussion below uses the smaller latter count, so it applies to both. Gates include the forced final pivots; there are n/2 gates, each consuming two slots. Correlated gate choices do not affect the counting argument.

For a query at slot x of base b, let L(b,x) be its unqueried original-base interval size. Its interval is a subtree in the ordered base query forest. For a fixed positive integer K and h>K, write T_K for the number of nodes with L>K. The [exact interval distribution](complementary-base-interval-traffic.md) gives

    E T_K = B [2(h+1)/(K+2) - 1] <= 2n/(K+2).

This counts actual queries, rather than lengths of current mixed packets. Let Q=sum L and P=sum log(2+L). Their proved means are O(n log h) and O(n).

## Fix a cheap forest, then forget all its large-node clocks

Markov's inequality and the union bound leave at least M/4 arrays satisfying simultaneously

    Q <= 4 E Q,    P <= 4 E P,    T_K <= 4 E T_K <= 8n/(K+2).

All three quantities depend only on the ordered base query forest. There are at most 4^n forest profiles, since fixed inorder slot labels are determined by each ordered binary shape. One fixed profile F therefore supports at least M/(4*4^n) such arrays. In particular every array in that class has the same set J_K of large-interval nodes, with |J_K|=T_K.

The [height-clock inverse](fixed-base-forest-and-variable-clock.md) reconstructs the whole complementary array from its selected height at every original slot. If only the heights on J_K are omitted, each remaining record has at most h^T_K completions. Consequently the number of distinct partial clocks on nodes with L<=K is at least

    M / (4*4^n*h^T_K).

Using log(h!) >= h log h - h and the restricted family count gives

    log(number of partial clocks)
      >= [1/4 - 8/(K+2)] n log h - O(n).

For example K=64 leaves a coefficient larger than 1/8. Thus the required sphere readout may omit ALL clock labels at intervals larger than 64 and still distinguish exp(Omega(n log h)) inputs. Equivalently, a further pigeonhole fixes those omitted heights for an equally large subfamily. The original-base identities of the retained nodes must still be recoverable.

## A subfamily whose free gate choices both concern bounded fragments

The same reduction can be applied to the program instructions, not just its final record. In the fixed-forest family label a gate bad when either of its two selected slots has L>K. There are at most T_K bad gates. The set of bad gate addresses has at most 2^(n/2) possibilities: these are the usual fixed spatial-node and temporal-prefix addresses of the complementary program. Given that set, its pivot instructions have at most h^T_K possibilities. This bound allows dependent or forced gates and simply overcounts them.

Pigeonhole by both the bad gate set and its pivot instructions. A single choice leaves at least

    M / (4*4^n*2^(n/2)*h^T_K)

arrays. At every unlisted gate, BOTH queried original-base intervals have size at most K in every retained array. At every listed gate the pivot offset is fixed. The incoming packets and the source identities at a listed gate can still depend on earlier free instructions; freezing offsets does not freeze its entire geometric chart.

One may additionally fix the heights of all nodes in J_K, losing another factor at most h^T_K. Then the clock restricted to the small nodes is an exact inverse on the retained subfamily. Its logarithmic size is at least

    [1/4 - 16/(K+2)] n log h - O(n).

Taking K=128 leaves coefficient 33/260 > 1/8. We have therefore obtained one common cheap ordered base forest, one fixed list of large-fragment gate offsets, and one fixed list of large-node heights, with exp(Omega(n log h)) residual arrays whose variable gate instructions always select two bounded-size original-base fragments. This is an all-size entropy result; it uses no numerical growth fit.

## One prescribed clock per bounded subtree is already enough

Remove the T_K large nodes from the fixed base forest. The remaining components are exactly its maximal subtrees of size at most K. Every component root is either an old base root or a child of a removed node, so there are at most B+2T_K components. Each component has at most K slots.

Give every slot its inorder rank within its component, between 1 and K, and partition the small slots into the K rank classes. A class has at most one node in any component. Let A be the retained subfamily from the preceding section, with all large-node heights fixed. Its complete small-node clock is injective. Let R_i be the set of possible partial height records on the i-th class. Since the combined projections still identify an array,

    |A| <= product_(i=1)^K |R_i|.

For at least one fixed rank i, log|R_i| >= log|A|/K. At K=128 this is still Omega(n log h). Thus one may choose a predetermined station in each of some bounded subtrees, retain only the selected station's height, and discard every other clock. There is at most one such station per subtree, and its local rank is the same in all selected components. This is a partial-record count; it does not assert that one can freeze all omitted clocks at the same cost. An exact sphere readout of these partial records is enough for the lower bound.

As before, the record includes the original base/slot associations inherited from F. Forgetting how the bounded components belong to their bases is not licensed by the projection inequality. In particular the inequality supplies a possible one-use reference policy, not material paths between those components and the old bases.

## What this changes geometrically

The retained family still needs a sphere carrier and an inverse for the original base association and retained clock heights. A fixed finite palette encoding that inverse costs exp(O(N)); forgetting the external base frame has the existing exponential inverse cost. Neither operation would erase the displayed entropy at N=O(n), or at N=o(n log h).

The bounded-fragment restriction does not bound the full incoming packet length, the length of an old owner route, or the cost of preserving a reference through an unrecorded cut. In particular a fourteen-face live child ball cannot acquire missing exterior incidences from this counting argument. The reduction instead removes the obligation to record arbitrarily wide original-base queries. It permits an induction to spend its persistent clock records only on the uniformly bounded intervals, while using the known fixed forest as its local reference plan.

The upper-counting agent independently audited the exact tail, the fixed gate-address inventory, the two h^T_K losses and the coefficient 33/260. No independence between gates or bases is used in the pigeonhole steps.
