# Stable card adjacencies in successor routing

Give an occurrence of a native lookup direction $b$ a new label every time an ordinary query visits it. Each nonempty daughter receives its own label. Untouched cards keep their labels at transfers between historical owners. In the all-successor rule let a gate be the list of $b$ children promoted from the far copy of **one** donor to the newborn owner. Join two card labels in the co-sweep graph if they are consecutive in rank order in at least one such gate. Count repeated sweeps of the same pair as a single undirected edge. Newly adjacent children juxtaposed by the newborn owner enter the graph only if a later gate transfers them together.

The graph has $O(n+\Lambda)$ vertices and edges. There are $O(n+\Lambda)$ labels, by the exact ordinary route count. In each visited donor list one path child is retired. The remaining prefix and suffix keep their internal order and move as whole portions, and each surviving daughter of the retired child has a fresh label. Portions from different donors do not interleave because the deeper donor lies in the selected interval of the shallower one. So only the ends of $O(1+\lambda_{\rm in}(q))$ portions can start or end a sibling adjacency at query $q$. Each new edge of the co-sweep graph is among these lifetime adjacencies, including ones created earlier in the newborn list. [Proof of the path and list identities](visible-predecessor-far-routing.md)

The co-sweep graph can contain cycles even when every input point has at most two incoming and two outgoing empty increasing pairs. In the bounded construction of height four with seed 6, the following seven actual card labels trace a cycle. A label is specified by the zero-based stage of its first promotion and its lowest and highest surviving rank at that stage. In cyclic order the labels are

    (410,1042,1097), (332,785,1015), (269,735,761), (539,805,927),
    (644,975,1181), (644,1243,1343), (871,1136,1181).

The directed display order only specifies how to follow the undirected cycle. The seven edge witnesses, written as (sweep stage, queried rank, donor birth stage), are

    (410,668,332), (332,667,269), (539,670,478), (644,671,539),
    (645,735,644), (871,1011,870), (1039,1012,871).

The aligned construction of height four with seed 1 likewise gives a seven-cycle, closing at stage 1269 with rank 575. The checker follows distinct actual model nodes across transfers and uses the ordered chunks that the successor implementation attaches to the new owner. It checks the ordinary route and the separate leading and terminal chunks when extracting each donor gate. [Cycle verifier](verify_coswept_card_cycles.py) and [input-family definitions](increasing-packets-with-linear-funnel.md)

Consequently the history of all co-swept cards cannot in general be decomposed as balls glued only along the edges of a forest by this adjacency argument. The linear adjacency count prices the number of possible interfaces. Their physical lengths, possible cost of opening cycles, and a relative filling preserving marked boundaries require separate estimates.


A deletion-minimal replay extracted by standardizing a subword of the aligned input uses nineteen ranks:

    2,8,1,10,14,3,16,4,5,11,0,17,6,7,9,12,13,15,18.

Its first seventeen writes already close a six-cycle. The last two ranks are still available as targets at that time. In cyclic order its six joint promotions have (stage,query,donor stage)

    (9,11,8), (8,5,7), (7,4,5), (13,7,12), (13,7,12), (16,13,15).

Two consecutive edges here come from three cards of one gate. The checker verifies that deleting any one rank and standardizing the remainder removes all cycles for this word. This local minimality does not assert minimal length across all permutations.

## Frozen cohorts and the price of large joins

Fix one instant and select $m$ labels then alive. For each choose a representative target rank in its current support (different nested labels may choose the same rank). Retain this list of representatives even after labels die. Each fixed label keeps the same target support until its retirement. If a pivot $x$ cuts through that support the label retires. Every untouched fixed label wholly to the right of $x$ ends the write below an owner with birth rank at least $x$. Indeed the paths to its targets start with the new $x$ frame, and the surviving older frames below it all have larger birth rank. A later change of its immediate owner only increases that rank. It can therefore never subsequently share an owner with a card wholly left of $x$, whose owner must be strictly below all its target ranks.

Call a pivot a proper split for the frozen sample if a single old list contains surviving sample cards on both sides. Its rank lies strictly between the minimum and maximum sample representatives. Charge it to the interval $(a,b]$ in the sorted list of distinct original representatives containing it. If a previous pivot lay in this same interval, any currently surviving witnesses on opposite sides also lay on opposite sides of that previous pivot. A witness whose support contained the old pivot retired then. The global separator just proved prevents the surviving witnesses from sharing a list now. Thus at most $m-1$ pivot times properly split this fixed sample. The use of a half-open interval handles pivots equal to an unrelated sample representative; a card carrying that queried rank cannot survive the pivot.

In the bounded-incidence family a pivot touches at most two historical owner lists. Hence all proper split operations on the frozen sample number $O(m)$. Counting nonempty sampled lists, a join of two or more portions carrying old sampled labels from distinct split components reduces this count by at least one per binary join. Births after the snapshot are excluded and sampled retirements cannot increase the count. There are $O(m)$ such joins over the entire remaining history. If each frozen label is sampled independently with probability $1/d$, a join with at least $d$ surviving *snapshot* labels in each of two different incoming portions has probability at least $(1-e^{-1})^2$ of being counted. For $M$ total labels present at the snapshot, the expected number the filtered history exposes is $O(M/d)$; equivalently the unfiltered number of joins with those old-cohort widths is $O(M/d)$. The statement with this rate uses one common snapshot. A newly born right-hand card can cross a pivot that predates its birth, so the argument does not by itself sum over staggered births.
