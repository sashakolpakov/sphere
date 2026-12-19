# Equal involutions and a bound in terms of their distance in the cubic mother

Take the [rank-two subgroup of the mother](the-intermediate-ranks-of-the-universal-two-square-subgroup.md)
on two layers of $m$ sites. Products act from the rightmost factor first.
In the fixed action of $L=\langle z,k^{-1}z^{-1}k^2\rangle$ write
$$
 Z(0,i)=(1,i),\qquad Z(1,i)=(0,ti),\qquad
 Y(0,i)=(0,pi),\qquad Y(1,i)=(1,qi)
$$
where $p,q$ are involutions, possibly with fixed points. Assume
$\langle Y,Z\rangle$ is transitive and
$c(Y)+c(Z)+c(Y^{-1}Z)=2m+2$, with $c$ counting cycles.
An extension assigns $K$ to $k$, so $K^2=YKZ$. We need only
the mod-two consequence of the normal generation test
$$
             x_i+x_{Ki}+x_{Zi}=0\quad\text{for every site}
                 \quad\Longrightarrow\quad x=0.                 \tag{1}
$$

**Theorem.** Set $w=|qp|$, where $|\sigma|=m-c(\sigma)$ is
transposition length. The number of these extensions passing (1),
even allowing the coefficients to vary up to simultaneous renaming
within the displayed form, is at most
$$
                   \exp\big(O(m+w\log(2m))\big).
$$
This also bounds the number of labelled roots for any fixed pair
$Y,Z$. In particular $p=q$ gives an exponential bound with
arbitrary return $t$. For a superexponential count, some sequence
must have $w=\omega(m/\log m)$. Below we identify two more specific
quantities whose sum must be that large.

## Reducing to two partial matchings

Let $\lambda$ be the layer bit. The assignment
$x_i=\lambda(Ki)+\lambda(i)+1$ solves the equations in (1) because
$\lambda(K^2i)=\lambda(KZi)$ and $Z$ flips the bit. Thus $K$ swaps
the layers. Write $K(0,i)=(1,ai)$ and $K(1,i)=(0,cti)$, where
$c$ without parentheses denotes a permutation. The equations become
$$
                      p=c t a t^{-1} c,\qquad q=a c a .           \tag{2}
$$
Indeed $B=KZ^{-1}$ acts by $c,a$ on the two layers, and
$Y=KBK^{-1}$ makes $B$ an involution. Thus $a,c$ are partial
matchings. Conversely (2) with these matchings gives a root.
Writing $u_i,v_i$ for $x_{Z^{-1}(0,i)},x_{Z^{-1}(1,i)}$, the
linear system in (1) becomes
$$
                 u_i=v_i+v_{ci},\qquad v_i=u_{ti}+u_{tai}.        \tag{3}
$$
These equations force $u$ to be constant across $c$ and zero
at its fixed sites, and likewise for $v$ across $a$.

Put $k=|p|=|a|$, $r=|q|=|c|$, $V=c(t)$. Transitivity is equivalent
to transitivity of $\langle p,q,t\rangle$. The coefficient equation
reads
$$
                         V+c(qpt)=k+r+2.                        \tag{4}
$$
Indeed the product $Y^{-1}Z$ alternates between layers and its
square on layer zero is $ptq$, conjugate to $qpt$.
For two partial matchings draw both colours, omitting fixed loops,
counting an isolated site as a path and a doubled edge as a polygon.
Write $d_0$ for the polygon count of $p,q$, and put
$$
        b=k-d_0,\qquad b'=r-d_0,\qquad w=b+b'.
$$
For the last identity, each path contributes one cycle of $qp$
and each polygon contributes two. There are $m-k-r$ paths.
By (4) and $|c(qpt)-V|\le w$, we have $k-V\le b-1$.

## What the linear group test forces

Consider the components $E$ of $\langle a,t\rangle$. Write $g$
for the number without fixed sites of $a$, called closed here, and
$o$ for the number of the others. Let $C$ denote the components of
the two matchings $a,q$. They have $f=m-k-r$ paths and $d$ polygons,
where $d$ can differ from $d_0$. We claim
$$
                              g\le d+b .                        \tag{5}
$$

All spaces below are over $\mathbb F_2$. Form the space $H$ of
vectors $h$ constant on $a$-orbits with zero sum around every
$t$-cycle. Its dimension is $m-k-V+g$. Indeed the $V$ sum equations
on the $m-k$ orbit variables have a row dependence exactly when
the row weights are constant across all $a$-pairs and vanish on
cycles containing an $a$-fixed site. This leaves one independent
weight per closed component.

Let $s$ be a vector constant on both $p$- and $q$-orbits. The image
of these vectors under $\Delta s=(s_{ti}+s_i)_i$ has dimension
$m-k-r+d_0-1=m-r-b-1$ because the only kernel consists of constants.
It lies in the $m-V$ dimensional space of zero sums around $t$,
as does $H$. Consequently
$$
                 \dim(H\cap\operatorname{im}\Delta)
                    \ge f+g-b-1 .
$$
If $\Delta s\in H$, set $v_i=s_i+s_{ai}$ and $u_i=s_i+s_{ci}$.
Since $ac=qa$, the first equation of (3) holds. For the second,
$c t a=p c t$ gives
$u_{ti}+u_{tai}=s_{ti}+s_{tai}=s_i+s_{ai}$.
By (1) we have $v=0$, so $s$ is constant on each $C$.
The dimension of the intersection is at most $f+d-1$, proving (5).

## Two diagrams and their common pieces

Set
$$
       R=aq,\qquad a'=tat^{-1}=cpc,\qquad a''=cqc=R^4q .
$$
Let $D$ be the two-matching diagram $a,a'$ within the $E$'s,
and let $P$ count its polygons. The diagram $D_0$ of $a,a''$
within the $C$'s is the orbit diagram of $\langle a,R^3\rangle$
since $a''a=R^3$. Let $\ell$ count the $C$-paths with size
divisible by three, and $d_3$ the $C$-polygons with half-size
divisible by three. Write $L=2d_3+\ell$.

A $C$-path carries one $R$-cycle, reversed by $a$. If the size
is divisible by three, $a$ preserves one of the three $R^3$-cycles
and exchanges the other two. This yields a path and a polygon of
$D_0$. Otherwise it yields one path. A $C$-polygon carries two
$R$-cycles exchanged by $a$, hence one or three polygons of $D_0$
according to the same divisibility test on the half-size. Thus
$D_0$ has $f$ paths and $d+L$ polygons. Since
$|a'(a'')^{-1}|=w$, the cycle counts of $a'a$ and $a''a$ differ
by at most $w$. It follows that
$$
              m-2k+2P\ge f+2(d+L)-w,\qquad P\ge d+L-b'.         \tag{6}
$$

Keep all edges of $a$ and only the common matching edges of $a',a''$.
Every resulting component is contained in both an $E$ and a $C$.
Let $s_0$ be the increase in component count from $D_0$ after these
deletions. We have $s_0\le w$ since each lost $a''$ edge uses two
sites moved by $a'(a'')^{-1}$ and the support has size at most $2w$.

Form the bipartite incidence graph $I$ on the $E$'s and $C$'s with
one edge per common piece just described. Its $j$ components are
the orbits of $\langle a,q,t\rangle$. Adding $p$ to $q$ alone joins
$m-r$ orbits down to $m-r-b$, so adding $p$ to this larger action
can join at most $b$ times. Thus $j\le b+1$. The cycle rank of $I$
is exactly
$$
                       \beta=L+s_0-g-o+j .                      \tag{7}
$$

## The doubled permutation actions

On two copies of the $m$ sites take the fixed-point-free matching
$\widehat a(i,\epsilon)=(ai,-\epsilon)$, and let $\widehat t$
act by $t$ on the positive copy and $t^{-1}$ on the negative copy.
The number $e$ of joint orbits satisfies $e\le 2g+o$, since an
$a$-fixed site connects the two copies of its component. The
permutation $\widehat t\widehat a$ alternates signs and its square
on the positive copy is $a'a$. The Euler formula for permutation
pairs defines the sum $G$ of the genera by
$$
             2V+m+(m-2k+2P)=2m+2e-2G .
$$
In particular $G\ge0$ and
$$
             P+G=k-V+e\le b-1+2g+o .
$$
Combining (5), (6), (7) now gives
$$
        G+\beta \le g-d+b+b'+s_0+j-1
                     \le 3b+b'+s_0\le4w .                      \tag{8}
$$
For $p=q$ this forces all doubled actions to be plane, and the
incidence graph is a tree. In this case a $C$ incident to multiple
$E$'s joins two or three of them by exactly the path or polygon
splitting described above.

## Recovering the extensions

Here are details of the counting step. The bound actually obtained
is $\exp(O(m+(G+\beta)\log(2m)))$ at prescribed $G,\beta$.

* Encode the doubled diagrams of the $E$'s as permutation maps
  with sign marks. A connected map with $n$ darts and genus $h$
  costs $O(n+h\log(2n))$ bits. Choose a spanning tree of its graph
  and a spanning tree of the dual using unused edges. Such a dual
  tree exists since contracting the first tree leaves all faces
  and a connected dual. Removing the dual tree edges leaves one
  face, the first tree and $2h$ other edges by Euler's formula.
  Encode the plane tree and its order of corners, insert the $2h$
  edges by their slots, then mark the slots of all remaining ends
  in order on the single face and use a noncrossing pairing.
  The last pairing is noncrossing since the dual tree can be
  removed by merging two different faces at each step, and reversing
  the merges successively splits faces. Unary counts per slot
  and a parenthesis string suffice. An isolated tree vertex has a
  single slot before any insertions.
* Group the one or two connected doubled diagrams at each $E$
  together. The sign-switching map $(i,\epsilon)\mapsto(i,-\epsilon)$
  commutes with $\widehat a$ and inverts $\widehat t$.
  Its value at one dart per connected diagram determines it by
  propagation, costing $O(\log(2|E|))$ bits per $E$. This recovers
  $a,t$ on the original sites. Mark the retained $a'$ edges.
* Encode each $C$ as a path or polygon with its two colours,
  hence also its $a''$ edges, and mark which of those are retained.
  The marks at both types of vertices cost $O(m)$ bits.
* To specify which common pieces on opposite sides are identified,
  choose a spanning forest in $I$. At each vertex order its local
  pieces by their first site in the chosen local record. Mark
  forest incidences and the edge towards the parent, if any. Send
  the vertex records in forest preorder, visiting children in local
  order. The forest shapes and the size compositions cost $O(m)$
  bits. Pair the remaining $\beta$ edges by explicit addresses.
  A paired piece is a connected graph with two matching colours.
  Its isomorphism to the piece on the other side is determined by
  the image of one site, so all these last alignments together
  cost $O(m)$ bits.

This specifies $a,q,t$ on common names. Recover $c$ and $p$ from
(2), then $K$. For fixed labelled coefficients, the simultaneous
centralizer of $Y,Z$ has order at most $2m$ by transitivity, so
there are at most $2m$ distinct readings per record on the prescribed
names. Summing over possible integer parameters keeps the stated
bounds. Thus a factorial supply of coordinated rewirings would
require $G+\beta=\Omega(m)$, and an arbitrarily slow superexponential
supply still needs $(G+\beta)\log(2m)/m$ unbounded.

## Four readings give simultaneous bounds

The estimate works with the minimum of $G+\beta$ over four
readings, and likewise with the minimum of $w$. In each case one
can send the choice in two bits and recover the original reading.
First one may swap layers, using old site $(1,i)$ as the new
$(0,i)$ and old $(0,ti)$ as the new $(1,i)$. This replaces
$(a,c,t)$ by $(t^{-1}ct,a,t)$ and $(p,q)$ by $(q,t^{-1}pt)$.

One may also reverse $Z$ before making that choice. Keep $B$,
put $Z'=Z^{-1}$, $K'=BZ'$ and $Y'=K'B(K')^{-1}$. This preserves
the square and the Euler equality, since $Y'$ is conjugate to
$Y$ and $Y'Z'=B(YZ)^{-1}B$. For the group test let $U$ have
one column $e_i+e_{Bi}$ for each two-element orbit of $B$, and
write $(P_Zh)_i=h_{Zi}$. On setting $h_i=x_{Z^{-1}i}$ the system
(1) becomes $h_i=h_{Zi}+h_{ZBi}$. Thus $h=Uz$ and the reduced
matrix on $z$ is $I+U^\top P_Z U$. Reversing $Z$ transposes
this matrix and preserves nonsingularity.

Transitivity follows too. For any indicator $s$ of a joint orbit
of $Y',Z'$, the vector $x_i=s_{K'i}+s_i$ solves (1) for the new
root by the square equation. Hence $s$ is invariant under $K'$
and $Z'$, which generate the original transitive group
$\langle B,Z\rangle$. In the displayed two-layer convention this
reversal replaces $(a,c,t)$ by $(tat^{-1},c,t^{-1})$, using
old $(1,t^{-1}i)$ as the new $(1,i)$. Both operations are
reversible up to simultaneous renaming. The argument uses only
the necessary mod-two test for the reversed reading.

## The unequal case contains the full mother problem

Take any input $Y_0,Z_0$ on $n$ names, transitive together with
$c(Y_0)+c(Z_0)+c(Y_0^{-1}Z_0)=n+2$. Put $X=Z_0^{-1}$.
Use $m=3n$ names $x_i,y_i,z_i$ on each of the two layers and fix
$$
 \begin{aligned}
     p&=\prod_i(y_i\,z_i),& q&=\prod_i(x_i\,z_i),\\
     t(x_i)&=z_{Xi},& t(y_i)&=y_{Y_0i},& t(z_i)&=x_i.
 \end{aligned}
$$
The $p,q$ diagram consists of $n$ three-site paths. These two
matchings let us change the type of a name while keeping its
index. Hence transitivity follows from that of $Y_0,Z_0$.
Also $c(t)=c(X)+c(Y_0)$. The permutation $qpt$ fixes every
$z_i$ and alternates $x,y$ with square $Y_0X$ on the $x$ names.
Thus $c(qpt)=n+c(Y_0^{-1}Z_0)$ and (4) holds.

For a permutation $D$ on the original names put
$$
           A=\prod_i(x_i\,y_{Di}),\qquad
           C=\prod_i(z_i\,y_{Di}),\qquad (a,c)=(A,C).
$$
Then $ACA=q$. The matching $CtAt^{-1}C$ pairs $y_{DXi}$ with
$z_{D^{-1}Y_0Di}$, so (2) holds exactly when
$$
                          D^2=Y_0 D Z_0 .
$$
The matching $A$ reads back the whole permutation $D$. This is an
injection into roots with fixed coefficients, even with the
$a,q$ diagram also consisting of three-site paths. We make no
assumption that every root for these coefficients is of this form.

The full group test is preserved. Write the original native rows
as $r_i r_{Di}=r_{Z_0i}$. For the new root let $g_s$ be the
generators with $g_s g_{Ks}=g_{Zs}$. Set
$u_j=g_{Z^{-1}(0,j)}$ and $v_j=g_{Z^{-1}(1,j)}$. The two
families of relations, in multiplication order, are
$$
                 u_j v_{Cj}=v_j,\qquad v_j u_{tAj}=u_{tj}.
$$
The first family kills $u$ on $C$-fixed sites and gives inverse
letters on $C$-pairs. The second does the same for $v$ on $A$.
Taking $r_i=v_{x_i}$, the first family now gives
$$
  v_{y_{Di}}=r_i^{-1},\quad v_{z_i}=1,\qquad
  u_{x_i}=1,\quad u_{z_i}=r_i,\quad u_{y_{Di}}=r_i^{-1}.
$$
The second row at $x_i$ becomes
$r_i r_{DXi}^{-1}=r_{Xi}$, since $D^{-1}Y_0D=DX$.
The row at $y_{Di}$ gives the same equation. Equivalently
$r_{Xi}r_{DXi}=r_i$, exactly the original rows after reindexing.
These eliminations are reversible in arbitrary groups.

### Both defects in all four readings

Put $F=tAt^{-1}$, $H=t^{-1}Ct$ and $J=tCt^{-1}$. In particular
$F$ pairs $z_i$ with $y_{D^2i}$, while $C$ pairs it with $y_{Di}$.
In the following table a pair of types denotes a perfect matching
between those types, fixing the third. In each row $a'$ and $a''$
are computed using that reading's return and matchings.

| Reading | $(a,c)$ | $p$ | $q$ | $a'$ | $a''$ | $\beta$ |
|---|---|---|---|---|---|---|
| Original | $(A,C)$ | $yz$ | $xz$ | $yz$ | $xy$ | $n$ |
| Swap | $(H,A)$ | $xz$ | $xy$ | $yz$ | $xy$ | $n-c(D)$ |
| Reverse | $(F,C)$ | $xz$ | $yz$ | $xy$ | $yz$ | $n-c(D)$ |
| Reverse then swap | $(J,F)$ | $yz$ | $xz$ | $yz$ | $xy$ | $n$ |

Indeed the types follow from (2). Hence $w=2n$ throughout.
The actions $\langle A,t\rangle$ and $\langle C,t\rangle$ are
transitive. On the $x$ names the first induces $X$ by $t^2$ and
$D^{-1}Y_0D=DX$ by $AtA$. These generate a group containing
$Y_0,Z_0$, and the other types are reached by $A,t$. The second
action has the same argument on the $z$ names. Conjugating by
$t$ or $t^{-1}$ therefore gives a single $E$ in every row. Its
matching $a$ has fixed sites, so $e=1$. The $a,a'$ diagrams
consist of paths of size three, giving $P=0$. Thus in every row
$$
        G=n+1-c(t)=c(Y_0^{-1}Z_0)-1 .
$$
The two types in the $a',a''$ columns differ, leaving no common
matching edge. The common pieces are just $a$-orbits, numbering
$2n$. The first and last rows have $n$ components of $a,q$.
The middle rows have $n$ isolated sites and $c(D)$ polygons.
Indeed conjugation by $a$ identifies the $a,q$ diagram with
$a,c$. In the swap row conjugating the latter by $t$ gives $C,F$,
the same pair as in the reverse row up to order. Their polygon
count is $c(D^{-1}D^2)=c(D)$. With one $E$ the incidence graph
is connected, proving the displayed cycle ranks.

For the [independent eight-site choices](independent-solutions-of-one-connected-twisted-square.md)
on $n=8s$ original sites we have $c(D)=s$ and $c(Y_0^{-1}Z_0)=s$.
One fixed pair on two layers of $m=24s$ names thus supports at
least $2^s$ distinct passing roots with $w=16s$ and
$\min(G+\beta)=8s-1$ across the four readings. This family meets
the necessary linear defect scale for factorial growth. The
injection itself preserves the input multiplicity.

[Direct checks of the group test, the component counts and the two defects](verify_two_layer_mother_involutions.py)
