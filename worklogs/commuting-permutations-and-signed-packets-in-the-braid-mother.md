# One primitive word for the commuting permutations and a tree

Use rightmost-first permutations, and multiply arrow labels in traversal order.
The mother for this comparison is
$$
  \Gamma=\langle \rho,\sigma,U\mid [\rho,\sigma]=1\rangle,
  \qquad F=\rho U^{-1}\sigma^{-1},\qquad \Delta=FU^{-1}.
$$
Use all first returns of $U,\Delta$. There will be one additional word.
This gives a different choice of final relations for the
[commuting permutations and tree equations](commuting-permutations-and-a-tree-in-the-free-mother.md).

## A linear cost test for two consecutive powers

On $n$ names let $C$ be full, choose $k\ge0$ and let
$\rho=C^k,\ \sigma=C^{k+1}$. Require
$$
      F\text{ full},\qquad c(U)+c(\Delta)=n+1,                 \tag{1}
$$
where $c$ counts cycles. For free letters $z_i$ write
$$
 P_j(i)=z_i z_{Ci}\cdots z_{C^{j-1}i},\qquad P_0(i)=1.
$$
Test the presentation
$$
           \left\langle z_i\mid
             P_{k+1}(i)=P_k(U^{-1}i)\quad\text{for every }i
           \right\rangle .                                    \tag{2}
$$
Let $A_{n,k}$ count simultaneous conjugacy classes of $(C,U)$
satisfying (1) and triviality of (2). Then
$$
                A_{n,k}\le 48\cdot 6^{3n}\,S_{36n+8k+4}.       \tag{3}
$$
In particular the cost is linear for $0\le k<n$, regardless of the
expanded length of (2). One may fix $C$ to the standard order
and count named $U$ at the cost of a further factor at most $n$,
since a renaming preserving $C$ is a power of $C$.

For $k=1$ take the [braid mother](matching-cycles-of-the-braid-word-in-the-free-mother.md)
generators to be $U^{-1},CU$. Their product in reverse order
is $C$. The braid word is $U^{-1} C U^{-1} C^{-2}$, conjugate
to $\Delta$. The second generator has one cycle since
$F=C U^{-1} C^{-2}$ is conjugate to $(CU)^{-1}$.
The equations are the braid square equations with $K=C$.

## The primitive relation

Work on the directed graph with one distinct arrow per name and
generator, including loops. Use the following lists in **path order**.
$$
            (U),\qquad
            (U^{-1},\sigma^{-1},U^{-1},\rho),\qquad
            (\rho,\sigma,\rho^{-1},\sigma^{-1}).
$$
Read the first two around their permutation cycles. The last is
a closed walk at every name. The initial length is $9n$ since
every prefix acts bijectively and each occurrence of a generator
uses every one of its arrows. Add at one site the relation from the
closed walk with powers
$$
                       \rho^{k+1}\sigma^{-k}.                  \tag{4}
$$
These exponents form a primitive vector even in $\mathbb Z^2$.
We will choose a suitable interleaving of the steps.

The incidence graph between $U$ and $\Delta$ cycles has a name
per edge. It is connected by fullness of $\Delta U$ and is a tree
by (1). Consequently the labels of $U,\Delta$ can both be set to
one. Indeed the pure returns give potentials separately
on each cycle. Root the incidence tree and reconcile potentials at
each shared name along the tree. Fixing one site potential gives
exactly the based normalization.

The commutation walks impose commutation of the **labelled**
permutations. Therefore (4) at one site imposes the same identity
everywhere since $C=\rho^{-1}\sigma$ is full. For labelled
$C=\rho^{-1}\sigma$, the commutation and (4) give $\rho=C^k$
and $\sigma=C^{k+1}$ including their labels. Conversely arbitrary
$C$ labels determine these labelled permutations with (4).
The identity $\Delta=\rho U^{-1}\sigma^{-1}U^{-1}$ now simply
requires the labels of $\rho U^{-1}$ and $\sigma$ to agree.
These are (2). All changes are reversible over every group.
Thus (2) is the point stabilizer quotient in $\Gamma$ by the
indicated returns and (4) with all access paths.

## Rotation and readback

Call the target end of a positive arrow $+$ and its source $-$.
Order occurrences separately for each generator from zero in
the three path lists, counting inverse steps too. At $U^+$ use
decreasing order, at $\rho^+,\sigma^+$ increasing order, and
at source ends the reverse orders. The two negative $U$
occurrences in the second list thus have distinct roles.

The local turn graph has the same rotations at every site. Its
neighbours in cyclic order at each end are as follows.
$$
\begin{array}{c|ccc}
 U^+      &U^-&\sigma^-&\rho^+\\
 U^-      &U^+&\sigma^+&\rho^-\\
 \rho^+   &U^+&\sigma^-&\sigma^+\\
 \rho^-   &U^-&\sigma^+&\sigma^-\\
 \sigma^+ &U^-&\rho^+&\rho^-\\
 \sigma^- &U^+&\rho^-&\rho^+
\end{array}
$$
It is a triangular prism. Following a link and then rotating one
step gives the circuits below, written by successive end types.
$$
\begin{gathered}
 (\sigma^-,\rho^-,U^-,U^+),\quad
 (\sigma^-,U^+,\rho^+),\quad
 (\sigma^-,\rho^+,\sigma^+,\rho^-),\\
 (\rho^-,\sigma^+,U^-),\quad
 (U^-,\sigma^+,\rho^+,U^+).
\end{gathered}
$$
Thus $6-9+5=2$. The third circuit uses the gaps between the two
commutation occurrences at each commuting end. Each such gap
corresponds to the reversed gap at the other end of the same arrow.

Take $p=\rho, q=\sigma^{-1}$. The third circuit, starting at
$\rho^+$, reads arrival of $p$, departure of $q$, departure of
$p$, arrival of $q$. Use the
[level order](independent-lattice-words-on-the-two-commuting-pairs.md#a-word-for-any-primitive-vector)
for $u=k+1$ steps $p$ and $v=k$ steps $q$. Explicitly start at
level zero and take $p$ if the level is below $u$, adding $v$.
Otherwise take $q$, subtracting $u$. The updates add $v$ modulo
$u+v$, so in $u+v$ steps all levels occur once and the walk
closes by (4) on the numerical permutations. For $k=0$ this
is one $p$ step. Insert the new slots in increasing level order
at arrival gaps and decreasing order at departure gaps, using
the level of the visit at the relevant end. The two orders
along an arrow are opposite since a step adds a fixed integer.

For completeness the incoming step is $q$ at levels below $v$
and $p$ at levels at least $v$. Levels below $v$ therefore join
the adjacent arrival of $q$ and departure of $p$ in nested order.
Levels at least $u$ do the same for arrival of $p$ and departure
of $q$. The only intermediate level, $v$, goes straight from
arrival of $p$ to departure of $p$ between these two families.
The argument restricts to any subset of levels visiting one site.
Thus each new turn splits a circuit, preserving the plane equality
and connectivity, and the word agrees with (4) by commutation.

Use the [signed walk comparison](a-single-walk-group-in-the-three-layer-action.md#arbitrary-words-and-triangles)
with total length $9n+2k+1$. In each of its at most 48 readings
the directed graph of generator arrows is recovered after marking
each edge by its generator and direction, at most $6^{3n}$ choices.
This alone recovers $C=\rho^{-1}\sigma$ and $U$ simultaneously
up to renaming of sites. It is unnecessary to mark the order of
visits along (4). This proves (3).

## The equations before the primitive word

For arbitrary commuting $\rho,\sigma$ satisfying (1), define
$\tau=\rho U^{-1}=F\sigma$. After normalizing $U,\Delta$ put
$d_i$ on the $\tau$ step out of $i$. The $\rho$ labels are
$d_{Ui}$ and the $\sigma$ labels are $d_i$. Commutation gives
$$
          d_i d_{\Delta^{-1}\tau i}=d_{Ui} d_{\tau Ui}.          \tag{5}
$$
Put $w_i=d_i d_{\tau i}$. Then
$$
          w_i^{-1}w_{Ui}=d_{\tau i}^{-1}d_{\Delta^{-1}\tau i}.
$$
The products on the left around $U$ cycles and on the right
around $\tau^{-1}\Delta^{-1}\tau$ cycles telescope. These two
cycle partitions also have a tree as incidence graph. In fact
$\rho\sigma=\sigma\rho$ reads
$\tau\Delta^{-1}\tau=F^{-1}\tau^2 U$, whence
$U\tau^{-1}\Delta\tau=\tau^{-2}F\tau^2$ is full.
On removing leaves successively, the common value at each name
is forced to one. Thus (5) is equivalent over arbitrary groups to
$$
                   d_{\Delta i}=d_i,\qquad w_{Ui}=w_i.          \tag{6}
$$

This also reconciles the two choices of commuting labels.
In (6), $d_{Ui}=d_{Fi}$ since $F=\Delta U$. Thus (5) with
$\rho$ labels $d_{Ui}$ implies the
[commuting register equation](cyclic-translations-in-the-commuting-register-mother.md#the-commuting-square-and-one-relation)
with $\rho$ labels $d_{Fi}$. Conversely that equation gives
$w_i w_{Ui}^{-1}=d_{\Delta Ui}d_{Ui}^{-1}$. Attach this
value to name $Ui$ and peel the original $U,\Delta$ tree to
obtain (6). Hence in (2) one can equally impose
$P_k(i)=P_{k+1}(Fi)$ on every site.

In the full $C$ setting of (2) the additional relation (4) is
the following ordered word, using $k$ pairs of steps
$\rho,\sigma^{-1}$ and a last $\rho$,
$$
    \left(\prod_{j=0}^{k-1}
       d_{U C^{-j}i} d_{C^{-j-1}i}^{-1}\right)d_{U C^{-k} i}=1.
$$
In particular if (6) presents an infinite cyclic group, all $d_i$
are its same generator since assigning every $d_i$ the value $1$
in additive $\mathbb Z$ defines a surjection. The extra word then
kills that generator. In fact the [free-by-cyclic calculation](free-by-cyclic-groups-of-the-commuting-registers.md)
shows this cyclic case requires $U=1$. It also writes the
primitive relation explicitly on free generators for every $U$.

[Checks of the rotations, lattice word and group identities](verify_commuting_tree_slope.py)
