# The maximal braid quotient of a mixed return action

Let $K=F(a,t)$ be the rank-two native stabilizer, with returns $a,w$ and $w=tat^{-1}at$. Suppose that the permutation $A$ on a transitive fibre $X$ has both 2- and 3-cycles and has no other cycle lengths. Put $k=|X|$, and write $b$ for the fraction of sheets on 3-cycles. For the stabilizer $H$ of one sheet, the largest quotient action on which $w$ acts trivially is the action on cosets of $H\langle\!\langle w\rangle\!\rangle_K$. Call its degree $d$.

For every such action, $d\in\{1,3,4,8,9,16\}$. If the filled stabilizer is trivial then $d\in\{1,3,8,9,16\}$. For $0<b<1/3$ only degrees 1 and 3 occur on the list. At degree 3 every triple lies over one specified sheet of the natural $S_3$-action, and the other two sheets carry only transpositions. At degree 1 the image of $H$ is the *entire* braid group. These alternatives hold independently of the index $k$ or the number of imprimitive layers of the original action.

## Quotienting by the centre

Write $B=K/\langle\!\langle w\rangle\!\rangle$. In this quotient $t=(ad)^{-1}$ for $d=t^{-1}at$, hence $dad=ada$. Setting $y=ad$, $x=ada$ gives $B=\langle x,y\mid x^2=y^3\rangle$, with $a=y^{-1}x$. Conversely $d=x^{-1}y^2$ and $t=y^{-1}$ recover the presentation. Write $z=x^2=y^3$, which is central. The largest quotient just defined is the transitive $B$-set on cosets of the image of $H$. Its $a$-cycle lengths divide native cycle lengths, so they belong to $\{1,2,3\}$.

Project to the $z$-orbits. The resulting action factors through

$$\Delta=\langle x,y\mid x^2=y^3=(y^{-1}x)^6=1\rangle=R\rtimes\langle g\rangle,$$

where $R=\mathbb Z[\zeta]$, $\zeta^2-\zeta+1=0$, $g=a$ has order six and acts on $R$ by multiplication by $\zeta$. For an elementary derivation put $v=yg^{-2}$, $v_i=g^ivg^{-i}$. The $x$ and $y$ relations say $v_{i+3}=v_i^{-1}$ and $v_iv_{i+2}v_{i+4}=1$. At $i=0,1$ one gets both $v_2=v_0^{-1}v_1$ and $v_2=v_1v_0^{-1}$. All translates now follow from commutativity and $v_2=v_0^{-1}v_1$. These give the stated semidirect product by taking $v_0=1\in R$ in additive notation and $v_1=\zeta$.

The stabilizer of a $z$-orbit projects onto $C_6=\Delta/R$. Indeed it contains conjugates of $a^2$ and $a^3$ from the two cycle types upstairs. Its intersection with $R$ is an ideal $I$, because it is invariant under $g$ acting by $\zeta$. Its element projecting to $g$ is conjugate to $g$ by a translation, since $1-\zeta$ is a unit. Hence the transitive $\Delta$-set is $R/I$, and $a$ acts as multiplication by $\zeta$ after choosing its unique fixed point as origin. The two kernels of multiplication by $\zeta^2-1$ and $\zeta^3-1$ together cover $R/I$. A group is never a union of two proper subgroups, so one kernel is the entire group. The respective quotient rings are $\mathbb F_3$ and $\mathbb F_4$: $\zeta^2-1=\zeta-2$ gives the first, and $\zeta^3-1=-2$ gives the second. The number $m$ of $z$-orbits is therefore $1,3$ or $4$, with one transitive action at each degree.

## Lifting the central orbits

All $z$-orbits have the same length $l$. Give each cyclic fibre $\mathbb Z/l$ coordinates in which $z$ increments by one. Each $B$-arrow translates its fibre coordinates and permutes the fibres. The sum $\tau$ of its translation amounts is a homomorphism to $\mathbb Z/l$. The braid abelianization has $[z]=6[a]$. Since $a^6$ acts trivially, $m=\tau(z)=6\tau(a)=0\pmod l$. Thus $l\mid m$ and the degree is $ml$.

On the three-orbit model, $x$ transposes two blocks, $y$ is a 3-cycle, and $a$ has one fixed block and one transposition. On the four-orbit model $x$ acts as two transpositions, $y$ as a 3-cycle with one fixed block, and $a$ also has type $(3,1)$. Here are all the lifts compatible with $a$-cycle lengths in $\{1,2,3\}$. The last column is the filled stabilizer of the *packet action* viewed as a native $K$-action.

| $m$ | $l$ | Degree | Lengths of $a$ on packets | Filled stabilizer trivial |
|---:|---:|---:|:---|:---|
| 1 | 1 | 1 | 1 | yes |
| 3 | 1 | 3 | 1, 2 | yes |
| 3 | 3 | 9 | 2, 2, 2, 3 | yes |
| 4 | 1 | 4 | 1, 3 | no |
| 4 | 2 | 8 | 1, 1, 3, 3 | yes |
| 4 | 4 | 16 | 2, 2, 3, 3, 3, 3 | yes |

The [finite presentation certificate](verify_mixed_braid_packets.py) enumerates all central arrows on the displayed three- and four-block permutations. It checks $x^2=y^3=z$ by summing translation amounts around each cycle, then discards arrows with any $a$-cycle longer than three. Exactly $l^{m-1}$ tables survive in every row. Coordinate translations on the $m$ blocks have an orbit of exactly this size, since commutation with the transitive $x,y$ requires the gauge to be constant. Thus every entry describes one conjugacy class. For an independent check on the filled group use $A=y^{-1}x$, $D=x^{-1}y^2$, $T=y^{-1}$. Here $W=1$, and $B(A,W)$ is a forest with $c(A)$ components. The verifier performs unit Tietze eliminations in the [overlap presentation](the-overlap-presentation-for-the-one-tetrahedron-return-pair.md). It gives a free group on exactly $c(A)-1$ generators in all the indicated successful entries. In degree four it gives $\langle s,u\mid (us)^2=1\rangle=\mathbb Z*C_2$, whose torsion excludes a sphere. These checks concern at most sixteen packets.

For the maximal quotient specifically, success upstairs implies success on the packet action. Indeed its stabilizer *in $B$* is the image of $H$. A native $a$-return projects to a power of a packet $a$-return; a native $w$-return projects to the identity. Hence normal generation upstairs implies that the stabilizer in $B$ is normally generated by packet $a$-returns. In the preimage in $K$, the other kernel $\langle\!\langle w\rangle\!\rangle_K$ is generated by all based packet $w$-returns and their stabilizer conjugates, since $w$ fixes every packet. This supplies full normal generation at the maximal packet action and rules out degree four. An arbitrary further quotient need not have this surjectivity property.

In degree nine the fraction $b$ is exactly $1/3$. In degree sixteen it is exactly $3/4$. In degree eight it is at least $3/4$, since every point of a projected triple must lift in native triples. Thus arbitrarily sparse positive triple density cannot support any maximal $w$-trivial packet of degree above three. Degree nine and degree sixteen are realized by the corresponding successful actions themselves, with both cycle lengths present. The classification leaves unrestricted the action on fibres over the maximal quotient, including the case where this quotient is a single point.

## Regular six-colour coordinates away from $O(bk)$ local arrows

There is also a uniform local conclusion when the global braid quotient has degree one. In the native amalgam let $V=\langle a,d\rangle$, $J=\langle a,e\rangle$, $e=(ad)^{-1}d(ad)$. Map $V$ onto $S_3$ by assigning distinct transpositions to $a,d$. Then $e$ has the same image as $a$, by the braid identity in $S_3$. Suppose a $V$-orbit has no triples of either colour. The $a,e$ permutations on it are both fixed-point-free involutions. Every $J$-component is an even alternating circuit, so its sheet stabilizers map trivially to $S_3$ (each generator step has the same transposition image). In a sphere the $V$-stabilizer is normally generated by the incident $J$-stabilizers, by the [native amalgam presentation](cyclic-quotients-of-the-native-schreier-node-stabilizers.md). The entire orbit therefore projects onto the regular $S_3$-set. It meets at least three incident $J$-orbits, since $J$ has image of order two. If the overlap group is trivial then all $V$-nodes are leaves of the amalgam tree, excluding any such orbit. In general the number of triple-free $V$-orbits is at most $r/2$ for overlap rank $r$, by the sum of their excess valences in the amalgam tree.

On the original $k$ sheets this gives a function to the regular $S_3$-set obeying both $A,D$ generator steps with at most $8bk$ exceptional directed arrows. Use the equivariant maps just proved on the triple-free orbits. On the other orbits delete every sheet on an $A$-triple or $D$-triple, at most $2bk$ sheets in total. The remaining two-colour graphs consist of paths and isolated sheets: any alternating circuit would have used both its arrows at every sheet and hence would already be a whole triple-free orbit. Such paths can follow the two prescribed reflections exactly. Restore the deleted sheets with arbitrary coordinates. Only incoming and outgoing arrows of the two colours at the deleted sheets can violate equivariance. This constructs approximate regular coordinates for the subgroup $V$; controlling the arrows of $t$ on the same coordinates is a further constraint.
