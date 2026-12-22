# Erasing the order of runs in the ordinary cubic list

Use the [ordinary permutation test](one-ordinary-permutation-and-cyclic-products-in-the-mother.md),
with $t$ the full successor, numerical permutations rightmost first.
Put $H=tp$, different from the lower-case $h=pt^{-1}$ there.
The conditions, including their binary relaxation, are
$$
 \begin{aligned}
 c(p)+c(H)+c(tH t^{-2}H)&=n+2,\\
 a_{p i}&=a_i a_{t^{-1}i},\\
 u_i+u_{t i}&=u_{H i}.
 \end{aligned}                                                        \tag{1}
$$
The second line must present the trivial group. In the last line the
only binary solution must be zero, a necessary condition obtained by
$u_i=a_{t^{-1}i}$ in additive notation. All counting bounds here need
only the first and last lines.

A run is a maximal nonempty string of sites moved by $H$. Suppose
there is a fixed point of $H$. In each run retain only the arrows of
$H$ from sites other than its last. This is a partial injection into
the run sites, possibly joining different runs. A component of the
input consists of runs connected by these arrows, with the order
inside each run and the retained arrows, up to renaming. In particular
there is no cyclic order on the runs of this input.

**Order bound.** At size $n$ the full count with a fixed point
of $H$ is at most an exponential factor times a sum of products
of connected input counts. Precisely, let $B_s$ count the possible
connected inputs of $s$ active sites occurring in these lists, and
put $B_1=1$ if necessary. The bound is
$$
 C^n\Big(1+\sum_{s_1+\cdots+s_b\le n,\ s_i\ge1,\ b\ge1}
                          \prod_i B_{s_i}\Big).
$$
For just one component there are at most $C^n$ completions of a
given input. In the general bound the list of components is ordered
by a tree traversal. The estimate does not presume that ordering
a fixed multiset of distinct inputs costs only exponentially many
choices.

**Short runs.** If every run has length at most two then the full
count is exponential. We give a separate direct contraction proof,
using the whole permutation on the run names.

## A more general cut rule

Make any subset of cuts at gaps $j\mid t j$ of the following two types.

* Type F has $Hj\ne j$ and $H(t j)=t j$. Omit row $i=j$.
* Type P has $Hj=t j$ and $H(t j)\ne t^2j$. Omit row $i=t j$.

There are no adjacent cuts in a binary pass. Consecutive cuts of the
same type contradict their definitions, as does F followed by P.
If P is followed by F, then $Hj=t j=i$ and $H(t i)=t i$.
The two columns $u_i,u_{t i}$ of (1) both occur just in row $i$,
a contradiction. Thus for either type the omitted row has a private
pivot $u_{t j}$, with $j$ the left site of the cut. In type F it
cancels from the row at $t j$ and in type P from the row at $j$.

Segment the cyclic order by the cuts. Supply each segment in linear
order, marking the type on either side. Retain every arrow of $H$
except the omitted rows and the arrows $Hj=t j$ across P cuts. The
latter are known once the segment order is known. In type F the
first site of the new segment is its own $H$-target. Thus a
retained arrow can hit a segment start only if it is a loop there.
For the order bound use just all F cuts. A segment then consists
of one or more fixed sites followed by one active run. The lengths
of the strings of fixed sites can be given in unary. The cases of
no active sites or no cuts require no assembly argument.

## Two simultaneous deletions

Invert the first coefficient and conjugate both by $t^{-1}$ to get
$$
                     Y'=H t^{-1},\qquad Z'=t^{-1}Ht .
$$
Their counts and product count give exactly the first line of (1).
For example the product $H t^{-2} H t$ is cyclically equivalent to
$tH t^{-2}H$. A function $f$ constant on the joint orbits yields
$u_i=f(t^{-1}i)-f(i)$ satisfying (1), so the pair is transitive
under the binary test.

In the directed graph of this pair each row $i$ gives exactly
$$
         \underbrace{t i\longrightarrow H i}_{Y'},
                 \qquad
         \underbrace{t^{-1}i\longrightarrow t^{-1}H i}_{Z'} .       \tag{2}
$$
Delete **both** arrows for each omitted row. All remaining arrows
are known from the segment data. At a P cut, row $j$ contributes
a $Y'$ loop at the first site of the next segment, marked P,
and a $Z'$ arrow from $t^{-1}j$ to $j$ in the preceding segment.
At an F cut row $t j$ contributes a $Y'$ arrow from $t^2j$ to $t j$
and a $Z'$ loop at $j$. Other rows use only retained $H$ arrows
and internal segment steps. Consequently each remaining graph
component is contained in one component of the segment data.

Conversely, take any binary function $f$ constant on components of
the remaining graph. For every nonomitted row, (2) gives
$$
            f(t i)=f(H i),\qquad f(t^{-1}i)=f(t^{-1}H i).
$$
Thus $u_i=f(t^{-1}i)-f(i)$ satisfies all these rows. Now adjust the
private pivots independently to satisfy every omitted row too.
Full binary rank forces zero everywhere, and all the unadjusted
entries show that $f$ is constant along each segment. Each retained
$H$ arrow also preserves this constant, by the first displayed
identity and the absence of a cut immediately after its source.
This proves equality of the component partitions.

Once the missing arcs are restored, the original segment order and
all omitted rows are recovered. For each missing $Y'$ arc $a\to x$
find the missing $Z'$ arc $b\to t^{-1}x$. The predecessor of $x$
is internal because every segment start is already the target of an
$H$ arrow whose row is not omitted. At a P cut $b$ is the last
site of a segment marked P. Join it to the segment starting at
the internal predecessor of $a$. The omitted $H$ arrow goes from
that predecessor to $x$. At an F cut $b$ is the penultimate site
of a segment ending with mark F. Join its last site to the segment
starting at $a$, and give that last site target $x$. Thus no guess
of a correspondence between missing arcs is needed. The origin of
the numerical cycle costs at most $n$ choices.

## Counting the restorations

Use the four slots at each site in cyclic order
$Y'$ outgoing, $Y'$ incoming, $Z'$ outgoing, $Z'$ incoming.
Pair the slots along arcs. The permutation pairing then rotating
has $c(Y')+c(Z')+c(Y'Z')=n+2$ cycles. Indeed incoming slots cycle
backwards by their own permutation and the other slots alternate.
For $n$ vertices and $2n$ links this is a connected plane rotation.

Choose a tree of deleted arcs joining the components. Record a
rooted ordered tree, the inputs of its vertices in traversal order,
and at each vertex mark its parent slot if any and the set of its
child slots. Use any canonical local numbering of the input for
ordering the children, choosing representatives when there are
symmetries. With the inputs available, all tree links are now known.
All marks and the shape cost $O(n)$ bits.

Choose a deterministic spanning tree of the now connected partial
graph. Contracting its edges splices the rotations at distinct
vertices and preserves the number of circuits. In the resulting
one-vertex rotation the pairing is noncrossing. Indeed with $e$
remaining links there are $e+1$ circuits. A crossing pair alone
would have one circuit, and each further link could increase the
count by at most one. Thus we can supply the remaining missing
links by noncrossing parentheses in the known cyclic order.
This completes the order bound. The same proof applies to the
two types of cuts together with the corresponding segment inputs.

## Direct contraction for runs of length at most two

Write $s$ for the number of two-site runs, $q$ for the number of
runs, $b=n-q-s$ for the number of fixed positions of $H$. Assume
$q,b>0$. On active sites use $D$ swapping the sites of each
two-site run, and fixing the one-site runs. Let $r=D H$ on these
sites. Every cycle of $r$ must meet a run end. Indeed the fixed
positions of $H$ have $a_i=1$ by their own rows. At a start $i$
of a two-site run, its row identifies $a_i$ with $a_{r i}$ if
$r i$ is another such start, and with one otherwise. At a run
end its row simply determines its own variable, since no run-end
variable occurs as $a_{p i}$ for active $i$. Hence the full
group is free on the cycles of $r$ missing the ends. Binary
triviality gives exactly the stated requirement.

Let $\rho$ be the first return of $r$ to the ends and $C$ the
successor on them in run order. We claim
$$
          c(p)=c(C^{-1}\rho),\qquad
          c(t H t^{-2}H)=c(C^{-1}\rho^2),\qquad c(r)=c(\rho).
$$
For the first identity, follow $H$ then step backwards. Skipping
fixed positions of $H$, a step to a run start now continues to
the end of the preceding run, giving the claimed first return.
For the second identity write the permutation as
$t^{-1}(t^2 H t^{-2})H$. Mark a copy at each active site $i$,
and a second copy at $t^2 i$. Each uses $H$ on its own names.
Read copies backwards around $t$, with the first copy visited
before the second at a tie. This is exactly the product, since
after one application of $H$ at a first copy we go to the
following copy in this order, using the copy of the translated
permutation immediately in case of a tie. No cycle can avoid all
copies. In this order each run contributes its translated copy in
reverse, then its original copy in reverse. Indeed the length
bound ensures these are separate, and the only possible tie
between successive runs puts the start of the later run just
before the translated end of the earlier run, as required.
Each passage through one copy system follows $r$ until the
output would reach an end. It then enters the corresponding
other copy there, stepping back one run only on going from the
original to the translated copy. This gives $C^{-1}\rho^2$
on the translated end slots. There are no extra cycles by the
condition on $r$.

Since $D$ has $s$ pairs, $c(H)\le b+s+c(\rho)$. With
$R=C^{-1}\rho$ the pair $\rho,R$ is transitive and satisfies
$$
            c(\rho)+c(R)+c(R\rho)\le q+2.
$$
Together these bounds are sharp by (1). Thus $\rho,R$ are a
connected plane pair whose relative permutation determines $C$.
There are at most exponentially many choices by the usual
plane rotation code, also allowing an origin for $C$. Insert
the other $s$ sites in the $\rho$ cycles, specifying just the
numbers in the gaps in unary. Equality in $c(D r)\le c(r)+s$
requires all pairs of $D$ to have their ends within single
$r$ cycles and be noncrossing there. Otherwise one can apply
a connecting pair first, or a crossing pair of pairs first,
and not every transposition splits a cycle. Record this matching
at exponential cost. It now identifies each inserted site with
the start immediately preceding its paired end in the original
run order. This recovers $H$ on all active sites, and restoring
the fixed strings costs only exponentially many choices.

## Length three already carries the entire count

Denote the original ordinary list on $m$ sites by $Q$ and the
full numerical successor by $P$. Make a new cycle $T$ of $4m$
sites by writing
$$
                     S_i,A_i,B_i,C_i
$$
in each packet, going from packet $i$ to packet $P^{-1}i$.
Start at original origin $1$ and number the enlarged list
beginning at $S_1$. Define $H$ by
$$
          H S_i=S_i,\qquad H A_i=C_{P i},\qquad
          H C_i=A_{P^{-1}i},\qquad H B_i=B_{Q i}.
$$
The output list is $p'=T^{-1}H$. Its runs for $H$ have lengths
one and three only.

Directly $p'$ interchanges $S_i,C_{Pi}$ and takes
$A_i\to B_{P i}\to A_{Q P i}$. Thus
$$
             c(H)=2m+c(Q),\qquad c(p')=m+c(PQ).
$$
The permutation $T H T^{-2} H$ acts by
$$
    S_i\to C_{Q P i},\qquad C_i\to B_{P^{-1}i},\qquad
    B_i\to A_{Q i},\qquad A_i\to S_{P i}.
$$
The first return to the $S$ sites is $P Q P^{-1} Q P$,
with the same cycle count as the old third permutation
$Q P^{-1} Q P^2$. Hence the new count sum is the old plus
$3m$, and the cycle tests are equivalent.

With the same notation for sites and their generators, (1)
gives successively
$$
     S_i=1,\qquad A_i=B_{P i},\qquad C_i=B_i^{-1},\qquad
     B_{P Q i}=B_i B_{P i}.
$$
These are reversible substitutions. The last equation is exactly
the old one in the variables $B_i=a_{P^{-1}i}^{-1}$, over arbitrary
groups. This preserves the full test. For readback $T$ and the
chosen origin give all the packet numbers and roles just from
the positions, independently of $Q$. Thus $H=Tp'$ on the $B$
positions recovers $Q$ even when it has fixed points. There is
no naming loss. The number of passing lists at $m$ is at most
the number at $4m$ restricted to these runs.

Using the prime-degree inputs of the ordinary list theorem,
$Q$ is an involution with one fixed point, so $H$ too is an
involution. There are $m-1$ runs of length three and two
singleton runs. Moreover $p'$ has just lengths two, four, six
and ten available, with exactly one ten-cycle, since $PQ$
has just one five-cycle and the others have length at most
three.

In fact one may require **every run to have length three**.
Take the [full successor with triples](one-full-cycle-and-only-triples-in-the-modular-mother.md)
and write $P$ for its full cycle and $X$ for its perfect matching.
Number by $P$ and take $Q=P^{-1}Z=P^{-1}X P$. Then $Q$ is a
perfect matching and $PQ=Z$ consists entirely of triples. The
square rows and cycle equality are exactly (1) on the old sites
by the ordinary list reduction. In the enlarged list $H$ now fixes
precisely the $m$ separators, and $p'$ has only cycles of lengths
two and six. The full successor comparison and the injective
substitution prove universality for this restriction. In particular
two and three give a sharp threshold on the maximum run length.
