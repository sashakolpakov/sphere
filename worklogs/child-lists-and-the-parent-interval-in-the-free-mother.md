# Child lists and the parent interval in the free mother

The [parent construction](all-parent-choices-in-one-cycle-of-the-free-mother.md)
has a second price in which all inherited products disappear.
One has exactly $m!$ inputs $0\le k_j<j$ for $1\le j\le m$.
Use the mother $F(t,p,q)$ with returns $t,p,q,pt,qt,qp^{-1}$.

Choose a basis $A_1,\ldots,A_m$ in $F_m$ measured in any common
free basis. Start with $V_0=1$. In increasing $j$ set
$$
 p_j=\max\big(\{k_j\}\cup\{s<j:k_s=k_j\}\big),\qquad
 V_j^{-1}=\prod_{p_j<t<j} V_t A_t^{[k_t>k_j]}.                  \tag{1}
$$
Use increasing $t$. Only the interval from the previous sibling
is used when there is one. Write
$$
                      b=\sum_{j=1}^m (|A_j|+|V_j|).             \tag{2}
$$
No product of earlier $A$ along an ancestor chain is charged
separately. One can equivalently take $L_j=V_jA_j$ as the
independent basis, solving (1) successively for $V_j,A_j$.
This is a triangular basis change.

Let $K(m,b)$ count parent sequences admitting cost at most $b$,
and $n_j$ be the ordered list of children of $j$ in increasing
order. Then
$$
 \begin{split}
 K(m,b)&\le E_{m,b},\\
 K(m,b)&\le \binom{2m}{m}
          \sum_{M=8m+2}^{8m+2+2b}48M S_{2M}.                   \tag{3}
 \end{split}
$$
The first count is the [one-walk test](one-walk-in-a-free-group-for-the-unrestricted-mother.md).
The second is a direct bound for unmarked outputs. In particular
an unbounded $\log(1+K(m,b))/(m+b)$ suffices.

## The two rows

The identity in $F_m$ is
$$
              \prod_{i=1}^m V_i A_i =
                 \prod_{i=0}^m \left(V_i\prod_{t\in n_i} A_t\right).
                                                                    \tag{4}
$$
Here is a simultaneous induction on all suffixes. Through time $j$,
for every $-1\le h\le j$ one has
$$
       \prod_{h<i\le j} V_i A_i^{[k_i>h]}
       =\prod_{h<i\le j}
                     \left(V_i\prod_{\substack{t\le j\\ k_t=i}} A_t\right).
                                                                    \tag{5}
$$
Both sides use increasing indices. Set $A_0=1$ and take the
extra factor at $i=0$ on the left to be one. For $h=-1$
this gives (4) through time $j$.

At time $j$ let $k=k_j$. The induction hypothesis for $h=k$
gives the old suffix on the right as
$W=\prod_{k<t<j}V_t A_t^{[k_t>k]}$. This word equals $V_j^{-1}$.
Indeed on the first visit to parent $k$ this is (1). At any
later visit the part up to and including the previous visit
cancels by that earlier identity, since the factor at the
earlier visit is just $V_{p_j}$. This gives (1) again.

For $h\ge k$ both old sides simply append $V_j$ whenever $h<j$.
For $h<k$, the left side appends $V_j A_j$. On the right insert
$A_j$ before the old suffix $W$ and append $V_j$. These are
the same change because $W V_j=1$. The new empty suffix and
the base case $j=0$ are automatic.

For the walk, at site $i$ use first source $i$ if $i>0$ and
then all target visits for $n_i$. Use walk value $V_1\cdots V_i$
throughout the site, with the empty product at zero. The first
visit is at zero because $k_1=0$. Equality (4) gives the
conjugated product identity by removing the common final walk
value. Conjugated source words recover the $A_i$ inductively,
since $V_i$ uses only earlier $A$. This gives both generation
conditions and the price (2). A target is assigned to the last
source already visited, or to zero before the first source.
Thus every $k_j$ is recovered and the first bound of (3) follows.

## Relationship with the old price

Use the notation $D_j,a_j,u_j$ of the parent construction,
so $a_j$ was the old successor of $k_j$ at insertion. In (4) put
$$
            A_j=D_{a_j}^{-1}D_j,\qquad V_j=u_{j-1}D_{a_j}.
$$
These are the same words as in (1). To check this define $a_0=0$.
At every stage, for the current successor permutation $\sigma$,
$$
                D_{\sigma i}=D_{a_i}\prod_{t\in n_i} A_t.
$$
Indeed a vertex starts with successor $a_i$ and every child
extends its product on the right by the indicated difference.
The final successor of the last vertex is its own $a_j$. The
two rows of (4) through time $j$ are therefore the old products
with the last gap dropped. The old prefix $f_j$ before the
chosen parent gives $f_j D_{a_j}$ immediately after that parent
in the old second row before insertion. The whole old row up
to the omitted gap is $f_{j-1}D_{j-1}$. Hence the inverse of
the suffix after the parent is
$D_{j-1}^{-1} f_{j-1}^{-1} f_j D_{a_j}=V_j$, just as in the
induction. This also covers the first insertion.

For example take $k_j=0$ throughout and $A_j$ distinct unit
letters. The words $V_j$ are empty. In these coordinates each
$D_j$ reads the first $j$ letters, so the old price was $m^2$
and (2) is $m$. The comparison is in the same coordinates.
Both tests allow optimization, and one can use the smaller
result for each input.

## Direct action and ordered trees

In (4) replace $V_0$ on **both** sides by the inverse of the
common product, at the beginning. The two rows now read one.
Write $d\le 2b$ for the total length with this closing word.
Use the signed construction with $m$ active symbols $A_i$
and $m+1$ neutrals $V_i$, as in the
[direct action](all-parent-choices-in-one-cycle-of-the-free-mother.md#direct-count-of-unmarked-outputs).
This argument applies even if the children are listed in an
arbitrary order on an arbitrary rooted tree, provided the
product and generation conditions hold.

Here are the changes in the proof of the direct action.
Let $P,Q$ be the two cyclic orders of symbols. The endpoint
circuit is governed by $P^{-1} Q$. This is exactly the traversal
of the ordered tree using $V_i$ on entry to a vertex and $A_i$
on exit, with no exit symbol for zero. Indeed the successor of
$V_i$ is the entry of the first child or the exit of $i$.
The successor of $A_i$ is the entry of the next sibling or
the exit of its parent, returning to $V_0$ at the end. Thus
there is one endpoint circuit. The transfer at the start of
each $A_i$ is cancelled at the finish after the transfers of
all descendants have cancelled.

For the rank argument set $P_i=V_1\cdots V_i$, $P_0=1$.
The conjugators in the two-product argument are now
$P_{k_i} P_i^{-1}$. They recover the $P_i$ along the tree,
so the same rank proof gives $m$ and the same integration
of the signed relations applies. Write $a_i,b_i$ for the
values in the first row just after neutral $V_i$ and just
before the next neutral. Then $a_0=b_0$. In the second row
the same two values bound the list of children of $i$.
Across a child $t$ the value changes from $y_t^{-1}a_t$
to $y_t^{-1}b_t$, with $y_t$ its signed generator. Hence
$$
                         a_i^{-1} b_i
                            =\prod_{t\in n_i} a_t^{-1} b_t .
$$
From the leaves up all these differences are one. As in the
direct action the homomorphism on the graph of alternating
components therefore kills the active loops, hence the whole
group by normal generation. All neutral differences are now
one too, so all the $a_i,b_i$ coincide. Consequently every
$y_t$ is one. The degree is $M=8m+2+d$. The second vector
of list sizes has $\binom{2m}{m}$ choices by weak composition,
giving the second bound in (3).

[Checks of products, earlier prices, endpoint traversal and actions](verify_child_list_intervals.py)
