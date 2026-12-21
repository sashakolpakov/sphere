# A sharper count from bipartite components

Use the notation of [the order-two quotient](a-matching-between-two-plane-registrations-with-an-order-two-quotient.md).
A bundle consists of all sites joining one F-cycle and one D-cycle.
Let G be the connected simple bipartite graph with one edge per bundle,
and put $\beta=|E(G)|-cF-cD+1$. Form an undirected multigraph H
on the bundles by taking one edge for each pair i,Ni. Let b count its
bipartite components, h its total components. Loops count as odd cycles.
Then a pass requires
$$
                     b\le\beta,\qquad h\le\beta+1.
$$
For fixed F,D, the number of passing N at any specified b is at most
$$
                  C^m (2b-1)!!\le (2C)^m b!.
$$
The empty double factorial is 1. In particular a linear number of
nonbipartite components alone imposes no factorial cost.

To check the ranks, use additive letters over the rationals and over the
binary field. On bundles, $t=y+x$ runs over a subspace of codimension
$\beta$ and determines the pinned letters uniquely, by connectivity.
The equations $t_i+t_{Ni}=0$ on H alone leave dimension b over the
rationals, h in characteristic two. The intersection has dimension
zero respectively one since the group is $C_2$. This proves the two
inequalities.

For the count, transmit the anonymous plane pair $F,E=NDN$ using
$O(m)$ bits. At each F-cycle transmit the partition into bundles of
the original pair. At each E-cycle transmit the transport of the
corresponding D-cycle partition by N. Both sets of partitions are
noncrossing and cost $O(m)$ bits. Indeed, restricting a plane pair to
any subset by first return gives plane pairs on its components, by
deleting incident edges in the planar rotation system. Restricting
to a single F-cycle proves the required noncrossing condition.
Restricting to a bundle shows that the induced F and D cycles there
are identical since their difference has the maximum possible cycle
count. The D-side argument is the same.

Split each cycle according to the corresponding partition by first
return, yielding permutations $F_0,E_0$. The split incidence graph
has one left and one right vertex per bundle. An H-edge between
bundles p,q gives edges from left p to right q and from left q to
right p. The graph is therefore the bipartite double of H, and N
interchanges the two copies of each bundle. The agreement of bundle
orders means
$$
                  N F_0 N=E_0,\qquad N E_0 N=F_0.
$$
Each nonbipartite component gives one connected component of the split
graph preserved by N. Each bipartite component gives two exchanged
components. Mark the latter $2b$ components by bits and pair them in
$(2b-1)!!$ ways. For any component of size d in sites, the image
of one site determines the entire map by the displayed identities
and connectivity. Its target has size d as well. The product of
these remaining numbers of choices is at most $2^m$.
Recover $D=NEN$. Naming the recovered pair by the prescribed F,D
costs at most m choices by transitivity. This gives the count.
