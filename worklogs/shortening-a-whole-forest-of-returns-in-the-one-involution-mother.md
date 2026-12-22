# Shortening a whole forest of returns in the one-involution mother

Use transitive actions of
$\Lambda=\langle b,v\mid b^2=1\rangle$ on $2q$ names, with $b$
fixed-point-free. Assume only that the full returns of
$v,bv,bv^{-1}bv$ span the binary abelianization of the point
stabilizer. This includes normal generation with any omissions.
With **no cycle parity or block conditions** the number of simultaneous
conjugacy classes satisfies
$$
                      M_q\le C^q\lfloor 11q/60\rfloor! .             \tag{1}
$$
We use the three occurrences of each arrow to improve the
[rank gap estimate](a-rank-gap-between-the-three-return-graphs.md)
in this generality. The [even contracted class](projecting-return-cycles-onto-pairs-of-earlier-blocks.md)
has additional structure and stronger estimates.

## Tree letters and three occurrences

After collapsing $b$ pairs, the graph has $q$ vertices of degree
four and $2q$ edges. The [three turn systems](binary-rotation-test-for-commutator-returns-with-omissions.md#three-matchings-at-every-pair)
are each a decomposition into closed trails. Their binary vectors
span the cycle space of dimension $q+1$. These facts suffice for
the count. One may split any repeated visit of a trail to a
vertex, keeping the two shorter closed trails. They still sum to
the old vector and the number of occurrences of each edge is
unchanged. The resulting three turn matchings need no longer be
distinct.

Pin any spanning tree on the $q$ vertices. Record just its ordered
tree and, at each vertex, the slots of the tree edges among the four
ends. For instance, number the four positions as the two outgoing
and two incoming ends ordered within a $b$ pair and use their order
to visit the children. Record the three local turn matchings after
any splits. All these records have exponentially many choices.
Together with the pairing of the other ends they recover $B,V$
up to renaming. Even the original three matchings are known from
the local end numbering.

Shorten all returns along the known tree. At every remaining
end use one port per family. The turns between ports are known
by following a family through the tree to the next free end.
Every hidden edge pairs two ends and identifies their three ports
by family. The binary rows on the $q+1$ hidden edges have full
column rank because restricting the cycle space off a tree is
an isomorphism. Each column has exactly three visits in the full
list.

A return with just one hidden edge gives that pair for free.
For a simultaneous list of such returns, it suffices to indicate
the corresponding turns by bits. We use only these
simultaneous one-edge returns immediately after the tree.

Suppose $f$ distinct pairs were forced. Shorten again, preserving
full column rank on the remaining $m=q+1-f$ pairs. The
[arbitrary-length return bound](arbitrary-length-returns-in-the-free-mother.md#splitting-hidden-return-words)
now costs at most
$$
                         C_0^q\lfloor m/5\rfloor! .                 \tag{2}
$$
Indeed in any nonsingular basis with rows matched to columns,
an internal row in a nonsingleton strong component $D$ visits at
least two columns in $D$, the matched column and one other.
The total number of internal visits is at most $3|D|$ since
each hidden edge occurs only once per family. Therefore
$\sum_{j\in D}(\ell_j-2)_+\le |D|$. A singleton block satisfies
the same inequality even with just one visit. Applying the
one-fifth option and combining the factorials gives (2).
The bound counts the hidden pairs themselves with the known
turns. It assumes no supply of an incidence matrix to the decoder.

## Forcing many pairs simultaneously

Before choosing the spanning tree, split every repeated visit
within each family until all trails are simple, allowing loops
and digons. Let $a$ be the size of the largest resulting family.
The sum of all three counts is at least $q+3$. Indeed the sum
of each family's rows is the all-ones vector on the edges,
giving two independent dependencies. Thus $a\ge(q+3)/3$.

Make a multigraph on the $a$ circuits of that family with one
edge for each collapsed vertex, joining the two circuits through
it. There are no loops by the splits. Parallel edges are allowed.
Call the maximum size of an induced forest $f$. The union of the
corresponding circuits on the original collapsed graph becomes
a forest on deleting one edge of each circuit. To see this,
remove a leaf circuit of the induced forest. Its path after edge
deletion meets the remaining union in at most one vertex.
Reversing this procedure attaches paths creating no cycles.
Extend the resulting forest to a spanning tree. None of the
deleted edges can join different components since its own
remaining path is present. Thus all $f$ circuits are simultaneous
one-edge returns.

Order the $a$ vertices uniformly at random. Take every vertex
incident to at most one edge to earlier vertices, counting
multiplicity. This induces a forest by considering the last
vertex of any potential cycle. For a vertex of degree $l$ with
$h>0$ distinct neighbours, $s$ of them joined by a single edge,
its selection probability is
$$
             \frac1{h+1}+\frac{s}{h(h+1)}\ \ge\ \frac2{l+2}.
$$
Indeed $l\ge 2h-s$ and $(h+s)(2h-s+2)-2h(h+1)=s(h-s+2)$.
The same bound holds for isolated vertices. Hence
$$
          f\ge\sum_i\frac2{l_i+2}
            \ge\frac{a^2}{q+a}\ge\frac{q}{12}.
$$
Substitution into (2) proves (1), absorbing a possible extra
factorial step into the exponential. The same proof allows any
family and any splits giving a larger induced forest.

[Checks of the forest extension and the binary restrictions](verify_return_forest_shortening.py)
