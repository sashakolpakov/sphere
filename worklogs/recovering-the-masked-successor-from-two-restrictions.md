# Recovering the masked successor from two restrictions

Use the [three-bank actions](masked-successor-returns-in-the-double-matching-mother.md) in the double-matching reduction of the flag mother. Name the full cycle $\lambda$ in numerical order on $n$ sites. Allow arbitrary $f,\psi^{-1}\le\lambda$ in transposition length and any subset $S$ with complement $U$. Count choices of all these data, the successor $v$ and the remaining permutation $\alpha$ passing the three cycle tests with trivial square group.

**Theorem.** The number of choices with
$$
         \min_{g\in\{f,\lambda f^{-1}\}}\big(c(g)-o(g,\psi)\big)\le j,\qquad
 o(g,\psi)=\#\operatorname{Orb}\langle g,\psi\rangle,
$$
is at most $C^n n^{O(j)}$. Thus the entire family with $\psi^{-1}\le f\le\lambda$ has an exponential bound, including $\psi=1$ and $f=\lambda$. The same holds for $\psi^{-1}\le\lambda f^{-1}$, including $f=1$ with arbitrary $\psi$. The parameter counts independent joins by $\psi$ on the less affected side of the tree of $f$ and $\lambda f^{-1}$.

The proof gives a connected factorization of the identity with five factors for **every** pass in this family, including arbitrary crossings. Here is the counting argument in the coordinates of that factorization.

## Return coordinates

Use left composition and write $|g|=n-c(g)$. Set
$$
 \begin{split}
 &K=\lambda f^{-1},\quad X=v^{-1}\psi,\quad Y=\psi^{-1}f^{-1}v^2,\\
 &q=\operatorname{ret}_X(U),\quad r=\operatorname{ret}_Y(S),\quad Z=qr,\quad R=vZ^{-1},\\
 &a=Xq^{-1},\qquad b=r^{-1}Y .
 \end{split}
$$
Returns fix the omitted sites. Let $h$ count $X$-cycles in $S$ and $u$ count $Y$-cycles in $U$. Splicing at the visited sites gives $c(a)=|U|+h$ and $c(b)=|S|+u$ with vertical bars on sets denoting cardinality.

The exact cycle condition $|KR|=u+h-1$ of the masked construction therefore reads
$$
                    |KR|+|b|+|a|=n-1.                          \tag{1}
$$
For any fixed data satisfying this condition at most $4^n$ choices of $\alpha$ pass. In the two first returns of the masked calculation $\alpha$ must maximize $c(\alpha P)+c(Q\alpha^{-1})$ for fixed $P,Q$. Thus $\alpha P$ is on a shortest transposition path from 1 to $QP$. The noncrossing choices on its individual cycles give the bound.

## Two systems of potentials

Write $z_i=d_i x_i^{-1}$ in the group test of the masked construction, with one $d$ pinned. Its two transports are equivalent to
$$
 z_{fi}=z_i,\qquad d_{Ki}=d_i,\qquad
 z_{\psi i}=d_i (z_{vi}^{-1}d_{vi})^{[i\in U]}.               \tag{2}
$$
Indeed the first original transport $d_{\lambda i}=d_i x_i^{-1}x_{fi}$ follows from the first two equalities. For the converse the incidence graph of $f,K$ cycles is a tree since $Kf=\lambda$ is full and $c(f)+c(K)=n+1$. Given arbitrary values $x_i$, solve $d_i=z_i x_i$ from the pin on this tree, one unknown at each new vertex. These values already satisfy the original transport and are its only possible pinned solution since $\lambda$ is full. This proves equivalence even over noncommuting groups. The last equality in (2) is direct substitution in the other transport.

Let $l$ count the $v$ cycles wholly in $U$. Triviality forces
$$
                  l\le c(f)-o(f,\psi).                        \tag{3}
$$
Over $\mathbb F_2$ put an independent constant $x$ on each of these cycles and zero on the other sites. The tree gives $d,z$ linearly. Since $x_i+[i\in U]x_{vi}=0$, the last test says $z_{\psi i}=z_i$. This imposes at most the right-hand side of (3) many independent equations on the $f$-constant $z$. A nonzero solution would give a nontrivial character.

## Five factors of minimal total length

Define
$$
  K'=vKv^{-1},\qquad W=vRv^{-1},\qquad
  A=vav^{-1},\qquad B=vZbZ^{-1}v^{-1}.
$$
The following identities eliminate all first returns from the recovery step:
$$
 f=WB^{-1}A^{-1},\qquad
 D=A^{-1}\psi=vq,\qquad WD=v^2r^{-1}.                         \tag{4}
$$
For the first identity use $\psi=v a q$, $f\psi=v^2 b^{-1} r^{-1}$ and $Z=qr=rq$. Hence the tuple
$$
                  (K'W,\ B^{-1},\ A^{-1},\ f^{-1},\ (K')^{-1}) \tag{5}
$$
has product one and total transposition length $2n-2$ by (1) and $f\le\lambda$.

The tuple is **transitive**. To see this assign $z$ constant on each of its orbits and take $d_i=z_{vi}$. Set the constant corresponding to the pin to one. The first two requirements in (2) hold by $f,K'$ invariance. On $S$ equation (4) gives $z_{\psi i}=z_{vi}$ by $A$ invariance. On $U$ it gives $z_{\psi i}=z_{v^2i}$ by $A,W$ invariance, exactly $d_i z_{vi}^{-1}d_{vi}$. Thus distinct orbit constants would contradict the group test. Binary characters already suffice.

Consequently (5) has at most exponentially many possibilities in anonymous names. For completeness, for any fixed number $k$ of factors of product one, use a black vertex per site with one incident edge per factor in cyclic order, and a white vertex for each factor cycle with its edges in that cycle order. Take the black order so the return after $k$ white steps acts by the indicated product. This connected rotation has $kn$ edges, $n$ faces and $n+kn-(2n-2)$ vertices, hence Euler sum two. Such rooted maps with boundedly many colours admit linear bit records. Record a plane spanning tree, distribute unused half-edges among its corners by a weak composition, and give their noncrossing pairing in contour order. Indeed contracting the tree gives a one-vertex rotation attaining the maximum face count, so the remaining pairs are noncrossing. This also proves the exponential count component by component, using an ordered list and a composition of the total size.

## Recovering the successor

First suppose $c(f)-o(f,\psi)\le j$. Choose anonymous names for the sites in (5). This gives $A,W,K',f$ and a bitmap suffices for $S$. The pair $f,\psi^{-1}$ has a common full cycle above it, hence has Euler equality on each orbit. Indeed the rotations $f$ and $\psi$ draw their cycle stars in opposite orders on the two sides of the $\lambda$ list, with no crossings on either side by the prefix conditions. The preceding map record describes these charts in their own names at exponential cost.

Transfer the second description to the first using the $f$ cycles. On orbits consisting of one $f$ cycle just record the noncrossing prefix inside it directly. Among larger orbits at most $2j$ cycles of $f$ participate, since a component meeting $k\ge2$ such cycles costs $k-1\ge k/2$. Mark these cycles and supply their bijection between the two records for at most $(2j)!$ choices. The cyclic phases cost at most $2^n$ since the lengths sum to at most $n$. Now $\psi$ and $D$ in (4) are known in the names of (5).

We know $v$ on $S$ by $D$ and $v^2$ on $U$ by $WD$. Mark one more arrow of $v$ per cycle missing $S$. This costs at most $n^{2j}$ choices by (3), apart from an exponential factor for the sets of sites. Whenever $v(i)$ is known, its predecessor $p=v^{-1}i$ is either given by an already recorded arrow into $i$, or belongs to $U$ and satisfies
$$
                              WD(p)=v(i).
$$
There is exactly one such preimage under the permutation $WD$. The original known arrows meet every cycle, so the backward walks recover all of $v$.

Finally restore $K=v^{-1}K'v$ and $\lambda=Kf$. Naming the cycle in its prescribed order costs at most $n$ choices. Together with the $\alpha$ bound this proves the first case. The factorial registration in this argument concerns only the $f$ cycles actually joined by $\psi$.

## Recovery on the other side of the tree

Now suppose $c(K)-o(K,\psi)\le j$. Put
$$
   \psi'=v\psi v^{-1},\qquad S'=vS,\qquad
   P=v\psi^{-1}=(\psi')^{-1}v .
$$
Here $P$ denotes a permutation on the inner names. Encode $\psi'$ relative to $K'$ by the same registration argument, since $K$ and $\psi^{-1}$ are both prefixes of $\lambda$. This costs at most $C^n (2j)!$.

The number of $P$ cycles avoiding $S'$ is at most $j$. Indeed take a binary $x$ constant and independent on these cycles and zero elsewhere, and recover $d,z$ on the tree. The last equation of (2) in the original transport form is
$$
                  d_{\psi i}=d_i+[i\in U]x_{vi}+x_{\psi i}.
$$
The last two terms cancel, since $P(\psi i)=vi$, and for $i\in S$ the common value is zero. Requiring $d$ constant under $\psi$ as well as $K$ costs at most $j$ independent constraints. Triviality again gives the bound.

Supply $S'$ by a bitmap. For $y=vi$, (4) yields
$$
 P^{-1}y=\psi i=
 \begin{cases}
       A y & y\in S',\\
       A W^{-1}\psi' P y & y\notin S'.
 \end{cases}
$$
Record one arrow on each $P$ cycle avoiding $S'$. Now $P^{-1}y$ is known on $S'$, and given $Py$ it is determined everywhere else too. Walk backwards as before. This recovers $P$, hence $v=\psi' P$ and all remaining data. This proves the second bound.

The two reconstruction bounds on missed cycles extend to arbitrary inputs by adding the binary nullity of (2) to each budget. The number of orbits of (5) is at most one plus that same nullity by the orbit-constant assignment. These versions allow checks even when the cycle tests or normal generation fail.

[Direct verification of the five factors, the binary bounds and both reconstructions](verify_masked_successor_inverse.py)

## Splitting the coefficient between the two sides

There is a further $C^n n^{O(j)}$ bound whenever
$$
            \psi=\sigma\,\omega\,\tau,\qquad
            \sigma^{-1}\le f,\quad \tau^{-1}\le K,\quad
            |\omega|\le j.                                      \tag{6}
$$
This includes $\psi=\lambda^{-1}=f^{-1}K^{-1}$ with $j=0$, even if both orbit losses in the first theorem are linear. The order of the factors matters.

Record $\sigma$ and $\tau'=v\tau v^{-1}$ by prefixes of $f$ and $K'$ respectively, costing at most $4^{2n}$ choices together. Record $\omega$ by at most $j$ transpositions and put $E=\sigma\omega$ and $P=v\tau^{-1}=(\tau')^{-1}v$. Using $S'=vS$ again, one has
$$
 P^{-1}y=\tau i=
 \begin{cases}
     E^{-1}A y & y\in S',\\
     E^{-1}A W^{-1}\tau' P y & y\notin S'
 \end{cases}
 \qquad (y=vi).
$$
Thus the preceding backward recovery needs one arrow for each $P$ cycle disjoint from $S'$.

There are at most $j$ such cycles. Indeed use independent binary constants $x$ on those cycles and zero elsewhere. Solve on the tree and impose $z_{\omega i}=z_i$, costing at most $|\omega|$ linear conditions. Then $z_{\psi i}=z_{\tau i}$ and $d_{\tau i}=d_i$. The remaining test reduces to $x_{\tau i}+[i\in U]x_{vi}=0$, already satisfied by the choice of $x$. This proves the bound by the binary character argument.

At $\omega=1$ there is an exact nonabelian test. For arbitrary $x$ solved on the tree, (2) says precisely
$$
                 x_{\tau i} x_{vi}^{[i\in U]}=1.
$$
On each $P$ cycle meeting $S'$ a letter is killed and all other letters on that cycle follow. An unmarked cycle supplies one infinite cyclic factor if even and one $C_2$ factor if odd, in a free product. Thus triviality holds exactly when every cycle meets $S'$.

### Reading a sufficient budget directly from the tree

For each cycle $J$ of $\psi$, take just the edges with names in $J$ in the incidence tree of $f,K$. Let $m_J$ be the number of components after omitting isolated vertices. One can always take
$$
                         j=\sum_J (m_J-1)                       \tag{7}
$$
in (6). In particular every coefficient whose cycles individually span connected subtrees belongs to the exponential sector.

Indeed split each $f$ and $K$ rotation into the subsequences in each $J$, retaining the old cyclic orders. Call the resulting prefixes $a_0\le f$ and $b_0\le K$. Their incidence graph is a forest consisting of exactly the pieces just described. Hence $b_0a_0$ has one cycle per piece by successive leaf deletions. This product is a prefix of $\lambda$. In fact $|b_0a_0|=|b_0|+|a_0|$ by the forest and
$$
 |(b_0a_0)^{-1}\lambda|=|f a_0^{-1} b_0^{-1}K|
 \le |f|-|a_0|+|K|-|b_0|.
$$

The partition of the prefix $b_0 a_0$ refines that of the prefix $\psi^{-1}$, so $b_0 a_0\le\psi^{-1}$ by the noncrossing order. Take $\sigma=a_0^{-1}$, $\tau=b_0^{-1}$, $\omega=a_0\psi b_0$. Then $|\omega|=|\psi|-|b_0a_0|$, proving (7).
