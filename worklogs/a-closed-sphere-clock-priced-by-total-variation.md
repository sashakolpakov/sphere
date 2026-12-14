# A closed sphere recording a word at the cost of its total variation

Let $b=(b_0,\ldots,b_{p-1})$ be any word in $\{0,\ldots,q-1\}$, with $p\ge2$ and $q\ge1$. There is a closed, face-paired triangulation of $S^3$ with a single flagged tetrahedron from which the entire word is recovered. Its number of tetrahedra is exactly

$$
 N(b)=10p+3q+2+2\sum_{i=1}^{p-1}|b_i-b_{i-1}|.
$$

In particular a monotone word of length $p$ through $q$ arbitrarily distant clock positions costs $O(p+q)$ in the full sphere. The flag costs at most $24N$ possible readings of one unmarked sphere with $N$ tetrahedra. This gives a spatially ordered chronological register with no disk partners to guess. [Native closed-sphere verifier and single-flag decoder](verify_variation_priced_clock_sphere.py)

## Shared pulls across consecutive slots

Take the simplicial join of the spatial circle $g_0,g_1,\ldots,g_p,g_0$ and the temporal circle $H,T_0,\ldots,T_{q-1},K,U,V,H$. This is $S^1*S^1\cong S^3$. The spatial slot $i$ is the edge $e_i=g_i g_{i+1}$. Leave the closing edge $g_pg_0$ untouched during every operation. In particular a run of all $p$ sampled edges is still a path with distinct endpoints.

In increasing order of $s=1,\ldots,q-1$, take each maximal consecutive run of slots with $b_i\ge s$. Write $P$ for its spatial path. Replace $P*(H,T_{s-1},T_s)$ by its pull from $H$, where the parentheses denote a two-edge path. Each edge of $P$ already has the layer $H T_{s-1}$, by the preceding pull or the initial join. All edges in this run lie in one component at the preceding threshold and their shared faces agree. The $T_{s-1}T_s$ layer is still original. Hence the indicated tetrahedra form exactly the path join with the stated boundary. The new triangulation cones $H$ to the boundary disk opposite it and is relative to the entire old boundary. For a run of $r$ edges the replacement consists of the $r$ tetrahedra $H e_i T_s$ and the two tetrahedra $H g T_{s-1} T_s$ at the end guards $g$. It replaces $2r$ tetrahedra by $r+2$. Different runs have disjoint interiors.

In decreasing order of $s=q-1,\ldots,1$, do the reflected operation from $K$ on each maximal run with $b_i<s$. Its active path in time is $(K,T_s,T_{s-1})$. No prefix pull consumed the $T_{s-1}T_s$ layer of these slots. The same face check applies. For each sampled edge $e_i$, the only remaining link directions, in cyclic order, are $H,T_{b_i},K,U,V$. The two end-guard tetrahedra of a pull contain just one spatial guard, so add no further direction at a sampled edge. Bisect each $e_i$ at a fresh vertex $M_i$. The degree is five at the instant of every bisection because no tetrahedron contains two different sampled edges. All replacements preserve the PL homeomorphism type. Parallel true edges or faces that result from separate pulls are retained as distinct incidences.

## Size and readout

The initial join has $(p+1)(q+4)$ tetrahedra. At a given threshold every slot belongs to exactly one of the two sweeps. Thus the sum of run lengths over all pulls is $p(q-1)$. The number of runs at threshold $s$, counting both values of the predicate $b_i\ge s$, is one plus the number of transitions of that predicate between consecutive slots. Summing this identity over the thresholds counts each height change exactly once per level crossed. The total number of pulls is therefore $q-1+\sum_i|b_i-b_{i-1}|$. Each pull changes the count by $2-r$, and the bisections add $5p$. Substitution gives the formula above, including $q=1$.

The tetrahedron on $g_p,g_0,U,V$ survives. Flag its four corners in this order. At its edge $UV$, start the link at $g_0$ and traverse away from $g_p$. The directions are $g_0,M_0,g_1,M_1,\ldots,M_{p-1},g_p$. The closing edge $g_pg_0$ has its full original temporal link. Starting at $V$ away from $U$ gives $V,H,T_0,\ldots,T_{q-1},K,U$. The midpoint $M_i$ is joined to precisely one member of the indexed list, namely $T_{b_i}$. These two true edge links of the flagged tetrahedron determine $p,q$ and the word. Any stock of $A$ words with $N(b)\le n$ consequently gives at least $A/(24n)$ unmarked spheres through size $n$.

## Where this helps the lower bound

The independent-pointer handlebody charges the lag from each firing time back to its selected clock point. The variation formula instead permits a group of spatial neighbours to share the entire sweep to a distant time. Repeated heights contribute nothing to the variation term. A complete monotone schedule can thus be installed in a genuine sphere for linear cost, with both sequences readable from the same flag. [Independent spatial and firing records](independent-earlier-time-pointers-on-an-ordered-packet-bank.md) · [Two earlier times on one side of a local cut](two-chosen-time-ports-on-one-passive-midpoint-shore.md)

For this single ordered alphabet, a word of variation $v$ is specified by its first height, the signs of its successive differences, and a weak composition of $v$ into $p-1$ parts. At most $q\,2^{p-1}\binom{v+p-2}{p-2}$ words have that variation. Their logarithm is $O(p+q+v)$, also when $p,q,v$ vary under the displayed size bound. A use for the register in a superexponential construction is to name one bank of a second independently permuted family. Its own size estimate covers a passive path join with an untouched closing sector. A combined construction still has to preserve the incidence between that register and the independently chosen active site in the final sphere.
