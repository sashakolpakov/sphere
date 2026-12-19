# Two plane maps recover iterated dihedral records

Fix a rooted passing action of degree $n$ in the
[four-return mother](splicing-common-first-returns-in-the-mother.md).
Form extensions by repeating the
[connected-set operation](recording-any-connected-set-in-one-new-dihedral-orbit.md).
At **each** insertion one may independently choose either $A$ or $D=AY$
as the active permutation, and optionally use the two returns in
the opposite order within each pair. Equivalently the four active
choices are $A,D,AX,DX$. Use any permitted prefix choices. The
selected sites may be old or new. Different selections need not
meet, and the graph of overlaps of the selections may be disconnected.

At degree $M=n+4R$ the number of rooted output classes, retaining
the initial root, is at most
$$
                            2^{6M+6R}.                              \tag{1}
$$
Here $R$ is the total number of site selections, with multiplicity.
The estimate covers **all** numbers of steps, all step sizes and all
orders at once. It counts outputs. A history need not be recoverable.

The key is to encode two rooted plane permutation maps independently.
The extra data record changes at each outgoing arrow. They allow
the two sets of site names to be matched without a permutation record.

## Arrows at insertion

Work in the original coordinates throughout, with maps $(A,X)$ and
$(D,X)$. At an insertion let $U$ be the active member of $A,D$ and
$V$ the other. For $e=0,1$ use the operation in coordinates
$$
         (U X^e,\ X,\ X^e Y X^e),\qquad
             (U X^e)(X^e Y X^e)=V X^e .
$$
These switches preserve passage. They are involutive changes of
generators $a\mapsto ay$ and
$(a,y)\mapsto(ax,xyx)$, fixing the remaining generators and
permuting the four return words. Change back after the operation.
The matchings extend by disjoint union in the original coordinates.
Both $A,D$ undergo the same left multiplication on the enlarged
set. In particular an old arrow ending at a contact $i$ now ends
at $u_i$ in either map. Write $i$ also for the old site named by
that contact.

For a site $p$ in either map let $B(p)$ be its outgoing target just
after the operation that created $p$, or its initial target for
a base site. This function need not be a permutation. To read
the arrows of an insertion on its new sites put $F(p)=B(X^e p)$
using its bit $e$. The operation gives the following paths,
with $K,L$ the two chosen prefixes on the contacts.
$$
\begin{array}{ll}
\text{active map}&
 v_i\longrightarrow t_{L^{-1}i}\longrightarrow w_i
                  \longrightarrow v_{Ki},\qquad
 u_{Ki}\longrightarrow i,\\[2pt]
\text{passive map}&
 u_i\longrightarrow v_i\longrightarrow w_i
                  \longrightarrow i,\qquad
 t_i\longrightarrow t_i.
\end{array}                                                       \tag{2}
$$
Indeed the two exits into the old set both come from arrows
originally ending at $u_{KLi}$ in the added orbit. Also
$X u_i=v_i$, $Xw_i=t_i$. On the new orbit the matching
$H=X^e Y X^e$ is given by the pairs
$$
                 (v_i,F(v_i)),\qquad (w_i,XF(w_i))                \tag{3}
$$
using the active map. These are exactly
$(v_i,t_{L^{-1}i})$ and $(w_i,u_{Ki})$.

## Recover each map separately

Encode the final map $(T,X)$ for each $T=A,D$ with the old root.
It takes at most $2M$ bits. Choose a tree of $X$ edges on the
cycles of $T$, and let $X_0$ be the product of its transpositions.
Set $X_1=XX_0$. Then $P=TX_0$ is full. Both $X_0$ and $X_1$ are
noncrossing separately in $P$ order. Indeed $PX_0=T$ and $PX_1=TX$
have together $M/2+2$ cycles by passage, so every transposition
must split a cycle in either product, in any order. Two crossing
chords of one class would violate this when switched first.
Starting at the root in $P$ order, give each site a class bit
and an opening or closing bit for the chord. The two parenthesis
lists recover $X_0,X_1$ and hence $T,X$.

In that map's own order give a list at each source $p$. Whenever
an insertion changes the outgoing arrow there **after** $p$ was
created, record one item stating whether this map was active and
the bit $e$. List the items newest first. Use a continuation bit
and the two data bits per item, and a stop bit at every site.
Each insertion on $r$ sites changes exactly $r$ old arrows in
each map. Thus each list system takes $M+3R$ bits.

To compute $B(p)$ start at $q=T(p)$ and process the list at $p$.
For each item the current $q$ is the $u_i$ introduced by that
change. Save it. Replace $q$ by
$$
  \begin{cases}
       F\bigl(X F^3(Xq)\bigr),&\text{active},\\
       F^3(q),&\text{passive},
  \end{cases}                                                     \tag{4}
$$
using the recorded $e$ for all calls to $F$ in this item.
By (2) the result is the preceding target $i$. For example,
$F^3(Xu_i)=v_{Ki}$ in the active case and $F(u_{Ki})=i$.
Every required call to $B$ is at a site born at this insertion,
strictly later than $p$. The final value of $q$ may be older,
but no call is made there in evaluating (4). Induction from the
last insertion therefore proves the recursion correct without
knowing any creation times. After the list ends $q=B(p)$.
We now have $B$ and the ordered list of actual $u$ sites at each
source in each map.

## Matching the names

The root in each map generates its entire base under $B,X$ by
the original comparison transitivity. Align these two copies by
the given rooted base action, including its $Y$ arrows.

Whenever both $p,Yp$ have been identified in the two maps and
their matching is known, match the lists at the $A$ source $p$
and the $D$ source $Yp$ position by position. In fact
$A(p)=D(Yp)$ at every stage from their common creation onward.
Thus every change is simultaneous and inserts the same $u_i$.
The active flags are complementary and the two bits $e$ agree.

For each such $u_i$ match $v_i$ using $X$. Match $w_i$ using
$F^2(v_i)$ in the active map and $F(v_i)$ in the passive map.
Match $t_i$ by $X$. Read the pairs (3) in the active map and
apply $X^e$ to their two endpoints to obtain $Y$ pairs. Transfer
each pair when both endpoints have been matched. Repeat these
rules to closure.

For completeness, induct on actual insertion times. Once all
earlier sites and their $Y$ pairs have been matched, the old
sources for every contact of the next insertion are available.
The lists match all its $u$ sites, hence all its sites. Now (3)
supplies **all** its $Y$ pairs, even when their two endpoints
were reached through different old sources. This proves closure
suffices. The matched maps recover the rooted output. The two
records together have $2(2M+M+3R)$ bits, proving (1).

## Selections through all four return families

The [two-stage construction](recovering-four-cycle-selections-from-the-last-site.md)
is a sequence of the allowed insertions, one per part of each
partition. Thus (1) applies even to disconnected histories of
two-stage operations. When successive sets intersect, the inverse
there gives a bound on histories as well. With deterministic
extensions, fixed sizes $r_1,\ldots,r_b$, and the initial root
retained, the number of histories is at most
$$
                 2^{6M+6R} M \prod_{j=2}^b r_j,
       \qquad R=2\sum_{j=1}^b r_j .
$$
One site recovers the last set and an index in each recovered
set suffices for the preceding inverse. In particular the walks
using successive pairs have at most exponential growth in $n+b$.
This bound is for the stated insertion rules. It gives no encoding
of an arbitrary passing action without a base and such a history.

[Two independent bit strings and recovery under mixed insertions](verify_two_plane_record_recovery.py)
