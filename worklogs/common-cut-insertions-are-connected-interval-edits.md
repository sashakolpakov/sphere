# Counting arbitrary common-cut insertions by the added width

In the [positive interval substitution](all-packet-orders-via-positive-interval-substitutions.md), let the target interval just before a common source and target cut be $a$. The source interval starting at that cut can be any $p$. Let $b$ immediately follow $a$ in source order, with $b\ne p$. Extend $a$ across the old source interval of $b$ and move $b$ to the new sites inserted before $p$. This permits a nonadjacent source relocation, and successive moves may use any common cuts.

Starting from the unit exchanges with noncrossing marked return, the number of distinct normalized packet orders so obtained at width $N$ is at most $C^N$ for an absolute $C$. The assertion covers all schedules, including repeated use of one cut and moves whose winners have previously moved as losers. On these seeds the physical width equals the [retained width on marked orbits](normal-generation-on-the-marked-orbits-of-an-interval-exchange.md).

## One new site is one connected edit

Let $Z$ be the numerical successor and $K$ the slot permutation of the exchange. Use their directed graph on the sites, with distinct ports for the incoming and outgoing ends of the two colours. Let $v$ be the last old source site of the winner $a$. Its numerical successor $x=Z(v)$ is the first site of the loser $b$. Its image $w=K(v)$ is the last target site of $a$. Thus the cut is $Z(w)$.

Insert a new site $y$ simultaneously into the two arrows

$$
x\ \longrightarrow\ K(x),\qquad w\ \longrightarrow\ Z(w)
$$

of colours $K$ and $Z$, respectively. All old sites keep their previous cyclic orders in both permutations. The two edited tails are reached from $v$ in one step, so the edit has bounded connected support. Possible coincidences among the tails, heads and $v$ only change which of finitely many rules is used.

Repeat with the old $x$ as the next $v$. Its $K$-image is now $y$, the end of the newly inserted part of target $a$. As long as there are still old sites of $b$ to process, its numerical successor is the next such site: no insertion took place in the interior of the old source interval of $b$. If $b$ has width $\ell$, these $\ell$ edits append $\ell$ sites to target $a$, in order. Each old $b$-site now maps to its corresponding new site, which maps in turn to the old $K$-image. Every other old arrow of $K$ is unchanged. These are exactly the translations of the enlarged source interval $a$ and the moved source interval $b$. Each marked return through an old $b$-site replaces $t_b$ by $t_a t_b$. The full $K$-orbit structure changes only by subdivisions, so unit seeds never acquire an orbit missing the target starts.

## The endpoint count

Each edit belongs to one fixed finite graph grammar: include $v,x,w$ and the two old target vertices in the left side, retain all attachment ports and include every coincidence pattern. Every left side is connected. A history from $k$ unit sites to width $N$ has exactly $N-k$ edits. The connected graph-grammar theorem therefore bounds the number of possible final pairs $(Z,K)$ from one seed by $\exp(O(N))$. This counts endpoints over all choices of where to apply each rule. [Sleator, Tarjan and Thurston, Theorem 2.3](https://www.cs.cmu.edu/~sleator/papers/evolving-structures.pdf#page=5)

On a fixed numbered unit circle the exchange is its own marked first return. There are at most $\mathrm{Cat}(k)$ noncrossing seeds. From a final port graph, mark the starts of the target intervals in at most $2^N$ ways. Their preimages under $K$ give the source starts. The two circular orders and their matching then follow from $Z$ and $K$, with at most $N^2$ choices even if two origins are specified. Summing the possible seed sizes $k\le N$ leaves the stated exponential bound. The argument also applies to inverse edits interchanging the two interval orders, since exchanging $K$ with $K^{-1}$ only reverses the roles of its ports.

The count extends to a family of seeds with arbitrarily many sites on unmarked orbits if the seeds restricted to the marked orbits have exponential inventory in their retained width $M_0$. Throughout a history track the descendants of the seed orbits meeting the target starts. Every inserted site inherits the orbit of the old loser site whose arrow it subdivides, so these are exactly the marked orbits at the end. Restrict the two interval partitions to this union at every stage. The target starts all survive, as do their preimages, the source starts. Each source interval and its paired target then retain the same ordered subset of offsets. The move absorbs exactly the retained old sites of $b$ into $a$ and creates their new copies at the same retained common cut. It is therefore the same move on the restricted lists. The total number of connected edits is the final retained width $M$ minus $M_0$, yielding an exponential count in $M$ independently of the discarded sites.

More generally, suppose all sites outside the target starts in a final exchange can be deleted by reversing these connected edits, until the two remaining permutations are the numerical order of the starts and their noncrossing first return. The same bound applies to that class. At the initial deletion stage each nonstart $y$ is the end of a commuting square: its preimage $x=K^{-1}y$ is a source interior, so with $v=Z^{-1}x$ one has $ZK(v)=KZ(v)=y$. Existence of a full deletion sequence is an additional hypothesis. The theorem counts the substitution and deletion classes; it leaves other width-three and larger witnesses available.

The [local replay](verify_common_cut_interval_edits.py) compares the two permutation rows after each block relocation with the connected edits, and checks the new return words by direct substitution.
