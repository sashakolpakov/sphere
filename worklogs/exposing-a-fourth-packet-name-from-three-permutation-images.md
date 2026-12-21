# Exposing a fourth packet name from three permutation images

Take any one family $\mathcal F$ of extensions in the
[frame calculation](four-permutations-of-packet-names-for-a-relative-flag-matching.md)
for $\Gamma=A_4*_{C_3}S_3$. Fix a reference in the family.
All permutations act rightmost first on points. An extension
$\alpha$ has relative permutations $P_i^\alpha$, with $P_0^\alpha=1$.
At each of its packets $w$ form the tuple
$$
                     s_i=(P_i^\alpha)^{-1}w,\quad 0\le i<4 .
$$
In particular $s_0=w$. This is a tuple of **reference packet names**.
Let $\mathcal T$ be the union of the tuples, without multiplicities,
over the family. Write $s_{-j}$ for the other three entries.

## Crossing one row

Given one complete tuple, choose a face $l$. The reference offers
the same row type $(l,\phi)$ at the three names $s_i$ for $i\ne l$.
Its partial transport $D$ gives three of the names at the
neighboring packet:
$$
                    t_{\phi i}=D s_i\qquad(i\ne l).              \tag{1}
$$
Indeed the new row transport is $P_{\phi i}^\alpha D
(P_i^\alpha)^{-1}$, independently of the chosen $i\ne l$.
Conversely a triple on one side therefore specifies the triple
on the other side bijectively. The only missing name is
$t_j$ with $j=\phi l$.

There are three simultaneous restrictions on this one name. Set
$$
 G_{ij}=\langle (P_i^\alpha)^{-1}P_j^\alpha:
                              \alpha\in\mathcal F\rangle
                   \qquad (G_{ij}=G_{ji}).
$$
Let $b_j(t_{-j})$ be the number of completions of that triple
in $\mathcal T$. Then
$$
 b_j(t_{-j})\ \le\
 \left|\bigcap_{i\ne j}G_{ji}\,t_i\right|
       =\left|\bigcap_{i\ne j}G_{ji}\,t_j\right|.                \tag{2}
$$
In fact $t_j=(P_j^\alpha)^{-1}P_i^\alpha t_i$.
One can also intersect the three actual image sets before taking
generated groups. In (2) all the individual orbits could be large
even if their intersection is a singleton.

## A bound using a traversal

For $\alpha$ choose any rooted spanning tree of its packet graph,
and order children by the face at the parent. Expose the packets
in preorder. Each nonroot has an incoming face $j$ and a triple
already known by (1).

Maintain the known entries of $u'$ in the fixed flag set.
Initialize with any common prescribed pairs. After learning a
packet tuple, all its flags are known. For role $(i,k,p,l)$
the old packet is $s_i$ and the new $u'$ sends this flag to
role $(k,i,l,p)$ in old packet $s_k$. Install these pairs and
propagate each over both cycles of $\sigma$ using
$u'\sigma u'=\sigma^{-1}$.
A step to a new packet costs zero whenever a flag of role
$(i,j,p,l)$ with $i\ne j$ at any of the three transmitted names
has its $u'$ partner installed. The old name at that partner is
the missing $t_j$. Equivalently a single known letter among
these three pairs suffices. A second exposed incoming face at
the new packet also supplies the missing name. To test this,
compare the transmitted triples from all exposed packets. Two
such triples share at least two coordinate positions, and equality
at even one common position is equivalent to having the same
new packet since every coordinate is a bijection. Thus two
different incoming faces there determine all four entries.

On all other steps charge $\log_2 b_j(t_{-j})$. Write $B(\alpha)$
for the minimum total charge over the choices of rooted tree.
Then
$$
 \log_2|\mathcal F|\ \le\
    3\log_2 N + 5N + \frac1{|\mathcal F|}
                                 \sum_{\alpha} B(\alpha).       \tag{3}
$$

Indeed give the root name and the other three entries there.
Send a four-bit mask of child faces at each visited packet,
and the rank of the missing name among triple completions
at a charged step. The family, reference and all lists of possible
names are common for this cardinality argument. It suffices to
install $u'$ on every packet since $v'=\sigma^{-1}u'$.
For exact rounding use probabilities: choose the root tuple
uniformly among the possible tuples at the indicated start,
choose a uniform mask at each packet, and choose a uniform
completion at each charged step. Failed trials may be discarded.
The events of reproducing the chosen encodings of distinct
extensions are disjoint. Their probabilities sum to at most one.
Using any root name costs at most a further factor $N\le 2^N$.
The arithmetic-geometric mean inequality gives (3).

In particular if all the triple completion counts equal one, at
most $N^3$ matchings occur. Start at packet 1, then cross *all*
faces in a fixed breadth-first search. There is no need to send
a tree in this case, since the target packet name is the entry
at index zero, including when it had to be completed. More generally
a uniform bound $k$ gives at most $N^3 k^{N-1}$ choices. The same
search recognizes an old target before choosing a missing entry
by equality at a common coordinate.

## Unequal frequencies

The charge can be replaced by
$$
    \log_2\frac{p_j(t_{-j})}{p(t)},\qquad
 p(t)=\Pr_{\alpha\in\mathcal F}\{t\text{ occurs in }\alpha\},
 \quad p_j(q)=\sum_{t:t_{-j}=q}p(t) .                            \tag{4}
$$
Here the probability is uniform on extensions. The terms in the
sum are disjoint events by the permutation property. Choose
completions with their conditional probabilities in the proof
of (3). Either rule can be used at every step at the price of
one bit per packet, by using a half-and-half mixture. The same
argument bounds any subdivision of a family, recomputing the
probabilities in each part and adding the cost of specifying
the part.

There is a tree formula when using (4) alone. Give each packet
weight $-\log_2 p(t)$ and each undirected row weight
$-\log_2 p_j(t_{-j})$. The row weight agrees from the two ends
by the bijection (1). If one charges every nonroot step, the sum
including the root weight is minimized by subtracting the weight
of a maximum spanning tree from the sum of all packet weights.
The root itself can be chosen at packet 1 with distribution
$p(t)$ there, since the tuple probabilities there sum to one.
If the tree is instead rooted elsewhere, give the root name too.
The zero-cost provisions of (3) can only decrease this estimate.

## Application to coordinate constructions

An attempt to get factorially many extensions is to let packets be
the entries of a four-column array, and let each $P_i^\alpha$
preserve columns other than $i$. For example the old packets might
be a Latin cube and the new ones another Latin cube of the same
order. Allow arbitrary alphabets and any choice of row maps in
the reference. Suppose every three columns of the **reference**
give a record with multiplicity at most $k$.
For a tuple missing $t_j$, each known $t_i$ gives all the target
columns except possibly $i$. Thus the known records determine
all four target columns. Three of them specify $t_j$ up to at
most $k$ choices. The bound $N^3 k^{N-1}$ applies even when the
target tables themselves vary. In a Latin cube $k=1$.

More generally (2) suffices with the same bound whenever the three
orbit partitions at any one index have common refinement of maximum
cell size $k$. This condition involves the group of changes between
actions. It does not bound the order of the image of the mother
group in any one of the actions.

All estimates apply directly inside the fixed records of the
[orbit graph theorem](normal-generation-on-orbit-graphs-of-competing-flag-actions.md).
There are at most exponentially many of those records on passing
actions. Consequently a superexponential family would require
unbounded average charge per packet in (3), even after division
into exponentially many subfamilies in the sense that at least
one part must still have unbounded average charge along a subsequence.

[Traversal checks](verify_fourth_packet.py) reconstruct the actual
flag involutions of both passing comparisons from every start packet.
The 33-packet pair has some genuine two-way choices. The Latin test
uses all possible target entries over seven symbols at once.
