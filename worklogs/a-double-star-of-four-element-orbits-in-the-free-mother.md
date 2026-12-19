# A double star of four-element orbits in the free mother

Use the [centralizer test](a-centralizer-on-two-prefixes-in-the-six-step-mother.md)
in $F(P,R)$ with just $PR^{-1},P^3R^3$. In that test it suffices to
take $m=4r+1$ with $X,T$ commuting involutions acting regularly on
$r$ four-element orbits and fixing the remaining name. The tree
of $X$ cycles can be restricted to one edge joining two centres
of degree $r+1$, each with $r$ leaves.

Here a plane pair $(A,B)$ means a transitive pair on $n$ names
with $c(A)+c(B)+c(AB^{-1})=n+2$. Permutations act rightmost first.

## One permutation of the leaves

Take two plane pairs $(a,u)$ and $(b,w)$ on separate sets of
$n=2r+1$ names. Both $a,b$ have $r$ transpositions and a unique
fixed point. Use every identification $s$ from the first set to
the second with $sa=bs$. Put
$$
       v=s^{-1}ws,\qquad D=u v^{-1}.
$$
We can also require $D^2=1$. On the first set use one letter per
$a$ orbit, with $z_i=z_{ai}$ and the fixed letter set to one.
Use one word per cycle of $D$,
$$
                   \prod_{i\in C} z_i z_{v^{-1}i}^{-1}.           \tag{1}
$$
Write $A_r$ for the largest number of $s$ on any fixed two pairs
yielding $D^2=1$ and the trivial group in (1). Thus $r!2^r$ candidates
are available, and every remaining relator has length at most four.

**Claim.** With $S_N$ the unrestricted count and $II_j$ the number
of passing subgroup classes of index $j$ in the two-word test,
$$
        A_r\le 6(4r+1)\,II_{6(4r+1)}
            \le 13824(4r+1)\,S_{576(4r+1)},                       \tag{2}
$$
and for absolute constants $c,C$,
$$
        S_N\le \exp(cN)\sum_{r\le CN} A_r.                        \tag{3}
$$
Both anonymous plane pairs are rigid, since an automorphism fixes
the unique singleton and the pair is transitive.

## Building the two prefixes independently of the identification

Choose a subset of the transpositions of $a$ forming a spanning tree
on the $u$ cycles. Such a tree exists by transitivity. Write $p$ for
their product. Then $(p,u)$ is transitive with $c(p)+c(u)=n+1$,
and $c(p)+c(pa)=n+c(a)$ since $pa$ uses the complementary
transpositions. Similarly choose $q$ for $(b,w)$.

Identify the two fixed sites into one site $o$ and otherwise keep
the two sets disjoint. Extend each permutation by the identity.
Take
$$
           X=ab,\qquad U=u q,\qquad V=p w .
$$
They do not depend on $s$. The orbit of $o$ under $U,V$ reaches
all sites on either side. Indeed on the first side one may use $u$
and every nontrivial step of $p$, and on the second use $w$ and
every nontrivial step of $q$. Also $c(U)=c(u)+c(q)-1$,
$c(V)=c(p)+c(w)-1$, so $c(U)+c(V)=m+1$.
Consequently $L=VU^{-1}$ is full by the cycle inequality.

The two plane equalities and the complementary transposition counts
give
$$
\begin{aligned}
 c(U^{-1}X)+c(V^{-1}X)
 &= c(u^{-1}a)+c(qb)+c(pa)+c(w^{-1}b)-2\\
 &= (n+2-c(a)-c(u))+(n+c(b)-c(q))\\
 &\quad +(n+c(a)-c(p))+(n+2-c(b)-c(w))-2\\
 &=m+1 .
\end{aligned}
$$
Hence $H=U^{-1},J=XH$ are both prefixes of $L$. Use the same
numbering by $L$ for every $s$.

Define $T$ to interchange the corresponding sites under $s$,
fixing $o$. It commutes with $X$ and has exactly the stated
four-element orbits together with $X$. In the centralizer
presentation the positive words set $z_o=1$ and identify each
second-side letter as the inverse of its partner. Indeed $TX$
interchanges the two transpositions in each orbit by two swaps.
The permutation $F=T^{-1}V^{-1}T$ acts by $v^{-1}$ on the first
side. On the second side away from $o$ it fixes or interchanges
the two sites of each $b$ pair. There $U=q$ also stays inside
each pair. So all difference words there vanish letter by letter.
On the first side they give precisely (1).

This also describes the tree of $X$ cycles. The large $(X,U)$
orbit is the first side and the large $(X,V)$ orbit is the second,
with the other orbits individual pairs. Exchanging right ends
leaves the two centres joined by $r+1$ edges and isolates $r$
single edges. All $r!2^r$ choices have the maximal number of
components and zero residual shifts. The permutation $T$ reads
back $s$ directly on the fixed named sets. This proves (2).

## Recovering the unrestricted count

Use the existing [four-colour contraction](protected-contraction-to-expanding-bounded-crystallizations.md)
and [two opposite cycle normalizations](bounded-row-crystallization-normalization.md#simultaneously-bounding-both-opposite-families).
Their counting consequence in the mother coordinates is a table
$1,a,u,v$ on $O(N)$ sites with all triples connected, with
$a^2=(uv^{-1})^2=1$, and with $O(N)$ bits of inverse marks.
The six returns of the three letters and the three differences
normally generate. In particular $(a,u),(a,v)$ are plane by
the triple cycle equalities.

For any table with these two plane pairs the exact remaining
test is (1), using one pinned $a$ cycle, even when there are
several fixed points or none. Pin the $a,u$ arrows to one by
[plane pair elimination](five-returns-for-directed-walks-in-the-free-mother.md#extracting-the-smaller-group).
The $a,v$ chart gives $v$ arrows $g_i^{-1}g_{vi}$ with $g$ constant
on $a$ cycles and with one arbitrary common left factor.
Starting the remaining return at $v^{-1}$ gives (1) with
$z_i=g_i^{-1}$. Conversely every such assignment satisfies all
other returns. After one pin a nonconstant assignment gives a
nontrivial arrow by transitivity of $(a,v)$.

If $a$ has no fixed point, insert a fresh site immediately after the
same site $i$ in $u,v$, and make it fixed by $a$. The pairs stay
transitive. In each plane equality the two counts other than $c(a)$
are unchanged, since $u,v$ acquire an insertion, as do $ua,va$.
The permutation $D$ gains a singleton. Its new word identifies the
fresh letter with $z_i$, and wherever $v^{-1}$ formerly went to $i$
it now goes to the fresh site. Substitution restores (1).

Keep one fixed point of $a$. For each other fixed point $j$ add a
new site $j'$ fixed by $u,v$, extending $a$ by pairing $j$ with
$j'$. Transitivity is preserved and $c(a)$ is unchanged, $c(u)$
and $c(v)$ increase by one, and $ua,va$ each acquire an insertion.
The new $D$ singleton contributes an empty reduced word. This
preserves (1) and achieves exactly one fixed site. These two
operations invert using a bitmap of new sites and, if needed, the
one site created in the first operation.

Now retain $(a,u)$ and $(a,v)$ anonymously. Each is a connected
plane permutation pair on $2r+1$ sites, so together they have
$\exp(O(r))$ possible records. For example one can store a rooted
ordered spanning tree, the counts of further slots in its corners
and the noncrossing pairing of these slots. The two rigid pairs
plus their identification recover the table up to renaming. All
previous marks still cost $O(N)$ bits, proving (3).

[Checks of both changes of degree, the prefix construction and all signed returns](verify_double_star_orbits.py)
