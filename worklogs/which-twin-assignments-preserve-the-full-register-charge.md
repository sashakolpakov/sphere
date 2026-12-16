# Which twin assignments preserve the full register charge?

Let $T$ be an ordered tree of active register keys. Use strict prefix and suffix records on bracketed runs at every fork, realized by placing at least one dummy position between consecutive active keys. Splitting every old leaf $x$ into a pair of leaves $x_0<x_1$ gives a refined active tree. Keep the separated-key layout also after refinement. Finite naming passes for dormant positions are charged to setup. All counts below concern the uncut cost before that fixed correction.

There is a computable preorder on the *visits* to each $x$ for which every isotone bit assignment $\beta$ satisfies the exact identity
$$
          n+K_{\rm twin}(w^\beta)=n+K_{\rm old}(w)
               +\sum_x \#\{\text{bit changes between successive genuine visits to }x\}.
$$
In particular the price of an admissible flip is one, with no factor for tree height. The conditions are sufficient; other assignments may enjoy the same price. This can be used in the [physical weighted-count criterion](counting-register-words-by-a-finite-weighted-automaton.md). A lower bound on the inventory of admissible assignments through arbitrarily many refinements would still be needed for the sphere bound.

## Computing the constraints on the original stream

Number the genuine occurrences of $x$ in chronological order within the key $x$. Carry these tags down the old computation. At a prefix record hit with previous record $d$, give its new virtual $d$ (if inserted) the tag of the **last** $d$ before the hit. At a suffix hit use the **first** $d$ after the hit. Both are within the bracketed run where the record is computed. Among all copies of $d$, a new insertion duplicates its immediately neighbouring tag in the relevant direction. If two insertions use one gap in the $d$-only list, chronological order must be checked. The prefix copy is for the run containing the previous $d$ and the suffix copy is for the run containing the next $d$. If these are different runs, the prefix copy precedes the suffix copy. If they are in the same maximum run, a prefix insertion after the earlier $d$ must first attain a larger key, whereas a suffix insertion before the later $d$ must leave a larger key towards $d$. The order of the two insertion gaps is consequently prefix then suffix: the first intervening key larger than $d$ is reached no later than the last such key is left. Reflect for minima. Two copies in the same scan direction cannot use different source tags in the same old $d$-gap. Thus the $d$-only tags in the new child list are its old tag sequence with adjacent duplicates. Projecting to the unique child containing $d$ keeps all these visits. By induction each $d$-only tag list is a stutter expansion of the genuine chronological indices.

At each fork and in each bracketed run, scan in both directions. Start with the first key as a running record, and open a new plateau at each strict improvement. For a plateau of value $x$, list the tags on all its occurrences of $x$, including its initial attainment and its last attainment before the next improvement or end of the run. For a maximum scan require both the first and last tag bits to be **at least** every listed bit. For a minimum scan require them to be **at most** every listed bit. Each such requirement is a directed relation between two genuine tags of the same key. Combine all forks and the two time directions, take the transitive closure, and, if desired, contract the mutually dependent tags. The resulting bit assignments are the isotone maps to $0<1$.

## Why the fine computation follows each old row

At an old fork, assume inductively that its fine input is exactly its old sequence with each tag $t$ replaced by the corresponding twin bit $\beta_t$. The child switch pattern is unchanged. In a maximum scan the running fine record, upon entry to an old plateau, is immediately the largest fine twin that will occur on that plateau. No equal-base visit can create an additional strict record. Immediately before an old improvement, the most recent occurrence of the previous record key has the correct maximal bit as well. If that key was the predecessor, there was no old virtual insertion, and none occurs in the fine stream. Otherwise the fine insertion occurs and has exactly the twin of the tag chosen by the last-occurrence rule. For minima and reversed time the proof uses the other inequalities and the corresponding nearest occurrence. Thus each emitted child list lifts the original tagged list exactly, and all old forks retain their literal switch and charged-record counts. At a new twin fork, both children are singletons, so only switches contribute. The tag stutter property gives precisely the formula.

## Explicit safe gaps and their inheritance

A simpler subfamily makes the bit constant on every plateau. Forbid every gap of the genuine $x$-tag sequence lying between the smallest and largest of its plateau tags. Call any other gap safe. The tag stutter property shows these spans form intervals. Choose the initial bit for each nonempty key and independently flip it at an arbitrary subset of its safe gaps. Every assignment satisfies the inequalities. For an old word with $b$ nonempty keys and $M$ safe gaps, the refined word inventory from this rule alone has conditional weighted sum
$$
                     2^b(1+z)^M z^{\,n+K_{\rm old}} .
$$
The refined word recovers the old word and assignments by projection, so different parent words give disjoint inventories.

For another strict-only refinement, consider two successive runs of bit $b$ in the genuine $x$-only bit list. They are separated by a nonempty run of $1-b$. The gap joining the last $x_b$ in the first run to the first $x_b$ in the second is safe in the next tree. At all old forks, a refined $x_b$ plateau can draw only from one old $x$ plateau, since the lift introduced no extra record. Such an old plateau lies entirely within one original safe component, hence inside one monochromatic run of the chosen assignment. At the new twin fork the two occurrences are in different runs by stutter preservation. Therefore all these gaps survive. A word with $k$ flips at a key gives at least $\max(k-1,0)$ guaranteed safe gaps for its next-generation twin keys together. The lower estimate does not force persistence of all $M$ gaps. In particular it gives no divergence by itself.

If, at a subsequent refinement, the two new keys inside each old twin child have *adjacent numerical positions*, then for a run confined to that child the open numerical bookend is empty. Thus the immediately preceding twin fork imposes no record inequalities at that step, irrespective of what happens at old forks. Its switch count is unchanged. This observation alone does not allow ignoring empty-bookend changes at other inherited forks; for the exact identity above the strict-only convention is required wherever records on an inherited fork are being coupled.

## An additive estimate for arbitrary twin flips

Now allow *all* binary assignments. At an old fork, run the fine computation and erase the bits on its **input** without removing repetitions. Its coarse input agrees with the original input up to stutter. Indeed, at each strict coarse improvement the old previous extremum is emitted whenever it differs from both gap endpoints. The fine scan also emits it in that case. Every additional projected fine marker is adjacent to its own base key, either the improved twin at a fine-only hit or the preceding key at a coarse hit. Thus fine and coarse child streams have the same sequence of maximal equal-key blocks. Induct down the tree.

In each bracketed run of each actual fine input, compute the prefix and suffix plateau decomposition on its **base** keys. A plateau of $x$ has a facing bit, the most extreme bit that occurs at $x$ on this plateau. Count one first defect $F$ if the first $x$ lacks that bit. Count one last defect $L$ if the last $x$ lacks that bit *and the plateau exits at a new coarse record*. Sum over all old forks and directions. Let $B$ be the number of switches in the original genuine $x$-only bit sequences, summed over $x$. Then
$$
 K_T(w)+B+F\ \le\ K_{\rm twin}(w^\beta)\ \le\ K_T(w)+B+F+2L.             \tag{1}
$$
Old-fork switches are invariant under projected stutter. Each first defect creates exactly one additional fine strict record because there are only two bits. The remaining cost is the number of bottom bit switches. Inserts can only increase that number in each $x$-only list.

For the upper bound, at a single old fork examine an $x$-only bit list before and after its virtual insertions. Temporarily replace every new prefix copy of $x$ by the bit of the closest $x$ before its hit in scan order, and use the reverse rule for suffix copies. This changes at most $L$ bits. In fact, at a fine-only improvement from one $x$ to its twin, all previous attainments had the same old bit. At a coarse exit from $x$, a mismatch requires a last defect. The replaced list is a stutter of the original bit list. To check order inside a gap between two consecutive input occurrences of $x$, two prefix copies, if present, have the same left-end bit and two suffix copies have the same right-end bit. A prefix copy may occur at a more-facing coarse key, or at the right-hand $x$ itself. In the first case its hit is the first more-facing key in the gap, and a suffix coarse exit hits the last such key. In the second case the gap has no more-facing coarse key. A suffix fine-only improvement at the left-hand $x$ would require the opposite strict ordering of the two endpoint bits. These cases place every prefix copy before every suffix copy in that gap. Prefix and suffix copies belonging to distinct runs have the same time order because their runs contain the respective gap endpoints. The initial and final gaps can use only their existing endpoint. Restoring the changed bits costs at most two switches per changed bit. Telescope the per-key switch counts down all old forks to obtain (1).

## Pricing every flip before the fine computation

The right side of (1) has a bound computable on the original input, with all the flips still free. For each $x$, number its genuine visits starting at zero. At each spatial node group its old word into maximal consecutive equal-key buckets. Each bucket will carry an interval of genuine occurrence indices of its own key. Initially assign to each bucket the full interval of its genuine visits. From a node to its children perform these operations.

1. For each directional bracketed-run plateau $P$ of key $x$, take the hull $I(P)=[l_P,r_P]$ of the input intervals over all its attaining $x$ buckets. Give it weight $c_P=3$ if it exits at a coarse record, and $c_P=1$ if it reaches the end of the directional scan.
2. Widen every attaining $x$ bucket by $I(P)$, and label the exiting coarse virtual $x$, if inserted, by $I(P)$. Compute **all** the $I(P)$ from the input intervals before widening. At the exit with no inserted virtual, the last attaining $x$ bucket has already received the hull.
3. Send the widened buckets and coarse virtuals to their old children in their original order. Take hulls when consecutive equal-key buckets merge.

Every fine letter in the bucket above an old bucket can be assigned a genuine source tag in its declared interval, of the same base and bit. The root assertion holds by construction. In a directional run a fine-only strict hit within $x$ can emit the former fine extremum next to the new $x$. Its source was an $x$ in that plateau. The receiving bucket was widened by its hull. At a coarse exit the previous fine extremum was also attained in the old plateau. Its copy goes either to the old virtual bucket or to the adjacent last attaining bucket when the coarse marker was invisible. Other letters keep their input tags. This proves the assertion at the child after merges and hence at every node by induction. It follows that either endpoint defect on $P$ requires two different genuine bits in $I(P)$.

Write $J_x$ for the gaps chosen for flips at key $x$, with $t$ denoting the gap immediately before tag $t$. Equations (1) and the interval construction give the deterministic bound
$$
 K_{\rm twin}-K_T\ \le\ \sum_x |J_x|+
       \sum_P c_P\,{\bf 1}\{J_{x(P)}\cap(l_P,r_P]\ne\varnothing\}.       \tag{2}
$$
There is no height multiplier in this formula. Its exposures are measured on the word, and many flips in a single exposed interval pay its weight only once.

For independent flip probability $p$, the expected cost increase is at most
$$
 p(n-b)+\sum_P c_P\big[1-(1-p)^{r_P-l_P}\big],
$$
where $b$ is the number of keys used. The conditional entropy increase at fixed starting bits is $(n-b)H(p)$. More generally the whole one-step weighted inventory in (2) admits a small exact recurrence. For a key with $m$ visits set $D_x(0)=1$ and, for $1\le t<m$, put
$$
 D_x(t)=z\sum_{0\le s<t}D_x(s)\,
       z^{\sum_{P\, :\, x(P)=x,\ s\le l_P<t\le r_P}c_P}.
$$
In a growing list of selected gaps the transition $s\to t$ pays the intervals containing $t$ and having their left end at least $s$. These are precisely the intervals hit for the first time at $t$. Allowing either initial bit for each nonempty key gives, for $0<z<1$,
$$
  \sum_\beta z^{K_{\rm twin}(w^\beta)-K_T(w)}
       \ \ge\ 2^b\prod_{x\text{ used}}\sum_{0\le t<m_x} D_x(t).         \tag{3}
$$
This transfer includes assignments that change the old charge, and permits correlated flips. To deduce divergence one would still need a multiscale family for which the gains in (3), or a sharper actual-charge inventory, accumulate at bounded cost per genuine visit.

### A harmonic number of available gaps suffices

For a gap $t$ of a used key, let $e(t)$ be the sum of $c_P$ over its containing intervals. Suppose a family at every height $h$ permits the next refinement to use any subset of at least $an/h$ gaps with $e(t)\le M$, with $a,M>0$ independent of $h$, and the property holds again on every chosen descendant. It suffices to require it on descendants of the prescribed subset size below. Start with input words of arbitrarily large length and bounded cost per visit. These assumptions would imply divergent bases. At stage $h$ choose $\lfloor n p_h\rfloor$ of the available gaps, where for large $h$
$$
             p_h=\frac{d}{h\log h(\log\log h)^2}
$$
with a fixed $d>0$. Equation (2) prices the whole stage by at most $(1+M)np_h$. The sum of these prices divided by $n$ is bounded uniformly in the final height. At each fixed height, after taking $n$ to infinity the recovered subsets supply at least $p_h\log(a/(hp_h))$ entropy per visit and stage. The sum diverges by comparison with $\sum_h 1/(h\log h\log\log h)$. One can fix the initial bits. Successive projections recover every subset, and the compiler's fixed-height setup is absorbed by the length limit. This criterion allows a vanishing density of bounded-exposure gaps. Its persistence hypothesis is unproved.

## Ordered fibres and the limitation of exact iteration

More generally give each old key $x$ a finite ordered tree $U_x$ of new keys and put an isotone ordered label, instead of a bit, on each genuine $x$ tag. Graft $U_x$ at the old leaf in the spatial order. The same endpoint inequalities make the running fine extremum equal to its first and last attained fine label at each old plateau. The entire proof of the old-fork lift therefore applies. Write $v_x$ for the genuine label sequence within key $x$. At the entrance to $U_x$ it is repeated according to the old tag stutters. Replacing a visit by adjacent equal copies preserves all switch and strict-record counts and preserves each child output up to stutter: distinct endpoints of a visible marker are reached at the same run boundaries and the scan sees the same previous extremum. Induction on a spatial tree gives invariance of $K_0$ under input stutter. Thus the full strict-only graft cost is exactly
$$
                     K_{\rm graft}=K_T(w)+\sum_x K_{U_x}(v_x).
$$

There is a limitation on using the exact bit formula indefinitely. Start from one fixed seed $T$, refine every leaf into twins at each stage, and use assignments satisfying the exact-lift criterion throughout. Every newly created twin fork has zero strict records. That equality persists under all later exact lifts. Hence, below each original key, all final forks have zero strict prefix and suffix records. The subtree receives a stutter expansion of its genuine fine labels: the coarse switch and record pattern is the same at every stage, and each reproduced virtual copy came from its nearest coarse-key tag through the same sequence of lifts. There are no virtual visits created in the new subtrees. Zero strict records in both directions mean that every bracketed run starts and ends at its facing extremum. This property and the switch count also hold on the genuine fibre word after undoing adjacent tag repetitions.

After simultaneous twin refinements the fibre trees are balanced. The [returning-extrema decoder](visit-entropy-at-a-returning-register-crossing.md) therefore prices the total logarithmic inventory of genuine fine words conditional on a fixed seed word by $O(n+\sum_x A(v_x)+g_{\rm final})$, with $A$ the number of switches. A polynomial allocation factor at fixed final alphabet size, or unary encodings of all these budgets, suffices when counting up to a total switch budget. This prevents divergence from refinements preserving all old counts exactly at every stage of a single fixed seed construction. A potentially stronger enrichment would allow some old forks to acquire new records and price the resulting virtual visits.

## A strict one-step rate increase

For the ordinary uncut cost, adjoining a *single new root sibling leaf* strictly increases the weighted language growth base. Let the old tree have $g$ keys, insert a new largest key $y$ into any set of $k$ of the $n$ gaps immediately preceding genuine letters, once per chosen gap. Use the old tree for the other root child. Erasing $y$ recovers the input and all placements. At the new root there are at most $2k$ switches and at most $2gk$ strict records. At most that many virtual visits are added to the old input. With the [edit constant $E_T$](counting-register-words-by-a-finite-weighted-automaton.md) for a single letter addition, the physical-statistic bound including genuine length is
$$
          n'+K_{T'}\le n+K_T + L_Tk,\qquad L_T=3+2g(1+E_T).
$$
Since $K_T\le n E_T$ by inserting from the empty word, the series $F_T$ over all input words satisfies for $0<z<1$
$$
 F_{T'}(z)\ \ge\ \sum_w z^{|w|+K_T(w)}(1+z^{L_T})^{|w|}
   \ \ge\ F_T\!\left(z(1+z^{L_T})^{1/(1+E_T)}\right).
$$
The positive $b$ with $b(1+b^{L_T})^{1/(1+E_T)}=r_T$ is strictly smaller than $r_T$. Testing $z>b$ shows $r_{T'}\le b$. The all-label constraint costs a fixed naming pass and has the same radius. If placements are restricted to gaps between two consecutive visits to the old maximum key, its bracketed runs begin and end at that maximum. No records or virtuals are produced, and the exact cost increment is three per insertion (choose interior gaps). Neither strict increase of these finite-tree bases nor exact pricing of those selected gaps proves divergence: successive single siblings give combs, whose rates are [uniformly bounded](decoding-register-words-along-an-extreme-spine.md).

The [refinement verifier](verify_charge_preserving_twins.py) computes the preorders and compares against independently compiled fine streams. It checked 4,773 exact charge-preserving refinements, including 448 assignments that genuinely varied within a plateau, as well as the safe-gap inheritance rule. For 240 unrestricted assignments it checked (1), the individual interval support test on every fine plateau and (2). These inputs had 2,183 endpoint defects and 139 additional bottom switches beyond the genuine flips. Direct enumeration verified the recurrence in (3) for 100 finite interval collections at $z=2/3$.
