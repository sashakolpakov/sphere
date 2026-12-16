# Absorbing the inherited prefix on a tree of contiguous time runs

For the [single varying bin](four-pivot-registered-packets-and-permutation-prefixes.md), all main query rows can carry **at most one final reference** to their ordered permutation prefix. There are at most $2k-2$ new definitions for a permutation on $k$ bin labels. Each definition still contains one literal frozen word. The resulting bound is
\[
                  O\!\left(g+\sum_e |F_e|\right)
\]
columns on the actual four-pivot sphere schedule. The words $F_e$ below depend on the permutation; counting definitions does not bound their total length.

## Compressing the time tree

Give the variable bin its spatial order $\pi$ and a balanced binary interval tree on the positions $[0,k)$. Visit each bin label $h$ in increasing natural order. The four-pivot main rows for a given $h$ occur consecutively and all contain the identical word $U_h$ of its still-future predecessors in $\pi$. The native variable rotations traverse these transfers backwards in time.

Start a temporal node with all visits, at the spatial root. At a temporal node with at least two visits, its associated spatial node is their least common ancestor $v$. Split the time interval into **maximal consecutive runs** of visits to each child of $v$, in their actual temporal order. There are at least two runs, since both children contain a visit. For each run jump directly to the spatial least common ancestor $u$ of all of its visits; for one visit take its leaf. Use the run as a new temporal node. Thus the tree has $k$ leaves and at most $2k-1$ nodes. Different temporal nodes may carry the same spatial interval.

Suppose that a run starts at visit $h_0$. Write $l_v,l_u$ for the left boundaries of its parent and child spatial intervals. The frozen word of this edge is
\[
                  F_e=(w_j:\ l_v\le\operatorname{pos}_\pi(j)<l_u,
                                        \ j>h_0)
\]
in spatial order. Every label in that strip is outside $u$. No such label is visited during the run, so the test $j>h$ selects exactly the same letters at every one of its visits. The root-to-leaf strips concatenate to the full prefix before that leaf. Their frozen words therefore concatenate to $U_h$.

## One physical reference at each query

Perform substitutions top down. At a temporal node every participating query row already starts its variable-bin portion with the same single reference $a$ to the inherited prefix, if this prefix is nonempty. When $F_e$ is empty, pass on that reference. Otherwise, in every row of this child run replace the full block $aF_e$ by one new representative. At the first nonempty prefix use just $F_e$ without an $a$. The defining row and bigon are the usual positive aligned-word macro, so the substitution charges one copy of $F_e$, at most one inherited name and three auxiliary sites.

All selected copies occupy a single temporal interval, including every repeated query of each of its labels. A symbol of $F_e$ is still future throughout the interval and belongs to the variable even bin. In these main rows its only occurrence is in that very prefix. The four seam sites, the fixed register suffix macros and the other three bins do not use it. The same holds for the inherited representative apart from its defining occurrence outside the list of query sites. Earlier substitutions at disjoint time runs collapse an interval of occurrences outside the current one. An earlier ancestor used only its own spatial strip, which is disjoint from the current strip. Consequently all selected copies are consecutive in the required order at every variable in the block. A cyclic rotation of the row exposes the block without changing any sites. The [physical aligned-word macro](retaining-aligned-range-products-in-the-permutation-dispatch.md#replacing-an-aligned-block-by-a-variable) applies at every nonempty edge. Its positive definitions preserve the group. The initial clock, initial register, excursion and registered triples remain available for the same inverse.

If $B_0$ is the size of the preceding suffix-compressed array, the exact new count is
\[
 B_0-\sum_h m_h|U_h|+\sum_{U_h\ne\varnothing}m_h
       +\sum_{e:F_e\ne\varnothing}
          \left(|F_e|+3+\mathbf 1_{\text{parent prefix nonempty}}\right),
\]
where $m_h\le4$ is the number of main daughters reading $U_h$. The initial binary transfer is outside the time tree and the preceding bound charges it separately in $O(g)$. The formula holds even for a one-copy definition.

The [run compiler](verify_contiguous_prefix_aliases.py) executes this construction on the actual four-pivot occurrence arrays, tests planarity, expands each final alias back to the original ordered prefix, and checks the exact column formula. It handles singleton and empty runs of letters without introducing any empty relators. This reduction moves the remaining expense into the frozen words; it gives no uniform bound proportional to the number of alternations or nodes.

In fact the [fixed-expansion decoding bound](decoding-pinned-permutation-prefixes-in-four-pivot-arrays.md) applies to these substitutions. For a family of $M$ registered orders, some output needs $\Omega(\log M)$ columns, even after allowing sizes to vary. In particular the frozen words of this compiler cannot uniformly cost $o(k\log\log k)$ on the [low-alternation family](entropy-in-the-run-lengths-of-a-permutation-prefix-schedule.md).
