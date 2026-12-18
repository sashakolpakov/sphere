# Simultaneous Schreier splices recover a whole tree of prefix products

Let $T$ be a fixed tree on $n$ labels, with its edges partitioned into $b$ nonempty matchings $E_s$. Write $g_s$ for the product of their transpositions. For every full cycle $q$ in whose circular order each separate $E_s$ is noncrossing, the following pure-pair action passes. Its size is $2bn$ sites. In particular, giving each edge its own matching allows all $(n-1)!$ full cycles with the same fixed tree; batching the matchings below gives $\exp(\Theta(n\log b))$ choices on $2bn$ sites.

Take $2b$ copies of the labels in the alternating phase order
$$
                   1,g_1,1,g_2,\ldots,1,g_b .
$$
Write $p_s$ for the indicated permutation at phase $s$. The mother generators act by $L(s,i)=(s+1,i)$ and $M(s,i)=(s,p_s q i)$. Moving from a reference $q$ to another $q$ therefore just splices the $M$ arrows by a single permutation applied on every phase. The $L,M,[L,M]$ first returns normally generate the stabilizer for every allowed choice.

## Why all the arc relations survive the simultaneous splice

Put $B=MLM^{-1}$. Its step from phase $s$ to $s+1$ acts by $p_{s+1}p_s^{-1}$ on labels, independently of $q$. The $(L,B^{-1})$ chart is connected since its changes contain all $g_s$, whose transpositions collectively follow every edge of $T$. More explicitly, the orbit of a label is closed under following any incident matching edge and is therefore the whole tree. Both rotations have $n$ cycles. Their product preserves the phases and has total transposition length $2\sum |E_s|=2n-2$. Hence their Euler sum is $2bn+2$. The connected link is planar.

By the [HNN polygon presentation](cutting-the-long-side-cycles-in-the-one-polygon-mother.md#return-groups-and-side-identifications) this gives the exact group on one generator $x_i$ per label with the positive cycle words of $q$ and $g_s q$ for every $s$. There is one vertex, so no tree edge needs contracting. The $q$ return says the ordered product around the circle is one. Assign a partial product to each gap immediately before a label, starting at a chosen base gap. Each chord $uv$ of $E_s$ redirects the two incoming arrows to $u,v$. The cycles of $g_s q$ are precisely the boundary readings of the regions formed by the disjoint chords between the corresponding gaps in the $q$ disk, with each crossed chord contributing the identity. A region with just one incident chord is a circular subarc word; its relation equates the products at that chord's two gaps. Remove the leaf region and replace its arc by this equality in the adjacent region word. The dual graph of the cut disk is a tree, so this proves equality of the gap products at both ends of every chord in the matching, also for noncommuting $x_i$. Across all phases these equalities include the whole tree $T$. Thus every gap product equals the base product and every $x_i$ is trivial.

## An intrinsically recoverable stock attaining the scale in $b$

Take a path on labels $0,\ldots,n-1$, with $n=mb$, $m\ge2$, $b\ge4$. Colour edge $i,i+1$ by $i\bmod b$. In each consecutive block of $b$ labels, keep its two ends in place and permute its interior arbitrarily; let $q$ read the resulting blocks consecutively. For each within-block edge colour, its chords lie in disjoint block intervals. The boundary-colour chords join consecutive block endpoints. Thus all these $((b-2)!)^m$ cyclic orders pass.

The phase function is intrinsically determined up to a cyclic translation by $L$ advancing its value and $M$ preserving it, since the action is transitive. A reading of one reference phase and transport by $L$ identifies the phase label sets. The reference returns recover $q$, and the others then recover $g_s$ by right division by $q$. The union of their transposition supports is the original path, which has only two possible numerical directions. Thus at most $4b$ named orders give one simultaneous conjugacy class. The [direct square transfer](four-tetrahedra-per-square-schreier-site.md), using $X=L,Y=M,R=L^{-1},S=L^{-1}M^{-1}L$, gives, for example,
$$
                        S_{8bn}\ \ge\ \frac{((b-2)!)^{n/b}}{384b}.
$$

For comparison, on any intrinsically rigid coloured tree every eligible $q$ can be encoded by marking the endpoints of each $E_s$ on its anonymous numerical $q$-circle and recording the noncrossing matching there. More generally this counts the cyclic orders up to automorphisms of the coloured tree. The endpoint subsets have total cardinality $2(n-1)$ across $bn$ slots and the matchings have at most $4^{n-1}$ choices. This gives $\exp(O(n\log(2b)))$ orders. The path construction attains that logarithmic scale. Dividing by $2bn$ leaves bounded rate on this realization. A sparse realization of the path stock using $o(n\log b)$ sites with bounded reading ambiguity on that scale would suffice for a superexponential sphere bound.

The [check](verify_multiway_tree_arc_splices.py) compares the planar Euler sums and simplifies both the polygon presentations and the original free-mother return presentations for two block splices.
