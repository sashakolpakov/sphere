# Counting handle matches at the exits of the two-step clock

Use the [single-clock action of the mother $\langle u,j\mid j^2=1\rangle$](a-single-cyclic-word-for-the-involution-commutator.md). Let $D=UJ$ be the full clock on $n$ sites. For a partial matching $J$ let $C$ have one row per circuit of the overlay $J,D^2JD^{-2}$ and one column per chord. The row counts the two chord occurrences modulo two. There are no rows for paths. On every zero-binary-homology input the [two forest choices](a-single-cyclic-word-for-the-involution-commutator.md#a-certificate-read-from-a-word-alone) give a subset $F$ of the chords such that

* $C$ has full column rank on $F$;
* $E=DF$ is full and the complementary partial matching $T$ is noncrossing on $E$.

Write $r=|F|$ for the number of chords in $F$, $S=\operatorname{supp} F$ and
$$
                       a=|\{x\in S:D^2x\notin S\}|.
$$
Thus $a$ counts exits of the active sites in a walk by two around the named clock. **The number of inputs admitting any such choice with at most $a$ exits is at most $C_0^n(1+4a)^{2a}$ for an absolute $C_0$.** In particular $a=O(n/\log n)$ gives an exponential bound even if both forests have linear size.

## Comparing two overlays

Suppose $r>0$ and let $B$ be the first return of $D^2$ on $S$. It has at most two cycles. The ideal overlay on the $2r$ active sites consists of the perfect matchings $F$ and $BFB^{-1}$. For all except $a$ sites $x\in S$, the equality $Bx=D^2x$ holds. Call an $F$-pair exceptional when it has an exceptional endpoint; there are $k\le a$ such pairs.

Delete the translates by $B$ of these $k$ pairs from the ideal overlay. The retained graph has some number $v$ of circuits and exactly $k$ paths, counting a doubled edge as a circuit. Every retained edge occurs in the original overlay. An original circuit meeting $S$ either is one of the $v$ circuits or uses one of the $k$ paths. An original circuit missing $S$ can have a nonzero row on $F$ only if it contains the $D^2$-translate of an exceptional $F$-pair, giving at most $k_2$ more relevant circuits if $k_2$ pairs have two exiting endpoints. Since $k+k_2=a$, full column rank gives
$$
                         r\le v+a.
$$
The ideal overlay has at least $r-a$ circuits. A circuit using $l\ge2$ original $F$-pairs costs $l-1$ against the maximum of $r$ circuits. Thus at most $2a$ pairs lie outside doubled edges. Equivalently
$$
                     |\{x\in S:F Bx\ne B F x\}|\le 4a.             \tag{1}
$$
If $a=0$ and $r>0$, all relevant original circuits are wholly on $S$, with both occurrences of every $F$-pair included. Their binary rows sum to zero and there are at most $r$ of them. Thus a nonempty qualifying $F$ requires at least one exit.

## Decoding in the two clock orders

Name the sites temporarily in $E$ order. Send $S$ by a bitmap and $T$ as a noncrossing partial matching: its open, closed and unused positions suffice. Put $d=\operatorname{ret}_S(D)$ and $e=\operatorname{ret}_S(E)$. Since $D=EF$ with $F$ supported on $S$, first returns give $d=eF$, so $e=dF$ is the already known full cyclic order of the active sites.

Independently number the cycles of $B$ consecutively; their lengths cost only a polynomial. On these names mark the outgoing cuts in (1). The cut set is invariant under $F$ since $F^2=1$. Its size $s\le4a$ costs a bitmap and its involution costs at most $(1+s)^{s/2}$ possibilities: successively send the mate of the first unpaired cut; $F$ has no fixed sites. On an interval ending at a cut, its endpoint image recovers all earlier images by commuting backwards with $B$. For an uncut cycle record one origin image. There are at most two such cycles. Thus all $F$ arrows are recovered on these temporary names.

The order $d$ is obtained by interleaving two lists. In the numerical order of $D$ cut at zero, one walk by $D^2$ visits the even positions in order and the other visits the odd positions if $n$ is even. If $n$ is odd a single walk visits one list followed by the other. The same description holds after restriction to $S$, with possibly empty lists. Therefore a division and rotations of the at most two $B$-cycles, and a bitmap interleaving the resulting lists, specify $d$ in at most $C_1^n$ ways. Compute $e=dF$ in these names and identify it with the stored restriction of $E$, with at most $n$ possible phases. This installs $F$ among the known $T$ chords and recovers $D=EF,J=TF$. One final clock phase suffices if the original $D$ carried an origin. The case $r=0$ needs only the noncrossing matching. This proves the count.

For another way to read the estimate, let $w_i$ for $i\in S$ be the number of $E$ steps before returning to $S$. If just $b$ of these gaps exceed one, at most $2b$ active sources can exit after two $D$ steps: two consecutive gaps of one suffice to stay active. If just $b'$ of the gaps differ from two, at most $b'$ active sources can exit, since a first $D$-return of length two suffices. Both bounds remain valid for an incomplete matching with fixed sites. The estimate from $D^2$ also allows mixtures of the two gap lengths.

[Check of the rank comparison, return clocks, interval inverse and two gap bounds](verify_two_step_handle_exits.py).
