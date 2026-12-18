# Reflected lifts of the nine-sheet modular registration

The [nine-sheet action with two simultaneous switches](switching-two-noncrossing-coefficients-on-the-five-residue-braid.md) in the flag mother has a full, trivial filled stabilizer. It has factorially many larger modular lifts satisfying the two fixed noncrossing involution tests and the full-cycle conditions. In the reflected family below **only the original copy number can give a sphere**. This holds for every allowable choice of second switches at the larger degree.

## The lifted actions

All products of sheet permutations act on the right in walking order. Let the odd copy number be $m$, let $L:j\mapsto j+1$ on the copies, and set $A=L^{(m-1)/2}$, so $A^{-2}=L$. Fix any reflection $\alpha$ of $L$. Write
$$
         d=A\alpha,\qquad b=A\alpha A^{-1},\qquad bd=A.
$$
Take an involution $P$ such that $dP$ is full and $e=PbP$ commutes with $d$. Put $\pi=PA$,
$$
      \tau=A^{-1}\alpha,\qquad J=A^{-1}\pi^{-1}ed\pi A .
$$
On $9m$ numbered sheets $9j+i$ lift the involution $v$ by the following directed arrows. Include the inverse transport on the reverse arrow.

| Residues | Copy transport |
|---|---|
| $0\to2$ | $\pi\alpha$ |
| $1\to4$ | $\pi$ |
| $6\to3$ | $\alpha\pi\alpha$ |
| $5\to7$ | $\tau$ |
| $8\to8$ | $J$ |

Let $f$ be the shift by $(9m-1)/2$ on those numerical sheets and put $h=f^{-1}v$. The first switch $U$ has arrows $1\to6$ and $2\to4$, each with transport $\alpha$. Then $vUv$ has arrows $0\to1$ with identity transport and $3\to4$ with transport $\alpha$. Both are noncrossing. In $U$ the two pairs of residue types nest with the same reflection and in $vUv$ the $0\to1$ pairs are adjacent. The cube $h^3$ acts identically. For instance the cycle through residues $0,7,6$ demands $A\tau A^{-1}=(\pi\alpha)A(\alpha\pi\alpha)$, and the one through $2,5,4$ demands $A\tau A^{-1}=\pi A^{-1}(\pi\alpha)$. The two right sides equal $\alpha A^{-1}$ since $P^2=1$. The cycle through $1,3,8$ demands $A(\alpha\pi\alpha)A J A^{-1}\pi^{-1}=1$, which is the definition of $J$. Thus both full-cycle tests in the five-residue construction hold.

These numerical lifts retain a factorial registration at linear degree. Write $m=2r+1$. To see this, construct an involution $E$ commuting with $b$ such that $dE$ is full. The union of $d,b$ is a path because $db$ is full. Choose any disjoint pairs of the $r$ transpositions of $b$. For each pair replace those two edges by the unique other pairing of their four ends which leaves the single path connected. The other replacement closes its middle segment. Earlier operations never touch a later chosen edge. The resulting $E$ exchanges the two chosen $b$-pairs compatibly with $b$, fixes its one fixed site, and retains the entire choice of paired edges. Set
$$
                          P=d(dE)^{(m+1)/2}.
$$
Then $P$ is an involution, $dP$ is full, and $PdP=E$. Thus $PbP$ commutes with $d$. For even $r$ this gives at least $(r-1)!!$ distinct choices. The old $1\to4$ arrow reads back $\pi$, hence $P$. This count precedes the full stabilizer and seam exposure tests.

## Binary characters from the complete ordered rows

At either of two endpoints for the second switches, choose no switches or choose all $m$ sites of residue seven. At each endpoint the binary nullity of the actual punctured $45m$-row system is at least $2m$.

Here is a group-ring certificate independent of $m$ and of the registration. Work over $\mathbb F_2[G]$, with $G=\langle P,d,e\mid P^2=d^2=e^2=[d,e]=1\rangle$. Use $b=PeP, A=bd, \alpha=dbd$. These words give all transports in the preceding table and the wrap $L=A^{-2}$. On the 45 coarse sites put one variable per site with coefficients in this ring. Each of the four positive slots of the [quartic presentation](a-quartic-permutation-equation-from-the-two-rails.md) contributes the monomial for the copy transport from the beginning of its row to that slot. Initially include its fourth slot everywhere.

In each of the two matrices a sequence of 42 monomial pivots leaves columns 19, 40, 44 in zero-based numbering. The only remaining row supports are
$$
         29:\{44\},\qquad 37:\{44\},\qquad 41:\{40,44\}.
$$
Every remaining coefficient is invariant under right multiplication by $Z=A^{-3}d$. These identities are in the free product $C_2*(C_2\times C_2)$. The [certificate](verify_reflected_quartic_braid_lifts.py) lists both pivot sequences. It constructs the four slots directly, freely reduces the alternating factor words, swaps terms in or out modulo two, and checks the support and right invariance of every surviving entry. Monomial pivots are invertible on every action on the copies.

Assign column 19 an arbitrary binary function and give columns 40 and 44 independent functions constant on the $Z$-orbits. The reflection $Z$ has $(m+1)/2$ orbits. Each row then vanishes by pairing its terms with their right translates. This gives $2m+1$ independent characters before the puncture, which changes a single entry and costs at most one dimension.

An individual second switch exchanges two suffixes. Modulo two the changes to those two rows are equal, so the matrix changes by rank at most one. Moving the truncated suffix with its row gives the same assertion in the punctured system. Consequently a choice of $s$ residue-seven switches needs at least
$$
                   2m-\min(s,m-s)\ \ge\ (3m+1)/2                 \tag{1}
$$
additional switches of other residues for a trivial native group.

## The maximum number of other switches

The compulsory pairs of target slot four in the notation of the five-residue construction appear between phases $4_j,5_j$ and between phases $7_j,8_{j\alpha-1}$. Indeed these are the images in $f$ order of the two types of pairs of $vUv$. On the target circle a second switch at sheet $i$ pairs its slot 1 to slot 0 at $ivf^{-1}$.

The short $4_j,5_j$ chords rule out starting phases two and five. The long $7,8$ chords separate the gaps inside those consecutive phases from the gaps outside, ruling out starting phases six and eight. Tracing the boundary of an outside gap in copy $j$ crosses its $7_j$ chord to phase eight of copy $j\alpha-1$, followed by the outside gap of copy $j\alpha$. Thus the only possible destination copies for the remaining switches are $j$ and $j\alpha$.

For a source of phase zero or one the destination is respectively phase seven in copy $jP\alpha$ or phase zero in copy $jP$. Thus $jP\in\{j,j\alpha\}$. For a source of phase three or four, the destination is phase two in copy $jdPd$ or phase six in copy $j A^{-1} P A$. Equivalently $uP\in\{u,ub\}$ at $u=jd$ or $u=jA^{-1}$. Since $dP$ is full, the alternating path of $P,d$ has one fixed site of $P$.

Consider an ordinary two-copy face $\{j,j'=j\alpha\}$. Away from the unique fixed-site exceptions its candidate pairs, written as source phase in copy $j$ followed by destination phase, are drawn from
$$
          0_j\to7_j,\quad 1_j\to0_{j'},\quad
          3_j\to2_{j'},\quad 4_j\to6_{j'},
$$
and their images under $j\leftrightarrow j'$. The first two arise when $P$ matches the $\alpha$-pair. The last two arise when it matches the $b$-pair transported by $d$ to this same face, since $bd=A$. At most **two** of the eight pairs are mutually noncrossing. This follows by ordering their sixteen endpoints in the two copies, with slot zero preceding slot one in each phase. The finite chord check in the certificate tests all subsets.

For completeness, the exceptional case in the first pair of phases, when $jP=j$, allows only $0_j\to7_{j'}$ and $1_j\to0_j$ in those phases on the whole face. Its maximum rises by at most one. The exception in the last pair of phases allows only $3_j\to2_j$ and $4_{j'}\to6_{j'}$, after choosing $j$ so that $jd$ is fixed by $P$. Its maximum rises by at most two. These bounds also hold jointly; the certificate checks every combination with each choice of orientation.

The singleton $\alpha$-face at $j_0$ contributes no such pairs unless $P$ fixes $j_0$ or $j_0d$. In the first event the two possible pairs in phases zero and one cross, so at most one contributes. In the second event phases three and four contribute at most two. For $m>1$ those two events exclude each other. Each consumes the corresponding exception from the ordinary faces. In total the number of non-seven switches is at most
$$
                          (m-1)+1+2=m+2 .                        \tag{2}
$$
In particular every odd $m\ge5$ violates (1).

For $m=3$ the only $P$ for each reflection origin that satisfies the two involution conditions and the full-cycle test is $\alpha$. In this case the unpunctured matrix still has nullity two **after imposing all individually eligible row variants simultaneously**. The certificate checks these 135 binary columns at all three origins. A single removed occurrence leaves a nonzero character. At $m=1$ the [original complete certificate](verify_quartic_braid_port.py) applies. The obstruction concerns the stated transports, their fixed first switch and all their second switches.
