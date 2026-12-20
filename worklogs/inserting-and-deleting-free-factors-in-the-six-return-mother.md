# Insertions and deletions in the six-return mother

Use the mother $F(t,p,q)$ and its first returns
$t,p,q,pt,qt,qp^{-1}$. This is a sufficient test directly on
a matching of $2n$ instants. At each first occurrence insert
a factor in **any** gap of an ordered list. At the other
occurrence delete that factor. Begin and end with the empty
list. Insertions and deletions can alternate arbitrarily.
An edit leaves the relative order of the other live factors
unchanged.

Let $z_1,\ldots,z_n$ be a free basis of $F_n$, indexed by
insertion time. Measure reduced lengths in any other common
free basis. At edit $a$ let $P_a$ be the product strictly to
the left of the edited factor. This product is the same before
and after the edit. Charge
$$
     b=\sum_i|z_i|+\sum_{a=1}^{2n-1}|P_a^{-1}P_{a+1}|.            \tag{1}
$$
The second sum charges just the intervening product in the
list **after** edit $a$. On moving left read it backwards
with inverses. Thus a live factor that survives many steps need
never be charged in full again. At insertion or deletion one
can also use a gap immediately on the other side of the factor
at additional total cost at most $4\sum_i |z_i|$.

Let $T_{n,B}$ count matching patterns achievable at $b\le B$,
allowing the choices of gaps and basis to depend on the pattern.
Then for an absolute $K$,
$$
 T_{n,B}\le K^{n+B}\sum_{j=7n-2}^{7n-2+B} j\,S_{4j}.                 \tag{2}
$$
In particular it suffices to have unbounded $\log T_{n,B}/B$.
The degrees used below are exact. No residual finite quotient or
second coset lift is needed.

## One boundary comparison

Give a first occurrence sign $+1$, a last occurrence sign $-1$,
and write $i(a)$ for the factor. Put
$$
        L_a=P_a z_{i(a)}^{\epsilon_a} P_a^{-1}.
$$
The current total product changes by left multiplication by
$L_a$. Consequently
$$
                   L_{2n}\cdots L_1=1.                         \tag{3}
$$
The positive $L_a$ form a basis. Each is the next independent
letter conjugated by a word on previously inserted letters,
which gives a triangular inverse. This argument works also
when a factor is deleted before most others are inserted.

Use the matching action of $C_\infty*C_2$ in the
[direct product test](direct-product-generation-on-the-schreier-graph-of-any-matching.md).
Make the following two lists in **reverse** time order.

* In both lists put the same $2n-1$ step symbols between
  successive visits. On the step from edit $a$ to edit $a-1$
  the second label is $P_a^{-1}P_{a-1}$.
* In the first list alone put an active dart at each visit,
  with second label $z_{i(a)}^{\epsilon_a}$. Pair the two
  active darts for each factor.

The boundary is the first list followed by the reversed,
inverted second list. Pair each step with its inverse.
This differs from the [two-order walk](one-walk-in-a-free-group-for-the-unrestricted-mother.md)
in placing **both** active darts on the same list. The first
and last edit have empty preceding product. Hence by (3) the
second labels on each list multiply to one.

The graph $\Gamma$ before adding the active darts is just a
path. The step in the other list identifies the corresponding
ends on the two copies. At each visit the gap in the second
list equates the two ends of the active dart in the first,
including the two gaps at the extremes by the cyclic boundary
convention. Thus pairing the active darts identifies the two
visits and adds a loop. There are $n$ vertices, $r=3n-1$
edges and rank $2n$.

For the first labels choose a spanning tree of the step graph
and use one distinct free letter on each of its $n$ non-tree
edges, with trivial labels on the tree and on all active loops.
Their boundary product cancels. The projections of based step
loops generate the first factor. For the second factor, follow
the step path to a positive visit, read its loop and return
along the inverse path. The value is $(1,L_a)$. These generate
the second factor by triangularity. Thus the two labels generate
$F_n\times F_n$ jointly. The total length counted once per edge
is $n+b$. The signed walk construction therefore uses
$$
                j=2r+n+b=7n-2+b
$$
and gives a trivial first-return quotient in degree $j$,
hence a record at size $4j$. The consecutive run of $2n-1$
step darts on the second list determines all step partners.
Marking its start in the rooted matching costs at most $2r$
choices. The remaining darts give exactly the matching of edit
times, proving (2).

## Reading the changing row

For a word $t_1,\ldots,t_k$ on $h$ sites, first insert
$\mu_h,\ldots,\mu_1$ in that order, always at the start.
For $i=1,\ldots,k$ insert $R_i$ just before the entire block
at $t_i$. Finally delete the whole list from left to right.
Take $\mu_s,R_i$ to be a free basis. With $D_s$ the current
block product this performs $D_{t_i}\gets R_iD_{t_i}$. Thus
for $n=h+k$ the price in (1) is at most three times the
[changing row price](a-changing-row-of-free-words-in-the-mother.md).
The only extra steps are the initial prefix before the first
inserted $R_i$ and the final return to the start. The first
uses only $\mu$'s. In the second, the prefix excludes the last
updated block. Both prefixes can be estimated separately by the total
letter inventory. The matching determines the word by scanning the
deletions, since each named $\mu_s$ ends its own block.

One can instead omit all initial letters and start with empty
blocks. Then $n=k$. The deletion sequence lists the indices
sorted by increasing $t_i$, breaking ties by **decreasing**
$i$. A weak composition of $k$ into $h$ parts suffices for
recovery, at cost at most $2^{h+k}$ choices and with no loss
if the multiplicities are fixed. In particular arbitrary
permutations in successive complete rounds are recoverable.

## Which changes of basis can help

Suppose at most $q$ factors have cyclically reduced length
greater than two. Then the number of patterns at cost at most
$B$ is at most $C^{n+B}(2q-1)!!$, with value one for the
double factorial at zero. Indeed replacing $z_i$ by its cyclic
reduction and carrying its conjugating word on the right of
both $P_a$ leaves (3) unchanged and costs at most $2B$.
A common left multiplication restores initial value one.
Use the [forest argument](one-walk-in-a-free-group-for-the-unrestricted-mother.md#where-a-factorial-number-can-enter)
on the boundary comparison. Record the long pairs freely
on their $2q$ marked ends. Short pairs still use reversed slot
orders and independent exponent columns, so the closed walks in
the forest still determine those pairs up to the same exponential
factor. This includes the case where all live interval products
are shortened using just differences of individual letters.

[Checks of the matchings, the two projections and the six first returns](verify_live_factor_mother.py)
