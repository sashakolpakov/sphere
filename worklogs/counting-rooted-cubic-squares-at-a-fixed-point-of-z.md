# Counting rooted cubic squares at a fixed point of z

Take $n\ge2$ and a transitive coefficient pair $y,z$ at cycle equality. Use the [cubic mother square](universal-extensions-of-one-symmetric-action-in-the-cubic-mother.md)
$$
         K^2=yKz,\qquad W=y^{-1}z,\qquad
         \langle x_i\mid x_i x_{Ki}=x_{zi}\rangle=1 .
$$
All counts are up to simultaneous conjugacy. Root at a fixed point of $z$, equivalently at its preimage $s$ under $K$. Indeed $Ks=s$ with $zs=s$ would also give $ys=s$, impossible for $n\ge2$. Call all preimages $t$ of fixed points of $z$ ports.

Let $T_n$ count all rooted triples. Let $I_n$ count those for which the intersection of the $z$ and $W$ cycles through $s$ contains **just one port**. Finally let $J_n$ count those with just one fixed point of $z$ anywhere. Write $T(x),I(x),J(x)$ for the ordinary generating functions starting at two names.

**Theorem.** There is a size-preserving bijection with nonempty ordered sequences, giving the formal identity
$$
                    T(x)=\frac{I(x)}{1-I(x)}.                       \tag{1}
$$
Each series $T,I,J$ has zero radius of convergence if and only if $\log S_N/N$ is unbounded. Hence even the count $J_n$ with a unique fixed point suffices for either growth bound.

## The inverse operations

In a rooted triple let $S$ consist of all ports in the specified intersection. For $|S|>1$ its $z$ cycle is nontrivial, so $S$ misses $KS$. This disjointness also holds for a singleton by the root observation. Let $\alpha$ be the common first return of $z,W$ on $S$. Use the [canonical cut](rigidity-of-commuting-switches-on-one-return-cycle.md) by $\alpha^{-1}$, obtaining $K_0,y,z_0$. There is one port of $S$ per component, and $K_0$ preserves the components. The free product identity there proves each component passes. Each has at least two sites since it contains its port and the distinct $K_0$ image. Record the components in $\alpha$ order, starting at the root.

The cut splits both cycles into intervals, one per component, with no other changes to the cycles off these intervals. No component has a second port in the intersection at its marked port. Indeed if there were a second one, its $z_0$ cycle would have length at least two. It therefore misses $KS$, where $K_0$ may have changed. Its image cannot have become fixed only through the changes in $z$ on $S$, since the one member of $S$ in this component belongs to that same nontrivial cycle. Thus this second port was already in $S$, impossible.

Conversely take any nonempty ordered sequence counted by $I$, on disjoint names, with ports forming the set $S$. Let $\alpha$ be the cyclic order of the sequence. Keep $y$ and switch the disjoint union by
$$
                    z=z_0\alpha,\qquad K=K_0(K_0\alpha K_0^{-1}).
$$
Here $\alpha$ fixes all unmarked names. The switch gives the square and preserves the group. It joins the components on both cycle systems, meeting cycle equality. No extra port occurs in the joined intersection. The only changes of $K$ are at $K_0S$, which remain on separate singleton $z$ cycles off the joined cycle, and $z$ can only lose fixed points. The two joined cycles have exactly the old intersections inside their respective pieces. The first piece supplies the root. This inverts cutting on isomorphism classes, even for repeated equal inputs, proving (1).

In particular if $I$ has positive radius then $I(x)<1$ for all sufficiently small positive $x$, so $T$ has positive radius too. Ordered choices of unequal sizes in this operation give no unbounded rate without an unbounded rate among the pieces.

## One fixed point already suffices

Forgetting the root and using the [inverse for the pure square](universality-of-the-pure-twisted-square-in-the-flag-mother.md) gives
$$
                      J_n\le I_n\le T_n\le 48 n S_{6n}.
$$
Here one chooses a common full cycle over the two coefficients for each triple as in the [three-block calculation](a-twisted-square-in-the-three-block-mother-action.md). The inverse reads the triple up to simultaneous renaming, and there are at most $n$ roots.

In the other direction let $E_q$ be the [universal extension count](universal-extensions-of-one-symmetric-action-in-the-cubic-mother.md). Then
$$
                            E_q\le J_{q+8}.                \tag{2}
$$
Start with the family over a prescribed $y,z$ realizing $E_q>0$. Here $z$ has no fixed point and $M=Kz^{-1}$ is a matching. There is at least one pair in $M$ because it is conjugate to $y$, and $y,z$ generate $\mathfrak S_q$. The original triples are inequivalent since the simultaneous centralizer of the coefficients is trivial.

Use the [three-name insertion at a matched pair](long-coprime-changes-in-one-action-of-the-cubic-mother.md#forcing-the-full-symmetric-coefficient-action) separately on each input. It preserves the full signed group and cycle equality, keeps $z$ free of fixed points and supplies a marked $M$-fixed name $f$. To create a single fixed point of $z$, use the following **five** additional names, numbered locally from zero.
$$
     M_*=(1\,3)(2\,4),\qquad
     z_*=(0\,1\,2\,3),\qquad y_*=(0\,4)(1\,2).
$$
They satisfy $M_* y_* M_*=z_* M_* z_*^{-1}$ and form a transitive equality pair. With signed letters $a,b$ at 1 and 2, the two rows are $a=b,\ bb^{-1}=a^{-1}$, so this piece passes.

Take the disjoint union and multiply its $z$ on the right by the transposition of $f$ and the new 0, leaving $M,y$ alone. These are both $M$-fixed, so the matching identity persists and all signed rows are unchanged. This merges one pair of cycles each for $z$ and $W$, makes the coefficients transitive and keeps cycle equality. Exactly the new 4 is fixed by $z$. Set $K=Mz$ and root at its preimage of 4.

All eight added names can be recovered without any markings. Recover $M=Kz^{-1}$ and the unique fixed point $4$ of $z$. Then $0=y(4)$, $2=M(4)$, $3=z(2)$ and $1=z^{-1}(2)$ identify the other four new names. The predecessor of 1 under $z$ is $f$. Undo the last transposition and delete the five names. In the first insertion recover the other two new names $y(f)$ and $x=M(y(f))$. The two old matched endpoints are the predecessors of $x,f$ under the restored $z$. This recovers the original triple up to simultaneous renaming and proves (2). The universal extension comparison transfers either growth bound at linear cost in the degree.

[Checks of ordered joining, recovery and the unique fixed point](verify_rooted_cubic_sequences.py)
