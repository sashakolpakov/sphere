# The subgroup behind the six product equations

In the [six-equation lift](six_equation_lift.md) on $m$ names,
put $h=q^{-1}\ell$ and $\tau=(1,\ldots,m)$. All permutations
act on the left. The two chord tests reduce precisely to
$$
      |q|+|\ell|=|h|,\qquad h\preceq\tau,\qquad e\preceq\tau,     \tag{1}
$$
where $|p|=m-c(p)$ and the order uses transposition length.
On each joint orbit the coefficient action is therefore a
transitive four-factor system with cycle sum twice the orbit
size plus two.

Here are three restrictions on an attempt to get many lifts.

1. **No permutation of the coefficient orbits is available.**
   Every passing $T$ preserves each orbit of $\langle h,e\rangle$.
   The problem splits as a direct product over these orbits.
2. **Regular quotients are forced.** On each orbit, write $G$
   for the image of $\langle q,\ell,e\rangle$ and $G_i$ for a
   point stabilizer. Every chain of subgroups from $G$ down to
   a subgroup containing $G_i$, each normal in the previous
   one, gives block actions respected by $T$. The induced $T$
   at every stage is determined by the named coefficients.
   If $G_i$ is subnormal there is at most one $T$.
3. On a transitive orbit of size $m$ with $G_i$ subnormal the
   number of simultaneous types, even allowing the coefficients
   to vary, satisfies
   $$
        \log(1+\#\text{types})\le
                   \frac{(\log m)^2}{\log 2}+O(\log(2m)).        \tag{2}
   $$
   On any regular quotient of the whole transitive coefficient
   action, at least one of $q,\ell$ is the identity.

The uniqueness conclusion also applies on all orbits independently.
Since (1) uses only a fixed number of noncrossing prefixes, the
total named count in this subnormal case is at most exponential.

## The two noncrossing tests

In the first line of the chord table each connection from $5_i$
to $8_{qi}$ is doubled by a parallel one from $6_i$ to $7_{qi}$.
Removing the latter preserves and reflects noncrossing, since the
doubled ends are consecutive and in opposite order. Group the
remaining endpoints as $(5_i,8_i)$ and $(11_i,3_i)$.
Chords join the second member of each group to the first member
of the group prescribed by the permutation $P$ acting as $q^{-1}$
on odd groups and $\ell$ on even groups. If $R$ is the long
cycle on these $2m$ groups, the test is $P\preceq R$. Indeed the
product of the full endpoint cycle with the pairing acts as $P$
and $RP^{-1}$ on the two positions, so the maximum cycle count
is exactly the prefix condition. Squaring $P^{-1}R$ on odd
groups gives $q\tau\ell^{-1}$. Hence the test reads
$$
          |q|+|\ell|+|h^{-1}\tau|=m-1.
$$
This is the first two conditions of (1) by the triangle inequality.
In the second line undo the two nested internal pairs in each chunk.
The endpoints remaining are $10_i,2_{ei}$, paired by the same
two-position rule with permutation $e$.

Equality of lengths in $q^{-1}\ell=h$ implies that each $h$
cycle is an orbit of $\langle q,\ell\rangle$. Concatenate
shortest transposition words and observe that every transposition
joins. Also both $q^{-1}$ and $\ell$ are prefixes of $\tau$,
since a right factor in a length-additive product is a prefix as
well by conjugacy invariance of length.

## The coefficient orbits

Given a function $u$ constant on each $\langle h,e\rangle$ orbit,
use $z_i=u_i u_{T^{-1}i}^{-1}$ in the group test. Then
$D_i=u_i u_{T^{-3}i}^{-1}$. Since
$$
                 T^{-1}q T^{-3}=e^{-1}T^{-3}\ell^{-1},
$$
the left side $D_i z_{q T^{-3}i}$ becomes
$u_i u_{e^{-1}T^{-3}\ell^{-1} i}^{-1}=D_{\ell^{-1}i}$.
Thus $u$ is also $T$-invariant. Taking two-valued functions proves
the orbit statement, and the equations now separate.

Restrict to a single orbit, retaining the notation $m$ for its size.
Prefixes restrict to prefixes of the induced cyclic order by deletion
of whole blocks in a noncrossing partition. Since $h,e$ are transitive
together we have
$$
                  c(h)+c(e)+c(e^{-1}h)=m+2 .
$$
Indeed start with $h,\tau$ at equality, then split the second
permutation by successive transpositions down to $e$. The joint
orbits remain transitive since all $e$ orbits refine the intermediate
second orbits. At each step one cycle count gains one and the product
count can lose at most one, so equality persists by the cycle inequality.
Adding the length equality gives
$$
                 c(q)+c(\ell)+c(e)+c(e^{-1}h)=2m+2.             \tag{3}
$$
The four factors $q^{-1},\ell,(e^{-1}h)^{-1},e^{-1}$ multiply to
one. At a block quotient on $b$ names, each cycle lifts to at most
$m/b$ cycles, so the quotient cycle sum is strictly greater than
$2b$. It is even and at most $2b+2$ by transitivity. This last
bound follows by expanding the product into transpositions,
which must have at least $b-1$ joins and equally many splits.
Thus equality holds. The split into the triple $h,e,e^{-1}h$
and the factorization of $h$ still has both equalities, by
the triple inequality and length subadditivity. On a regular
quotient any nonidentity permutation of the image moves every
point and has length at least $b/2$. Hence $q,\ell$ cannot both
survive, since their lengths add to at most $b-1$.

## The mother and normal generation

Use a free mother $F=F(q,e,d)$, with $d$ acting by $T^{-1}$.
Use the coefficient subgroup
$$
              J=\langle q,e,\ell\rangle,\qquad
              \ell=d^{-3}q^{-1}d^{-1}e^{-1}d^3 .
$$
This is free of rank three by the independent exponent vectors.
Write $S$ for a point stabilizer in $F$, $L=S\cap J$.
The group test is exactly $S=\langle\!\langle L\rangle\!\rangle_S$.
To see this, choose access paths in $J$, possible by transitivity.
Killing all $J$ loops based at the root makes the $q,e,\ell$
arrows have identity labels in these coordinates. With label
$z_i$ at the $d$ arrow from $i$, read
$$
                      d q d^3=e^{-1}d^3\ell^{-1}
$$
in traversal order from the right. The label equation is
$D_i z_{q T^{-3} i}=D_{\ell^{-1}i}$. Conversely those equations
kill all $J$ loops by the displayed identity. This is a Schreier
presentation of the asserted quotient.

For clarity, the displayed formula for $\ell$ and the identity use
$d^{-1}=T$ in the permutation action. The path calculation reverses
the string of factors when multiplying labels.

## The forced tower and its count

Apply the [normal-step argument for the square](forced-subnormal-blocks-and-two-free-returns-at-every-doubling.md#why-the-unknown-generator-respects-the-tower)
with rank three in place of two. Here are the details that determine
the actual block permutations. For $S\le U\le F$ put $A=U\cap J$.
Then $U=AS$ and $[J:A]=[F:U]=b$. Thus $A$ normally generates $U$
and both are free of rank $1+2b$. The inclusion on abelianizations
is unimodular. For $L\le M\triangleleft A$, the normal closure $N$
of $M$ in $U$ contains $S$ and has $N\cap A=M$. Indeed represent
$A/M$ faithfully by unitary permutation matrices. Express a basis
of $A$ in a basis of $U$ and apply the
[matrix word lemma](a-matrix-count-for-group-equations-by-independent-translations.md)
to extend this homomorphism to $U$. Its kernel contains $N$ and
intersects $A$ precisely in $M$. Thus the quotient of $U$ by $N$
is $A/M$. Starting at $F$, each next subgroup is the specified
normal closure in the previous subgroup, independently of the lift.
The action on its cosets is identified with the coefficient blocks
by the transitive $J$ action. This proves the uniqueness assertions.

For the count, the based return words of the four factors in (3)
normally generate the coefficient stabilizer on any transitive
quotient at equality. To see this use three free generators, taking
the fourth factor to be the inverse product. On the Schreier graph
with $3b$ arrows, the returns of the four factors read each arrow once
in each direction. The graph on returns joining opposite uses is
connected. Indeed at each name the turns of the three individual
circuits and the inverse product connect the six local arrow ends
in a single cycle. Remove the edges corresponding to a spanning
tree of the Schreier graph. The return graph remains connected
since any cut confined to removed edges gives an even subgraph
of a tree by summing circuits modulo two. Its $2b+2$ vertices
now have $2b+1$ edges, so it is a tree. After setting the original
tree labels to one, leaf elimination kills every remaining arrow.

In a normal step $b\to br$ the based returns have orders $s_i$
on the $r$ children. Each cycle lifts to $r/s_i$ cycles, so (3) gives
$$
                     \sum_i (r-r/s_i)=2r-2.
$$
There are at most three nontrivial orders, at most two for $r=2$.
Their positions and values determine the normal subgroup, because
it is normally generated in the old subgroup by these powers of
the old returns. They lie in the new subgroup, and every upstairs
return is conjugate to one of them by an element of the old subgroup.
This gives at most $C b^{a(r)}r^3$ choices with $a(2)=2$ and
$a(r)=3$ for $r>2$. The number of ordered factor sequences is
polynomial in $m$, for instance by coding each factor in at most
$2\log_2 r+1$ bits. Finally $a(r)\le2\log r/\log 2$, and
$2\sum\log b\log r\le(\log m)^2$ by telescoping squares.
This proves (2).

[Verification of the two prefix tests and the orbit substitution](verify_six_equation_quotients.py).
