# First returns for square-zero tree substitutions

Use the [four-block quotient](a-universal-four-block-quotient-with-one-full-return.md).
All permutations act on the right, so products run left to right.
The test below allows arbitrary lengths of the substituted paths and
arbitrary free cancellation. It applies also to the version with
general permutations in that note.

On $d$ darts suppose $(P,X)$ is a transitive plane pair, meaning
$c(P)+c(X)+c(PX)=d+2$. Put
$$
        Q'=P Q P^{-1},\qquad S=QX .
$$
Assume $S$ is full and
$$
              c(Q)+c(X)=c(Q')+c(Q'^{-1}S)=d+1.                    \tag{1}
$$
Write $v(i)$ for the $X$ cycle at $i$, and $a(i)=v(iP^{-1})$.
The bipartite incidence graph between $Q$ and $X$ cycles is a tree
by connectedness and (1). In the matching case this is the tree
of $X$ vertices joined by $Q$ edges, with extra singleton leaves
before suppression.

**Bound.** For a fixed named pair $P,X$ the number of $Q$ with
square-zero substitution is at most
$$
                     4^d\prod_{V\text{ cycle of }X}|V|! .          \tag{2}
$$
In particular this sector gives only exponentially many anonymous
triples if all $X$ cycles have bounded size. This includes the full
degree-four normalization. There is no disjointness requirement on
the two supports. A transitive plane pair itself costs $O(d)$ bits
anonymously, by a rooted ordered spanning tree of its bipartite
rotation system and a noncrossing matching of the remaining darts.

## Substitution and the potential

Use independent free letters $z_V$ for the $X$ vertices. The group
of differences is the free subgroup with basis
$z_o^{-1}z_V$ for $V\ne o$, where $o$ is one vertex. This follows
also by adjoining $z_o$ to that basis to recover the ambient free
group. The use of all the $z_V$ as separate letters will keep the
lengths even, including when one end is $o$.

There is a unique endomorphism $\Phi$ of the difference group with
$$
  \Phi\big(z_{v(i)}^{-1}z_{v(iQ)}\big)=z_{a(i)}^{-1}z_{a(iQ)}.      \tag{3}
$$
Indeed, at each $Q$ cycle omit its final step. The other steps
replace that node of the incidence tree by a path on its neighbours,
leaving a tree on the $X$ vertices. Its directed edge differences
are a basis, by multiplying along tree paths and using the reverse
substitution from the rooted vertex basis. The omitted equations
follow by telescoping. For partial matchings this is precisely
replacing each tree edge by the oriented tree path between its two
image endpoints. The equations equating the two sides inside the
difference group are the group test in the four-block note, after
rearranging $h_i=h_{iQ}$ with $h_i=z_{v(i)}z_{a(i)}^{-1}$.
If $\Phi^2$ sends every element to one, this test passes. Indeed in
the quotient every word equals its first and hence its second image.

Define
$$
                   F_V=\Phi(z_o^{-1}z_V).
$$
Then $\Phi^2$ is trivial precisely when $F_{a(i)}=F_{a(iQ)}$ for
all $i$, by applying $\Phi$ to (3). Put in one class all darts
with a common value of $F_{v(i)}$. Thus **every $Q'$ cycle stays
inside a class**, since $Q'$ sends $iP^{-1}$ to $(iQ)P^{-1}$.

## Reading the classes without recording the words

Let $T$ be the permutation that on each class is the first return
of $S$ to that class. As $S$ is full, $T$ has exactly one cycle per
class. We recover $T$ using the following local constraint.
$$
                    \tau=T X^{-1},\qquad a(i\tau)=a(i).            \tag{4}
$$
To prove (4), start with $i_0=i$ and let $i_j=iS^j$ up to the
first positive return $i_\ell=iT$. The product of the $2\ell$
individual letters below freely reduces to the identity.
$$
             \prod_{j=0}^{\ell-1} z_{a(i_j)}^{-1} z_{a(i_jQ)} .
$$
In fact the product of the first $k$ factors equals
$F_{v(i_0)}^{-1}F_{v(i_k)}$ by (3), since the following $X$ step
does not change the vertex. No product of $k$ factors with
$0<k<\ell$ is trivial.

In a free reduction the first negative letter must cancel with a
positive letter, at an even position $2k$. All intervening letters
have already cancelled against each other, since cancellation uses
adjacent inverse pairs. Consequently the prefix of $k$ factors is
trivial. First return forces $k=\ell$, even if the word contains
nested cancellations of unbounded depth. Comparing the endpoint
letters gives $a(i_0)=a(i_{\ell-1}Q)=a(iT X^{-1})$, proving (4).

## Decoder

For each $X$ vertex $V$, record $\tau$ on the $|V|$ darts in
$a^{-1}(V)$. This costs the factorial product in (2). Compute
$T=\tau X$, thereby obtaining both the classes and the cyclic
order on each. By (1), $Q'$ is a noncrossing permutation in the
order of $S$. One direct verification is to factor $Q'^{-1}$
minimally into transpositions and multiply $S$ on the left by
them in the required order. Every step must split a cycle. For
each cycle $(b_1,\ldots,b_s)$ of $Q'$ one can first apply
$(b_1\,b_2)$, then $(b_1\,b_3)$ through $(b_1\,b_s)$, since the
net left multiplier is the inverse cycle in our product convention.
The successive splits require the $b_j$ to occur in that forward
order on $S$. They leave one interval per gap, and every other
cycle must stay in one such interval. This proves the assertion.

Each $Q'$ cycle is internal to a class, where $T$ retains exactly
the order of $S$. Thus record a noncrossing partition separately
on each $T$ cycle, taking the forward cyclic order on each part.
For a cycle of length $b$ this costs the Catalan count
$\binom{2b}{b}/(b+1)\le 4^b$. Their product is at most $4^d$.
Recover $Q=P^{-1}Q'P$. This proves (2) with no need to encode
the $F$ words or the duration of any return.

The argument uses the raw free letters in (3). For a higher power,
differences of later potentials need not be pairs of single letters.
The same first-letter argument alone gives no bound for arbitrary
nilpotent substitutions.

## Unbounded first returns really occur

For $m\ge1$ let the tree be the path
$$
        L_0,\ldots,L_{m-1},C,R_{m-1},\ldots,R_0.
$$
Give each vertex four darts, with $X$ orders $(0,2,3,1)$ at $L_j$,
$(0,1,3,2)$ at $R_j$ and $(0,1,2,3)$ at $C$. For each $j$ let $a_j$
be dart 1 of $L_{j+1}$ and $b_j$ dart 1 of $R_{j+1}$, using darts
0 and 1 of $C$ respectively at the last step. With a dot selecting
a dart, take
$$
\begin{array}{c|l}
 Q &(L_j.0,a_j),\ (R_j.0,b_j)\\
 P &(L_j.0,L_j.2),\ (R_j.0,L_j.3),\ (a_j,R_j.2),\ (b_j,R_j.3).
\end{array}
$$
Complete $P$ by $(L_0.1,R_0.1)$ and $(C.2,C.3)$.
The $P$ chart is a chain of triangles with parallel pairs at
the two ends and consecutive loop ends. The two incident pieces
at each $R_j$ occupy separate intervals, giving a connected plane
rotation. The $Q'$ pairs join corresponding darts 2 and 3 of
$L_j,R_j$. Together $Q,Q'$ give a ladder with opposite orders on
the parallel pairs, again plane, which gives (1).

Both inward tree steps at level $j$ have the same image
$z_{L_j}^{-1}z_{R_j}$. Hence $F_{L_j}=F_{R_j}$ and the substitution
is square-zero. The image of the path from $L_0$ to $R_0$ consists
of $m$ such factors followed by their inverses in reverse order.
It has no shorter trivial prefix in whole factors. Starting at
$L_0.0$, the contour $S$ follows this path and may take extra
$Q$-fixed steps at interior vertices. The first return to that
class thus takes at least $2m$ steps.

[Checker for first returns, recovery, and arbitrarily long nested cancellations](verify_square_zero_tree_returns.py)
