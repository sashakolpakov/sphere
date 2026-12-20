# Switching square roots in the braid mother

Use the [two tables](matching-cycles-of-the-braid-word-in-the-free-mother.md)
for $F(U,V)$ with $W=UVU(VUV)^{-1}$. Write
$$
              K=VU,\qquad T=UK,\qquad E=W^{-1}T=K^3 T^{-1}=VUV .
$$
Permutations act rightmost first. Assume $K$ full, $c(U)+c(V)+c(W)=n+2$
and the square group
$$
                 \langle x_i\mid x_{K i} x_{K^2 i}=x_{T i}\rangle
$$
trivial. Everything below needs only the absence of additive
characters modulo two. In particular we do not need a fixed
cycle type of $E$.

Replace $E$ by **any** square root $E'$ of $E^2$, with
$\sigma=E'^{-1}E$. Take
$$
   T'=\sigma T,\qquad U'=\sigma U,\qquad V'=V\sigma^{-1}.
$$
Then $K$ stays fixed and
$$
                     W'=\sigma W\sigma^{-1}.                    \tag{1}
$$
Indeed $T=E^{-1}K^3$ and $W=E^{-1}K^3 E^{-1}$. Conjugating
by $E$ gives $K^3 E^{-2}$ which is the same for $E'$.
In particular $T'=W'E'$.


### A rank bound from a changed set of orbits

Let $o'$ count the orbits of $U',W'$, and write $L^*h$
for the vector with entries $h_{L i}$. Over the binary field
let $H'$ consist of functions constant on these orbits. Then
$$
       o'-1=\operatorname{rank}\left(
       (\sigma^*-I)(E'^*-I)\big|_{H'}\right).                   \tag{2}
$$
For $h\in H'$ put $x_i=h_{K i}-h_i$. This solves the changed
square since $K^2=(W'^{-1}U') K U'$, and the square rows above
are just $x_i+x_{K i}=x_{U' i}$ with $i$ shifted by $K$.
Also $h_{K i}=h_{U' K i}=h_{W'E' i}=h_{E'i}$. Thus the
defect in the original equations is
$T^*(\sigma^*-I)(E'^*-I)h$. If this is zero, $x=0$ by the
original group test, so $h$ is constant by fullness of $K$.
This proves (2).

For example, any selected two-cycles of $E$ may be replaced
by fixed points. Conversely on any set of its fixed points
one may insert disjoint two-cycles. Do either or both on
disjoint sets. On the removed pairs $E'=1$ and on the new
pairs $E'=\sigma$ is involutive, so the right side vanishes.
Thus **every** such change leaves the first table transitive.
Its cycle inequality and (1) imply
$$
                   c(U')+c(V')\le c(U)+c(V).                    \tag{3}
$$
Here $W'^{-1}U'$ is conjugate to $V'$.


## The forest on fixed sites

Let $S=\operatorname{Fix}E=\{i:T i=W i\}$. On $S$ take the
first returns $r,s$ of $U,V^{-1}$ respectively, skipping all
other sites. The incidence graph of $r,s$ has one edge per
site between its two cycles. **It is a forest.**

Indeed suppose a simple cycle there has $2p$ edges, including
the parallel case $p=1$. Match the two edges at each of its
$p$ distinct $r$ vertices. This involution $\sigma$ on $S$
extended by the identity gives one of the permitted changes
above. Each transposition splits an $r$ cycle, for a gain of
$p$. Acting on $s$, the first $p-1$ transpositions along the
cycle join distinct cycles, then the last splits one, a gain
of $2-p$. The changes in $c(U)$ and $c(V)$ are these very
changes since first return commutes with left multiplication
by a permutation supported on $S$, and $V'^{-1}=\sigma V^{-1}$.
This contradicts (3).

At most $4^{|S|}$ insertions of disjoint two-cycles on $S$
can preserve the cycle sum. Indeed they must give
$$
       c(\sigma r)+c(\sigma s)=c(r)+c(s).
$$
On a tree of $l$ edges, $r^{-1}s$ is a single cycle since
$c(r)+c(s)=l+1$ there and the pair is transitive. Thus
$|r^{-1}s|=|r|+|s|$ on the whole forest, where bars denote
transposition lengths. The equality on the changes says
$$
       |(\sigma r)^{-1}|+|\sigma s|=|r^{-1}s|.
$$
Consequently $(\sigma r)^{-1}$ is a prefix of $r^{-1}s$,
with at most the product of the Catalan numbers of the cycle
lengths as possibilities. This determines $\sigma$.


### Changes with longer cycles

For arbitrary $\sigma$ supported on $S$, still set
$T'=\sigma T$. The exact formula in this case is
$W'=\sigma W\sigma$ since $T\sigma T^{-1}=W\sigma W^{-1}$.
This need not be a conjugation. Write $w$ for the first return
of $W$ on $S$. The numerical test becomes
$$
   c(\sigma r)+c(\sigma s)+c(\sigma^2 w)
                 =c(r)+c(s)+c(w).                              \tag{4}
$$
In particular $c(\sigma^2 w)\ge c(w)$ since $r,s$ form a
forest. The only altered group equations, indexed by $i\in S$,
are
$$
               x_{U^{-1}i} x_{V i}=x_{\sigma i}.
$$
Indeed $E i=i$ implies $T^{-1}i=K^{-3}i$ and
$K^{-1}i=V i$.

If $r$ is a single cycle and $w=r$, (4) reduces to a single
plane equality. In this case $s=1$ by the forest, and
$(\sigma,\sigma r)$ is transitive with product $\sigma^2 r$.
There are at most exponentially many simultaneous classes of
such pairs by the [rotation pair bound](pinned-twisted-squares-with-equal-coefficients.md#counting-rooted-registrations).
The pair recovers $r$, so the prescribed order costs at most
$|S|$ ways to restore the names when $S$ is nonempty.

[Checks of switches, binary defect, forests and the changes of the rows](verify_switching_braid_roots.py)
