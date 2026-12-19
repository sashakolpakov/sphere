# Disjoint supports and a positive three-letter return

Use the [uniform eight-cycle mother](a-uniform-eight-cycle-in-the-two-block-mother.md).
All permutations compose rightmost first, while group elements along
a walk multiply in traversal order. Write $c$ for cycle count, including
fixed points.

On $n\ge1$ names choose permutations $P,Q$ and form
$$
             A=P^2Q^{-1},\qquad C=Q^2P^{-1}.                    \tag{1}
$$
Require on **each** orbit $J$ of $\langle A,C\rangle$ that
$$
           c_J(A)+c_J(C)+c_J(AC)=|J|+2 .                        \tag{2}
$$
The group to test is
$$
       G(P,Q)=\langle X_i\mid
           X_i X_{P^{-1}i} X_{Q^{-1}i}=1\ \ (1\le i\le n)\rangle. \tag{3}
$$
Every letter occurs three times, allowing repetitions, and all signs
are positive. The constant map $X_i\mapsto1\in\mathbb Z/3$ gives a
surjection. In particular testing whether all $X_i$ coincide in this
group is equivalent to testing $G(P,Q)\cong C_3$.

**Theorem.** For fixed named $A,C$ satisfying (2), let $L_h(A,C)$
count pairs in (1) for which (3) has order $h<\infty$. For a positive
integer $h$ let $\Omega(h)$ count prime factors with multiplicity.
Only multiples of three can occur. Then
$$
 \begin{aligned}
      L_h(A,C)&\le 48 n^{\Omega(h)} S_{2nh},\\
      L_3(A,C)&\le 48n\, S_{6n}.                             \tag{4}
 \end{aligned}
$$
This is a sufficient lower-bound test. The number sought on the
left counts the possible $P$ solving $P^2 A^{-1}P=AC$ for which
(3) has order $h$, since $Q=A^{-1}P^2$ is forced. Alternatively one may generate $P,Q$
first and compute (1) without solving a permutation equation.
The result does not establish unbounded logarithmic growth per
name for these counts.

## The finite case forces transitivity

Write $H=QP^{-1}$, so $P=AH$, $Q=HAH$ and $C=HAH^2$. With
$Y_i'=X_{P^{-1}i}$, rotate the relation at $Hi$ in (3) to read
$$
               Y_{Hi}'Y_i'Y_{AH^2i}'=1 .
$$
Take a free generator per orbit of $\langle A,C\rangle$, writing
$f_i$ for the generator of the orbit containing $i$. Then
$Y_i'=f_{Hi}^{-1} f_i$ solves every row because $f_{AH^2 i}=f_{H^2i}$
and $f_{HAH^2i}=f_i$. Finiteness forces each such difference to
vanish, so $H$ and therefore $P,Q$ preserve these orbits. If there
are two or more orbits, mapping all the letters of one orbit to
a generator of the first factor and the remaining letters to a
generator of the second gives a surjection onto $C_3*C_3$. Thus there
is only one orbit in the finite case.

For example, let $P$ be a full cycle with $3\nmid n$, and $Q=P^2$.
Then $A=1$, $C=P^3$ is full, and (2) holds. Two consecutive rows
of (3) give $X_i=X_{P^{-3}i}$, by cyclic rotation and cancellation.
This gives $G(P,Q)=C_3$.

## Disjoint supports

Use $m=4n$ names $s_i,r_i,b_i,c_i$. Put
$$
 T(c_i)=s_i,\quad T(s_i)=r_i,\quad T(r_i)=b_i,\quad
 T(b_i)=c_{\sigma i}
$$
for a permutation $\sigma$ to be chosen using only $A,C$. Put
$$
 R=\prod_i(r_i\,b_{Pi}),\qquad S=\prod_i(s_i\,c_{Qi}),\qquad
 W=RS,\qquad p=TW .
$$
The supports are disjoint. In the notation of (5) of the eight-cycle
calculation, $T=pSR$, $U=p^{-1}Rp$ and $V=p^2 S p^{-2}$. Thus
$$
 U=W T^{-1}R T W,\qquad V_0=T^{-1}VT=W T S T^{-1}W.
$$
In $U$ the pair at $i$ is $c_{Qi},b_{P^2i}$, while in $V_0$
it is $b_{Pi},c_{Q^2i}$. Equivalently
$$
                  U=\prod_j(c_j\,b_{Aj}),\qquad
                  V_0=\prod_j(b_j\,c_{Cj}).
$$
These coefficients are fixed by $A,C,\sigma$. Conversely the named
$p$ recovers $W$ and then $P,Q$.

Suppress $s_i,r_i$ along the $T$ cycles when computing the cycles of
$UT$ and $V_0T$. The remaining rotation exchanges the two types by
$c_i\mapsto b_i,\ b_i\mapsto c_{\sigma i}$. The same suppression
works for connectivity since $U,V_0$ fix the suppressed types. Also
$c(T^{-1}V)=c(V_0T)$ by inversion and cyclic rearrangement. The
coefficient requirements become
$$
 \langle A,C,\sigma\rangle\ \text{transitive},\qquad
 c(A)+c(C)+c(\sigma A)+c(\sigma C^{-1})=2n+2.                    \tag{5}
$$

In fact (2) is necessary and sufficient for a choice of $\sigma$
in (5). For sufficiency start with $\sigma=A^{-1}$. If there are
$u$ orbits of $\langle A,C\rangle$, the sum in (5) is $2n+2u$.
Join the orbits along any tree by multiplying $\sigma$ on the left
by transpositions between corresponding representatives. Each step
merges two components and decreases both of the last cycle counts
by one. For the converse put $\alpha=\sigma A,\ \beta=\sigma C^{-1}$.
The cycles of $\alpha^{-1}\beta=(CA)^{-1}$ are edges of a bipartite
graph connecting the orbits of $\langle A,C\rangle$ to the orbits
of $\langle\alpha,\beta\rangle$ containing them. This graph is
connected by (5). For $v$ orbits on the second side,
$c(AC)\ge u+v-1$. The cycle inequalities give
$$
 \begin{aligned}
 c(A)+c(C)+c(AC)&\le n+2u,\\
 c(\alpha)+c(\beta)+c(AC)&\le n+2v .
 \end{aligned}
$$
Their sum forces equality throughout by (5), proving (2).

## The signs in the group

Start with (6) of the eight-cycle calculation,
$$
 x_j=(x_{p^{-1}j}^{-1}x_{p^{-1}Rj})(x_{pSj}x_{pj}^{-1}).
$$
One factor vanishes at each position. The two equations on a $W$
pair make the letters inverse, giving $x_{Wj}=x_j^{-1}$. On the
support of $R$, substitution of $p^{-1}=WT^{-1}$ now gives
$x_j=x_{T^{-1}j}x_{T^{-1}Rj}^{-1}$. On the support of $S$ one
gets $x_j=x_{Tj}x_{TSj}^{-1}$ from $p=TW$.

Write $B_i=x_{b_i}, D_i=x_{c_i}$. Thus
$x_{r_i}=B_{Pi}^{-1}$ and $x_{s_i}=D_{Qi}^{-1}$.
The equations at $b_{Pi}$ and $c_{Qi}$ respectively read
$$
           D_{Qi}=B_{P^2i} B_{Pi},\qquad
           B_{Pi}=D_{Q^2i} D_{Qi}.
$$
The second therefore reduces to $D_{Q^2i}=B_{P^2i}^{-1}$ by
right cancellation. Set $X_i=B_{P^2i}$ and eliminate the $D$
letters in the first equation to obtain exactly (3). The
substitutions are reversible over any group.

We have now obtained a twisted square
$$
 K^2=YKZ,\qquad
 G_K=\langle z_i\mid z_i z_{Ki}=z_{Zi}\rangle \cong G(P,Q)       \tag{6}
$$
on $d=4m=16n$ names by the four-role calculation in the
[eight-cycle note](a-uniform-eight-cycle-in-the-two-block-mother.md#recovery-and-full-group-calculation).
It gives the actual presentation before requiring triviality.
The transitive pair $Y,Z$ is fixed by $A,C$ and our choice of $\sigma$, meets
$c(Y)+c(Z)+c(Y^{-1}Z)=d+2$, and the named $K$ determines $p$.

## The direct finite group lift

One can [lift the twisted square](finite-stabilizer-quotients-in-the-twisted-square.md)
on $16n$ names at a cost of $96nh$ tetrahedra. Instead, use just
the positive presentation, starting again at (1)–(3). Write
$G=G(P,Q)$, with $|G|=h$, and let $\phi:G\to\mathbb Z/3$ send
every $X_i$ to 1. Use the three transports
$$
              D_0=P^{-1},\qquad D_1=Q^{-1}P,\qquad D_2=Q .
$$
In particular $D_2 D_1 D_0=1$, and
$$
          Q D_1D_0^{-1}Q^{-1}=A,\qquad
          Q D_2D_1^{-1}Q^{-1}=C .                               \tag{7}
$$

Use $hn$ sites on each shore. On the positive shore define
$$
             M_j(g,i)=(g X_i,D_{\phi(g)+j}i),\qquad
             j\in\mathbb Z/3 .
$$
These are permutations since the output sheet determines
$\phi(g)$, hence the inverse transport, then $i$ and $g$.
Use matchings $(M_0^{-1},M_1^{-1},M_2^{-1},1)$, directed from
the positive shore to the other shore. The three old matchings
have exactly one component per sheet on the positive shore.
Indeed $M_t M_s^{-1}$ preserves the sheet, and on it acts by
$D_{r+t}D_{r+s}^{-1}$ for $r=\phi(g)-1$. The ratios generate
a transitive action by (7) and the finite-case transitivity
proved above. The three pairwise cycle counts per sheet are
$c(A),c(C),c(CA)$ in some order, hence sum to $n+2$. Thus
each old component has trivial filled group by the
[plane anchor calculation](three-positive-cycle-systems-from-complementary-packet-transports.md#direct-calculation-in-the-flag-stabilizer).

After contracting these components the fourth arrows go from
$g$ to $g X_i$ for all $g,i$. The remaining return words are
the cycles of $M_j$, since the fourth matching is followed by
an old matching backwards. They all have length three. Starting
at $(g,i)$ with $\phi(g)+j=0$, the three transports give exactly
$$
               i\longmapsto P^{-1}i\longmapsto Q^{-1}i
                   \longmapsto i.
$$
The sheet returns to $g$ by (3). The phase $\phi(g)+j$ visits
each residue once, so each cycle is accounted for exactly once.
In particular the filled words are all the relators of (3)
started at every sheet. This works even for repeated letters
in a row and includes the case $n=1$.

These arrows connect the sheets since the $X_i$ generate $G$.
Every closed walk gives a word evaluating to 1 in $G$, hence a
product of conjugates of the relators and their inverses.
Each conjugate lifts as a path, a filled return and the reverse
path. This proves full normal generation after pinning a tree
of the sheets. The [flag mother criterion](mother-group-permutation-coordinates.md#the-exact-sphere-subset)
now gives an unmarked sphere with $2nh$ tetrahedra.

## Recovering the transports and counting regular subgroups

Fix a representative of the unmarked output. There are at most
48 choices of colours and shores. The colours on one tetrahedron
propagate uniquely, and there are two shore choices. Identify the
shores by the fourth matching and read off $M_j$ on the positive
shore. Choose any one positive site $v_0$, independently of the
order of the first three colours. The equations
$$
        \psi(v_0)=0,\qquad \psi(M_jv)=\psi(v)+1\pmod 3
$$
have a unique solution for a valid reading by connectivity.
For any origin $\psi(g,i)=\phi(g)-\phi(g_0)$ with
$v_0=(g_0,i_0)$. Among the 48 choices one can always read the
first three colours in the cyclic order shifted so that the map
indexed $j$ is the original $M_{j-\phi(g_0)}$. In this reading,
writing $M_j^{\rm read}$ for the obtained maps, the permutations
$$
         N_j(v)=M^{\rm read}_{j-\psi(v)}(v)
         \quad\text{satisfy}\quad
         N_j(g,i)=(g X_i,D_j i).
$$
This operation merely permutes the three outgoing arcs at each
site and preserves transitivity. Left translations of $G$ now
commute with all three $N_j$.

Let $D$ denote the simultaneous centralizer of the $N_j$. It acts
freely by transitivity, hence $|D|\le nh$. The $h$ components of
the ratio action $\langle N_tN_s^{-1}\rangle$ are precisely the
sheets, again by (7). The group $D$ permutes them, and any origin
in the chosen reading gives a subgroup $J\le D$ of order $h$ acting
regularly on them. In particular $D$ is transitive on the components.
Put $u=|D|/h\le n$.

There are at most $u^{\Omega(h)}$ candidate subgroups. Fix one
component and order the others. Start with the trivial subgroup.
To construct a given $J$, take the first component outside the
current orbit and adjoin the unique element of $J$ carrying the
fixed component there. Among elements of $D$ there are $u$ choices
by transitivity. Each adjunction increases the subgroup strictly,
so the depth of this tree is at most $\Omega(h)$. The process ends
at $J$ since the action is regular.

For a given $J$, the permutations induced by $N_j$ on $J$-orbits
recover the three transports $D_j$ up to simultaneous relabelling.
Use (7) to name the two successive ratios as $A,C$. There are at
most $n$ such namings by their transitivity. In these names the
transports are $E_j=QD_jQ^{-1}$, so
$$
                       Q=E_2,\qquad P=E_1E_2 .
$$
The group $N_D(J)/J$ acts faithfully on the transport quotient.
Indeed a normalizing element inducing the identity agrees with an
element of $J$ on one site, hence everywhere by freeness. These
automorphisms act freely on the namings without changing the
recovered pair. Thus the quotient produces at most $nh/|N_D(J)|$
pairs. Conjugate subgroups give the same quotient up to isomorphism.
Summing over classes of candidate subgroups gives a bound of
$$
      \sum_{[J]}\frac{nh}{|N_D(J)|}
        =\frac{n}{u}\,\#\{J\}
        \le n u^{\Omega(h)-1}\le n^{\Omega(h)}
$$
per reading. This proves (4).

## A nonabelian check of the multiplication order

Take $P=(1\,3)(2\,4)$, $Q=(1\,2)(3\,4)$. Then $A=Q$, $C=P$
and the three double transpositions attain (2). Writing the four
letters as $a,b,c,d$ gives
$$
                    acb=bda=cad=dbc=1 .
$$
The three-cycle on $b,c,d$ acts by automorphisms by cyclically
rotating rows. Set $u=ba^{-1}$, $v=ca^{-1}$, $w=da^{-1}$,
$z=a^{-3}$, and let $\alpha$ denote conjugation by $a$. The first
and third rows give $v\alpha(u)=z=v\alpha^2(w)$, hence
$\alpha(w)=u$. By symmetry $\alpha(u)=v$, $\alpha(v)=w$.
The second row now gives $u^2=z$ and similarly $v^2=w^2=z$.
Thus $z$ is central. The last row gives $wvu=z$, so
$w=z^{-1}uv$. Squaring yields $(uv)^2=z^3$, or
$uvu^{-1}v^{-1}=z$. Conjugating $v$ twice by $u$ shows $z^2=1$
since $u^2$ is central. Every element therefore has the form
$z^e u^f v^g a^j$ with $0\le e,f,g<2$, $0\le j<3$.

These 24 places are attained in $Q_8\rtimes C_3$, where a
generator $t$ of $C_3$ cycles the quaternion units
$i\to j\to k\to i$. Take $a=-t$, $b=i t$, $c=j t$, $d=k t$.
The four products are one, and $a^3=-1$ and $ba^{-1},ca^{-1}$
already generate $Q_8$. Hence the group has order 24. The checker
also kills all lifted words by reversible single-occurrence
eliminations after pinning 23 arrows, independently verifying
the kernel calculation.

[Checks of the signed words, the two finite lifts and the deck groups](verify_positive_three_letter_return.py)
