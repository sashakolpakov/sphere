# An independent permutation in the three-site return test

Take the [one-permutation Klein test](a-single-permutation-on-the-original-letters-in-the-klein-mother.md)
with $g$ indices and roles $U,V,Y$. Keep rightmost composition,
$C=\prod_i (U_i\,V_i\,Y_i)$ and any fixed coefficient $D$ with
$$
     \langle C,D\rangle\text{ transitive},\qquad
                       c(D)+c(DC)=2g+2.
$$
For **independent** permutations $\sigma,\tau\in S_g$ write
$$
   F U_i=U_{\tau i},\qquad F V_i=Y_{\sigma^{-1}i},\qquad
                        F Y_i=V_{\sigma i}.
$$
For a list of words $w$ let $[p;w]$ impose the product in
forward order on every cycle of $p$. Use $2g$ generators $x_i,h_i$.
The complete test for triviality is
$$
 [\sigma;x_i],\qquad [\tau;h_i],\qquad
 [\sigma\tau;h_i x_{\tau i}],\qquad [DF;z_j],                    \tag{1}
$$
where $z_{U_i}=h_i,\ z_{V_i}=x_{\sigma^{-1}i}^{-1},\
z_{Y_i}=x_i$.

At fixed $D$ let $L(D)$ count passing ordered pairs.
If $M_g$ is the previous maximum, then
$$
                      M_g\le\max_D L(D)\le 144g\,S_{6g}.          \tag{2}
$$
In particular the index reduction to $3g$ sites keeps every
previous choice and allows the $U$ action to change. The
normal-generation condition still applies to the full group.

## Proof in the mother

Use the free mother on the three nonidentity matchings of a
four-colour table. The matchings in order are
$$
                         1,\quad D^{-1},\quad C,\quad F.
$$
The first three form a connected plane anchor by the coefficient
condition. The [single moving matching presentation](one-colour-sphere-switch-action.md#the-full-positive-presentation-in-the-rooted-anchor)
pins this anchor and imposes the first returns of $F,DF,C^{-1}F$
on one list of $F$ labels. Indeed after pinning, every step
across $F$ followed by the inverse of one anchor step reads
just the $F$ label at its source.

The $F$ pairs from $Y_i$ to $V_{\sigma i}$ eliminate the
$V$ variables as displayed. The $U$ cycles of $F$ give
$[\tau;h_i]$. The map $C^{-1}F$ sends $V_i$ to $V_{\sigma^{-1} i}$,
reading $x_{\sigma^{-1}i}^{-1}$. These are the inverse
$\sigma$ words. It also sends $U_i$ through $Y_{\tau i}$ to
$U_{\sigma\tau i}$, giving the mixed words. This proves (1).
A pass has $6g$ tetrahedra. The 48 colour and shore choices
and at most $3g$ commuting renamings of the transitive anchor
give the right inequality. The action of $F$ recovers both
permutations. At $\tau=\sigma^{-1}$ the mixed words force
$h_i=x_{\sigma^{-1}i}^{-1}$ separately, proving the other
inequality.

## Three independent lists on the original generators

Let $D$ preserve the roles, acting by $u,v,y$ on $U,V,Y$ respectively.
Then the coefficient test becomes transitivity of $u,v,y$ and
$$
                 c(u)+c(v)+c(y)+c(u y v)=2g+2 .
$$
The last family of (1) splits into
$$
      [u\tau;h_i],\qquad
      [y\sigma^{-1} v\sigma;x_i x_{\sigma^{-1} v\sigma i}^{-1}] .
$$
Thus $\tau$ can be chosen to kill all $h$ even before using
the mixed words. Take any prefix of $u^{-1}$ for transposition
length, equivalently
$$
                      c(\tau)+c(u\tau)=g+c(u).
$$
This means precisely a noncrossing choice on each $u^{-1}$ cycle.
The incidence graph of $\tau,u\tau$ has $c(u)$ components and
is a forest by the equality. Delete leaves to kill the $h_i$.
The exact group on the $x_i$ is now given by
$$
 [\sigma;x_i],\qquad [\tau\sigma;x_i],\qquad
 [y\sigma^{-1} v\sigma;x_i x_{\sigma^{-1} v\sigma i}^{-1}].          \tag{3}
$$
The middle list follows by reading the mixed words at indices
$\tau i$. In particular the choice of the second permutation
can affect the group without altering the last comparison.


## Eliminate both moving lists at once

Write $k$ for the number of orbits of $\sigma,\tau$ together.
A necessary condition even for full binary rank is
$$
                    c(\sigma)+c(\tau)+c(\sigma\tau)=g+2k.         \tag{4}
$$
Under (4), use one symbol $p_i$ per index with one set to $1$ in
each orbit. The **only** remaining relations are
$$
                   [DF;p_{\pi j}^{-1}p_{\pi F j}],               \tag{5}
$$
where $\pi$ forgets the role. This is an isomorphism of
presented groups, including when the test fails. Thus $g-k$
generators suffice, also when neither permutation preserves the
other's cycles.

Here is a rank proof of necessity. For any pinned transitive
three-matching anchor $a_1,a_2,a_3$ on $m$ names with
$\sum_{i<j}c(a_i^{-1}a_j)=m+2$, put $r_i=a_i^{-1}F$.
Let $k_{ij}$ count joint orbits of $r_i,r_j$.
The binary incidence rows of the three cycle lists have at least
$\sum k_{ij}-1$ dependencies. For each pair and each orbit, add
the two corresponding sets of rows. To have a dependency among
these dependencies the selections at each site must agree on all
three pairs. They are then constant by joint transitivity, since
$r_i r_j^{-1}=a_i^{-1}a_j$. Full rank requires
$\sum_i c(r_i)\ge m+\sum k_{ij}-1$.
The three cycle inequalities
$$
            c(r_i)+c(r_j)+c(a_i^{-1}a_j)\le m+2k_{ij}
$$
give the reverse inequality on addition. Each is therefore sharp.
For $a_i=1,a_j=C$, the orbits are precisely the $k$ sets of all sites
above the joint index orbits. Substituting $c(F)=g+c(\tau)$,
$c(C^{-1}F)=c(\sigma)+c(\sigma\tau)$ proves (4).

For sufficiency of the elimination, draw the directed Schreier
graph with arrows $i\to\sigma i$ labelled $x_i$ and
$i\to\tau i$ labelled $h_i$. Use the $\sigma$ and $\tau$ words
for the first side of each arrow and the inverse mixed words for
the second. Every arrow occurs once on each side. Their incidence
graph has the pure and mixed words as vertices and arrows as
edges. At an index $i$ the two incoming and two outgoing ends
are joined in a single cyclic order. Indeed the pure words join
ends of the same type, and the mixed words join opposite types.

Choose a spanning forest of the Schreier graph, one tree per orbit.
The complementary arrows give a connected incidence graph in each
orbit. Otherwise a proper nonempty selection of words there would
have its boundary contained in the forest. The boundary has even
degree at each index because the words are closed walks. It would
therefore be empty, forcing the selection constant around every
index and hence on the orbit. By (4) the complementary edges
number $g+k$, exactly enough to make these incidence graphs trees.
Integrate the labels on the spanning forest from the chosen roots
to get $p_i$. Change each label $w:i\to j$ to $p_i w p_j^{-1}$.
The forest labels are now trivial. Deleting leaves of each
incidence tree kills every other label. Consequently
$$
         x_i=p_i^{-1}p_{\sigma i},\qquad h_i=p_i^{-1}p_{\tau i}.
$$
Conversely these expressions telescope on all three lists, and
recover every $p_i$ by tree integration. This proves (5) by
substitution in (1).


## A test using only equalities of differences

There is a second sharp equality to use before choosing
relations. Let $l$ count the joint orbits of $D,F$. Require
$$
                     c(D)+c(F)+c(DF)=3g+2l.                     \tag{6}
$$
This is necessary by the same rank proof for $a_i=1,a_j=D^{-1}$.
Under (4) and (6) introduce one symbol $q_d$ per cycle $d$ of $D$,
setting one to $1$ per joint orbit of $D,F$. Continue to pin the
$p$ as before. Write $d(j)$ for the cycle containing $j$. The
entire group has the following presentation
$$
             q_{d(j)}p_{\pi j}^{-1}
                   = q_{d(F j)}p_{\pi F j}^{-1}
                        \qquad (j\text{ any site}).               \tag{7}
$$
One may omit one equality in each $F$ cycle. Concretely impose
$$
\begin{aligned}
 q_{d(Y_i)}p_i^{-1}&=q_{d(V_{\sigma i})}p_{\sigma i}^{-1},\\
 q_{d(U_i)}p_i^{-1}&=q_{d(U_{\tau i})}p_{\tau i}^{-1}.
\end{aligned}
$$

To see this, apply the same spanning forest argument to the
$D,F$ Schreier graph with labels $1$ on the $D$ arrows and
$z$ on $F$. The $D$ words are vacuous. The $F$ words already
telescope in (5). The mixed words are precisely the $DF$ words.
By (6) they are equivalent to the existence of unique normalized
potentials constant on $D$ cycles with
$z_j=q_{d(j)}^{-1}q_{d(Fj)}$. Equating the two expressions
for $z_j$ proves (7). The pinning on either side is independent.
Along any fixed spanning tree each new symbol is a word in the
old ones, so this does not add a free factor.

Thus once the two cycle equalities hold, the residual group
depends on the orbit partitions of the three cyclic subgroups
$\langle C\rangle,\langle D\rangle,\langle F\rangle$ alone.
The orders within $D,F$ cycles affect the preliminary equalities
and the count of actions, but no longer enter (7). In particular
one can look for a successful registration by forcing equality
of pairs of symbols in (7) in any order.

[Checks of the original returns, both substitutions and homomorphisms into the symmetric group on three letters](verify_independent_permutation_three_sites.py)
