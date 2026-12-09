# A cheap biased release with a small upper remainder

Use the fixed search order in [right-skewed native gaps](right-skewed-native-gaps-and-maximum-releases.md), with an integer parameter t>=2 and n ordinary keys. Each live native gap G is a whole unqueried subtree. Its only eligible key is its fixed root z_G, and its right daughter has at most |G|/t keys. Keep the maximum sentinel separate, with zero ordinary mass until the final write.

Let T be an intact routing subtree containing M>0 ordinary keys. Its live native gaps are disjoint and totally ordered by rank, and T contains each of these gaps whole. Starting at the right end, take the smallest suffix of gaps whose total mass A is at least M/t. Choose a gap in this suffix with probability |G|/A and query its prescribed root.

Two estimates hold for every state, without averaging over prior queries.

1. Relative to the usual mass-weighted choice |G|/M inside T, the likelihood ratio of every possible outcome is M/A<=t.
2. For every chosen root z, fewer than 2M/t keys of T remain above z. The mass in gaps strictly to the right of the leftmost included gap is less than M/t, by minimality of the suffix. The same bound holds for the gaps to the right of any chosen gap. Within the chosen gap the only keys above z lie in its fixed right daughter, of mass at most |G|/t<=M/t.

The integer floor in the right-child rule only improves the second estimate. A gap may be much larger than M/t; its whole mass is included in the sampling distribution, while its root still leaves only a small right daughter. Choosing a specified extreme eligible key instead could have likelihood ratio M/|G_rightmost|, with no bound by t.

## Pending first-hit blocks

Use the [consecutive-block policy](frozen-block-first-hits-and-disjoint-intervals.md), with maximum block width at least eight and a heaviest child as the initial guard. At entry to T, the decision to use the suffix rule must depend only on the revealed descent prefix and current state, before choosing a descendant gap. For this one descent, ignore pending block restrictions strictly inside T. At every such block actually hit, replace its optional guard by the child that was selected, request the parent and child anchors, and clear that block. The mandatory former-spine designations remain in force. An unused original optional guard can be withdrawn because its entire block was still virgin.

Constraints above T still use their ordinary normalized mass factors. There is no extra factor for the overridden descendants: the single gap choice inside T already describes their joint selection. Their chronological first-hit property remains valid because the realized child was intact before this query. Their original greatest-mass comparison need not survive. Unlike an exact maximum descent, the realized child need not be rightmost in its block. All targets to the right of the selected query in every overridden block are nevertheless contained in the same upper remainder of T from estimate 2; nested blocks do not multiply its cardinality at this write.

## Factorial entropy even with one biased release per query

Allow at most one such overriding descent in each ordinary write. All unaffected heaviest-guard constraints have total log likelihood cost at most the sum of their actual block widths. The deterministic block accounting bounds this sum, the number of landmarks, and the total side-slot supply by Cn for an absolute constant C. These counts do not require the realized guard to be the heaviest: each block still requests at most two landmarks once. Overrides therefore preserve the same deterministic budget.

The uniform heap-extension distribution has at least

    (n+1)n!/(4t)^n

orders. Outside the overriding descents the normalized constraint factors contribute at most exp(Cn), and the overriding descents together contribute at most t^n. Thus every generated order has probability at most

    exp(Cn) t^n / (# heap extensions),

and the generator's support has size at least

    (n+1)n! / ((4 exp(C)) t^2)^n.

For t=ceil(n^epsilon), 0<epsilon<1/2 fixed, this is exp((1-2epsilon)n log n-O(n)). The same bound, up to a factor two, applies to any event with generated probability at least one half. Hence a mean physical fan-cost estimate o(n log^2 n), with the existing linear landmark budget and valid archive interfaces, would still suffice for the desired superexponential uncoloured sphere count under this substantially biased distribution.

## What the small-remainder estimate does not imply

Successive released subtrees containing one key need not be nested. A later release can wrap the key in a larger cohort. Therefore a factor-t bound on each individual upper remainder does not yet yield log_t n exceptions per key or a bound on total fan traffic. Likewise, one write can encounter several old interfaces even when its exceptional target set is counted only once. A persistence rule for the cohorts, or an explicit charge for those changes, is still needed. The statement above is a sampling and entropy lemma, not a bound on tetrahedra.

## Upper remainders at every entered gate

Several actual subtree gates on the same descent can all require the upper-remainder bound relative to their **own full masses**. At each gate decide whether to apply its quota from the state and the descent prefix, before any further child choice. Let \(S\) be the currently allowed set of whole native gaps in this gate \(T\). At the first quota \(S\) is all of \(T\). Below an earlier quota the intersection of its allowed suffix with the subtree reached is a nonempty suffix of that subtree's gap list, possibly its whole list. At \(T\) form its usual upper suffix \(A_T\) of full mass at least \(|T|/t\) and replace \(S\) by \(S\cap A_T\). The two suffixes of this one list are comparable by inclusion. If \(A_T\) is the shorter, then \(|A_T|\ge |T|/t\ge |S|/t\); otherwise all of \(S\) survives. Here absolute value counts ordinary keys, not gaps.

Continue descending through each child with probability proportional to its remaining gap mass. An intersection step contributes the single probability-density factor \(|S|/|S\cap A_T|\le t\). Ordinary child choices in between telescope using the restricted masses. At every further quota the same argument applies. After the first quota, virgin block constraints physically below its entry are overridden to their realized children on this descent, as above; this convention includes a virtual block below that entry even if its target support equals the whole subtree. Constraints honored before the first quota retain their ordinary width charges. No heaviest-child requirement is simultaneously imposed on a possibly disjoint restricted suffix.

The chosen gap lies in \(A_T\) for *every* quota gate on the final route, so fewer than \(2|T|/t\) keys of each such gate lie above the prescribed query root. If there are at most \(R\) quota applications over a full execution, the extra likelihood factor is at most \(t^R\), regardless of how many occur on one route. The support bound becomes
\[
\frac{(n+1)n!}{(4t)^n\,\exp(C_0n)\,t^{R_{\max}}}
\]
when all unaffected ordinary width charges total at most \(C_0n\). In the original forward block model, restricting these quotas to the first traversal of previously counted, one-use gates gives \(R_{\max}\le C_1 n\) for an absolute \(C_1\). For \(t=\lceil n^\epsilon\rceil\), \(\epsilon<1/(C_1+1)\), this retains \(\exp((1-(C_1+1)\epsilon)n\log n-O(n))\) orders. A changed carrier that creates extra gates, or a rule that fires repeatedly at one gate, must establish its own \(R_{\max}\). Simultaneous control at nested gates on one write does not make the cohorts from different writes nested.
