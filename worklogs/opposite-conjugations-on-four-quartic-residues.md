# Opposite conjugations on four quartic residues

Consider the [four-residue action](dihedral-transports-from-one-changed-quartic-coefficient-arrow.md) with both the change at residue two of the first coefficient and an arbitrary change at residue zero of the second. All permutations on the $k$ copies in this note act on the right. Write $T$ for their usual successor and $o=k-1$. The entire test reduces to factoring $T$ by two opposite conjugations
$$
              T=B D,\qquad B=P V P^{-1},\qquad D=P^{-1} U P.          \tag{1}
$$
Here $U,V$ are arbitrary noncrossing permutations in $T^{-1}$ order, so $c(U)+c(UT)=c(V)+c(VT)=k+1$, with $c$ the cycle count. The unknown is $P$. Require
$$
             U D V D^{-1}\ \text{full},\qquad
             0,\ oP\ \text{on the same cycle of }VT .                 \tag{2}
$$
On a free letter $z_i$ for each copy impose
$$
       z_o=1,\qquad
       z_i z_{iB}^{-1} z_{i B P^{-1}}^{-1} z_{i T P^{-1}}=1
                           \quad(i\ne o).                             \tag{3}
$$
If $J_k$ triples $(P,U,V)$ pass (1),(2) and give the trivial group in (3), then
$$
                            S_{72(16k+1)}\ge J_k/1728 .
$$

## Derivation with sheet labels

In the [free group description](arbitrary-imprimitive-quartic-actions-in-one-free-group.md) use the base $p=[0,3,1,2]$, $a=[1,0,2,3]$, $b=1$. Use $U$ for the copy change of $a$ at 2 and $V$ for that of $b$ at 0, with all others identity.

On the doubled matching the other sites give internal intervals, so noncrossing is exactly the stated test on $U,V$. Denote the unknown copy transports of $p$ by $A,F,G,H$. Its four equations are
$$
     A^2 F T A=V,\quad F H U^{-1} G^2=1,\quad
     G F H^2=1,\quad H G A F=1.
$$
For the group calculation assign independent sheet labels to the arrows of each unknown transport. The final $A$ of the first equation omits its label on the arrow at copy 0. All fixed permutations carry empty labels.

Use the last two rows to solve $G=H^{-2}F^{-1}$ and $A=F H F^{-1}$. Change free variables to $Y=F H^3$ and $P=H Y^{-1}$, with inverse $H=P Y$, $F=Y H^{-3}$. This gives $A=Y P$ and $A^2 F=P^{-1}$. Row two now gives
$$
        U=G^2 F H=H Y^{-1} H^{-1}=P Y^{-1} P^{-1}.
$$
Thus $Y=D^{-1}$ with $D$ as in (1). These eliminations are word identities with labels throughout. The remaining numerical equation is $P^{-1} T A=V$, or (1).

On labels it says that the $P$ arrow from $i$ has the same word as $A=P^{-1}U^{-1}P^2$ starting at $iT$, except that the entire latter word disappears for $i=o$. The latter word uses the inverse of the arrow at $iTP^{-1}$ and the positive arrows at $iBP^{-1},iB$, since $TP^{-1}U^{-1}=BP^{-1}$. This gives exactly (3) after equating the two words.

The return of the second clock visits residues $0,1,3,2$. Its copy word simplifies as
$$
      A^2 F H^2 G^2 F T=A^2 H^{-2}T
           =Y P Y U Y^{-1} V P^{-1} Y^{-1},
$$
conjugate to $U D V D^{-1}$. For exposure, the exterior corners at residue zero are walked by $VT$. The corner after the matched odd site at copy $0A$ is the one before residue zero at $0AT$. Thus we need $0$ and $0AT$ in a common cycle of $VT$. Since $0A=oPV$, this is (2). Recovering $P$ from the fine transports recovers every input with the fixed names, so the [quartic transfer](a-quartic-permutation-equation-from-the-two-rails.md) gives the claimed bound.

## Where the growth can enter

A passing solution has $\langle B,U\rangle$ transitive. Indeed (3) maps onto the free group on the orbits other than the one containing $o$, assigning one common value to the letters in each orbit. The last two indices in each row are related by $U$. Once $B$ is given, so is $D=B^{-1}T$. The simultaneous conjugator $P$ between $(B,U)$ and $(V,D)$ is determined by its value at one point. Thus at fixed $U,V$ the multiplicity over $B$ is at most $k$.

Put $2g=k+1-c(U)-c(V)$, a nonnegative even number by (1) and the triangle and parity rules for transposition length. When $g=0$, $B$ is a prefix of $T$ and gives at most $\mathrm{Cat}_k$ choices. In particular for two involutions the parity rule forces $g=0$, since the two lengths sum to at most $k$. This explains why conjugating two reflections with an arbitrary pairing of their two-element orbits cannot give factorially many passes.


## Exact reduction to $2g$ generators and $2g$ relators

Assume transitivity of $\langle B,U\rangle$. Put $j_*=oB$. For each $j\ne j_*$ replace the row at $i=j B^{-1}$ by
$$
        t_j=z_{jB^{-1}} z_j^{-1}
            =z_{jD P^{-1}}^{-1} z_{jP^{-1}}.                    \tag{4}
$$
In the first set of equations the $B$ step indexed by $j$ multiplies on the left by $t_j^{-1}$. In the second set the step $jP^{-1}\to jD P^{-1}$ multiplies on the right by $t_j^{-1}$. The latter steps follow $U$.

Close each complete circuit of either kind, obtaining a word in just the $t$ letters. It suffices to retain that word and all but one step on that circuit, since one-sided multiplication gives the missing step back. Over the two kinds there are $c(B)+c(D)-2$ such words. The underlying graph on copies after these omissions is still connected. Each cycle has lost exactly one step, including the two cycles first cut at $j_*$. Take a spanning tree, start with $z_o=1$ and solve for all other $z$ by (4). This leaves
$$
            2k-2-(c(B)+c(D)-2)-(k-1)=2g
$$
further equations on the $t$ letters.

To solve the circuit words make a bipartite graph with vertices the $B$- and $D$-cycles and edges the copies $j$ joining their two cycles. This graph is connected since $BD=T$ is full. Choose a spanning tree containing $j_*$ and delete that edge. Each component is rooted at the endpoint of $j_*$ that it contains. There is exactly one circuit word at every nonroot vertex. Its parent edge letter occurs once. Eliminate them in order from leaves to roots. There remain $k-1-(c(B)+c(D)-2)=2g$ letters and the $2g$ equations above. This works also for loops in the original steps and for parallel edges in the bipartite graph.

In particular at $g=0$ transitivity of $\langle B,U\rangle$ is sufficient for (3). At positive $g$ one must still use the remaining equations. For instance on five copies use the one-line arrays
$$
       P=[2,3,4,1,0],\qquad U=[4,3,2,1,0],\qquad V=T^{-1}.
$$
Here $g=1$ and the two numerical clocks and exposure pass. In (3) the letter $z_4$ dies first. The rows at $1,0,3,2$ then kill $z_1,z_0,z_3,z_2$ in that order. This gives a passing action at positive $g$.

[Checks of the substitution and signed words](verify_opposite_quartic_conjugations.py)
