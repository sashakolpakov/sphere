# Variable-length successor runs in a positive Schreier register

Let $P$ be any permutation of $q$ local letters and assign arbitrary integers $m_i\ge1$. Take the [one-negative-letter system](one-negative-letter-and-a-bijection-between-the-two-sets-of-poles.md) with one control and these rows:
$$
 b=b^2,\qquad
 x_i=x_i b\,x_{Pi}b\,x_{P^2 i}b\cdots x_{P^{m_i}i}b .
$$
All column orders are available. The number of unmarked passing systems of total size at most $M$ is $\exp(O(M))$, taking $M$ to count all positive occurrences. This includes a noninjective last-visit map $E(i)=P^{m_i}i$, and allows the runs to wrap around their successor cycles any number of times.

## Exact nonabelian group

Work on one $P$-orbit $D$ of length $d$. The control is trivial by its own row. Number the local letters by $j\in\mathbb Z/d$ in successor order. A row now says $x_{j+1}\cdots x_{j+m_j}=1$ after cancelling its initial occurrence. Take a new free basis consisting of $s_j=x_1\cdots x_j$ for $1\le j<d$ and $W=x_1\cdots x_{d-1}x_0$. Put $s_0=1$ and extend by $s_{j+d}=W s_j$. The row at $j$ is precisely $s_{j+m_j}=s_j$.

Form the functional graph $j\mapsto E(j)=j+m_j\pmod d$ on $D$. Let $c$ be its number of weak components. Each contains a unique directed cycle $C$, including a possible loop. Give that cycle the positive integer winding
$$
                              w_C=\frac{\sum_{j\in C}m_j}{d},
 \qquad                       h=\gcd_C w_C .
$$
The factor of the presented group from this orbit is exactly
$$
                                    F_{c-1}*C_h .
$$
To prove this, an arrow from $j$ to the residue $j'$ of $j+m_j$ gives $s_j=W^{\lfloor(j+m_j)/d\rfloor}s_{j'}$, using residues between zero and $d-1$. Removing one directed-cycle edge per weak component leaves a spanning forest, whose equations eliminate every potential except one per component. Choose $s_0=1$ for its own component. The remaining cycle relation, after cancellation of the surviving potential on its right, is $W^{w_C}=1$. These are the only restrictions on $W$, proving the formula without abelianizing. The factors over the $P$-orbits form their free product.

In particular a passing group requires each $P$-orbit to be a single weak component of $E$. If $E$ is itself a permutation its cycle in each orbit must use the whole orbit and have winding one. Since every $m_j$ is positive, all runs then have $m_j=1$. Noninjective $E$ genuinely enlarges the abstract possibilities. For instance $P=(0\ 1)$, $m_0=2$, $m_1=1$ gives a single attracting fixed point of winding one and a trivial group.

## The last visits in a planar rotation

Write $I_z,O_z$ for incoming and outgoing poles. Every occurrence of $x_j$ in any row is followed by a control, giving an edge $O_{x_j}$ to $I_b$. There is at least one such edge at every $j$. Each row's final control gives one edge $O_b$ to the negative dart at $O_{x_i}$. These are the only such edges to the local negative darts at $O_b$. Let $\theta$ be their circular order there.

At $I_b$ the darts going to any one $O_{x_j}$ form a single interval after restricting to darts going to local outgoing poles. Indeed any two parallel edges to that pole bound a digon and all other local outgoing poles reach the common $O_b$ without using $I_b$ or $O_{x_j}$. In a planar rotation they all lie on the same side. Two other dart bundles cannot occur in two distinct gaps between darts of the same bundle, by the same argument applied to two separating members of that bundle. The circular order of the intervals is opposite to $\theta$: select one edge in each interval, then suppress the local outgoing poles on these paths from $I_b$ to $O_b$. A planar dipole has opposite rotations at its two vertices.

Pair the two control rotations by ordinal. They also have opposite orders. For the final control of row $i$, its dart at $O_b$ is the one going to $O_{x_i}$, and its dart at $I_b$ comes from $O_{x_{E i}}$. Consequently $E$ is weakly circularly order preserving in the $\theta$ coordinates: the fibres are intervals, and the distinct images occur in their numerical circular order. With a chosen origin there are at most $q^2 {2q-1\choose q-1}$ such maps, by specifying the $q$ nonnegative fibre sizes of sum $q$ and cyclic cuts. This estimate also covers the constant maps.

## Reconstructing the matching

Record the rooted unsigned plane map with its pole types, marks and control poles, at $\exp(O(M))$ possible values. This bound follows directly by encoding a spanning tree as an ordered tree, distributing the remaining ends in its corners and giving their noncrossing pairing. Record an origin for $\theta$, $E$ and the positive run lengths in the order $\theta$. The lengths have sum at most $M$ and cost at most $2^{O(M)}$ choices.

The group calculation ensures that the $P$-orbits are exactly the weak components of $E$. In each such component of known size $d$, coordinates in the unknown successor order obey
$$
            t(Ei)=t(i)+m_i\pmod d .
$$
They are uniquely determined up to translation by propagation along the connected underlying graph. A compatible system has distinct positions, and the resulting successor permutation $P$ is independent of the translation. Candidate data without such a propagation may be discarded.

Finally label the outgoing local poles by $\theta$. Every incoming $I_{x_j}$ receives at least one control-to-local passage internal to a row, since the row at $P^{-1}j$ visits $x_j$ at its first successor step. Follow any such edge back to $O_b$, use the corresponding known ordinal at $I_b$ and follow its edge to $O_{x_k}$. The passage goes from $x_k$ to $x_{Pk}$, so the desired mate of this incoming pole is $O_{x_{Pk}}$. The pairing and all column orders are recovered from the plane record. This proves the exponential bound including order multiplicities. In particular allowing long variable runs to absorb the free factors cannot by itself give a higher rate in this family.

[Checks of the winding formula with all assignments to the nonabelian sheet group $S_3$ at the tested sizes](verify_variable_successor_runs.py)
