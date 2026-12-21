# Anchoring large classes in the anonymous charts

Use the [local names count](local-names-for-the-return-quotient-of-the-commutator-mother.md)
in the free mother $F(T,B)$, with returns $B,T^eB^{-1},[T,B]$.
Fix $p,v$ transitive together on $n$ sites. Count passing $D$
with both $(p,D)$ and $(v,D)$ transitive. Put $\ell=c(v^{-1}p)$.
All cycle lengths of $D$ are allowed.
For $1\le b\le n$ and $2\le L\le 2n$ the number of passing
permutations satisfies
$$
 \log(1+\#D) =
 O\left(n\log(2bL)+
        \left(n/b+b\ell+n/L\right)\log(2n)\right).                 \tag{1}
$$
Taking $L=\lceil\log_2(2n)\rceil+1$ and
$b=\min(L,\lceil\sqrt{n/(\ell+1)}\rceil)$, both capped by their
respective maxima, gives
$$
 O\left(n\log\log(4n)+\sqrt{n(\ell+1)}\log(2n)\right).
$$
In particular $\ell\le n/\log^2(2n)$ gives
$\exp(O(n\log\log(4n)))$. The argument uses the free labels
and affine folding, with no need to factor long cycles into switches.

Use the erased and exceptional labels at threshold $b$ as in the
local names argument. There are at most $1+n/(b+1)$ erased labels.
All remaining labels have size at most $b$, including the exceptions,
whose total size is at most $b\ell$. A label of $D$ has one star of
occurrences on each shore. The two occurrences of site $i$ are
opposite darts.

Give the two anonymous connected plane charts $(p,D)$ and $(v,D)$,
with both permutation orders. Their cost is $O(n)$ bits. Mark the
erased and exceptional labels in each chart and supply the corresponding
masks on the fixed sites. Match the erased stars in the two charts and
give their offsets to install the matching across the shores at these
sites. This costs $O(n+(n/b)\log(2n))$ bits. Give the partition of
the exceptional sites in fixed coordinates, costing at most
$O(n+b\ell\log(2n))$ bits. No correspondence between the remaining
stars is supplied.

Start with a singleton class at each of the $2n$ darts in the fixed
coordinates. Give the decoder an initial queue of links, known from
the data so far.

* Include all $p$ arrows on the first shore and $v$ arrows on the
  second.
* Include the across-shore matching at erased sites.
* For each exceptional label include a tree on its occurrences
  separately on each shore, by a fixed rule.

Process links in a deterministic order. Ignore a link whose ends
are already in the same class. At every actual union join the two
class trees by its link. For each class maintain the restriction
of signed free-star equality to its darts. Whenever two old
blocks of this equality become identified, queue one link
between their opposite darts using the least representative
of each. Only the restricted equality in the union is needed.
In particular a label appearing for the first time in the same
class on distinct shores does not cause a link. Use a fixed rule
for ordering all new links. The newly queued links on opposite
darts are internal to signed stars of size at most $b$.

Here are the data describing each actual union. A class of size
at least $L$ is anchored. The decoder knows the actual images
of all its darts in the anonymous charts. Store enough data on
each class-tree link to propagate such an image in either direction.
For an initial permutation or matching link this is automatic.
Every other link is within a signed star of size at most $b$.
Specify a cyclic offset in that star taking the first endpoint
to the second, costing $O(\log(2b))$ bits. This offset can be
stored even before either image is known.

If a union has an anchored input, propagate through the class tree.
If two unanchored inputs make an anchored class, give the image
of one fixed dart in the union and propagate. This happens at most
$2n/L$ times, since these first anchored classes are disjoint.
For every anchored union the decoder reads all new equalities by
inspection of the anonymous charts.

Otherwise the union has fewer than $L$ darts. Specify each newly
identified pair of old blocks by two positions in this union in
the fixed coordinates, with a stop bit. There are at most $2n$
such identifications in the entire run. Indeed the total number
of blocks over all classes starts at most $2n$ and each
identification decreases it. Thus even the small unions cost at
most $O(n\log(2L))$ bits.

At exhaustion all initial identifications hold and every pair
of occurrences of a free label together on one shore has its
opposite occurrences together. This follows by induction on
the binary unions, since detecting equality only across the two
inputs suffices. The affine argument gives a single class.
Consequently all actual images are known and the anonymous $D$
arrows give the desired permutation in fixed coordinates. Summing
the stated costs proves (1).

[Round trips](verify_anchored_classes.py) use arbitrary independent
names on the two charts. The script first checks the complete
folding condition directly, since the decoding lemma only needs
that hypothesis. It encodes the local identifications, offsets
and first images and recovers the permutation from these data.
