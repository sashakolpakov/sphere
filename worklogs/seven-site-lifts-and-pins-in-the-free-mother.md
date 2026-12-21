# Seven-site lifts and pins in the free mother

Use **right actions** throughout this note, so $iST=(iS)T$.
All letters in words of the stabilizer quotient are also
multiplied in traversal order.

## A test on arbitrary pairs

Choose permutations $T,V$ on $d$ names and put
$$
                  H=V^{-1}T^{-1}V^{-1}T^2,\qquad
                  R=V^{-2}T V^{-1}.
$$
Select a subset $I$ of $k$ names missing at least one member of
every $V$ cycle. Keep the arrows of $V$ with **target** in $I$.
Close each resulting path to a cycle, fixing isolated names,
and call this permutation $J$. The tests are
$$
 \begin{aligned}
       |V|+|H|+k&=d-1,\qquad R J\text{ full},\\
   z_i z_{iT}=z_{iV},\qquad z_{iH}=z_i,\qquad z_j=1\ (j\in I)
          &\quad\Longrightarrow\quad z_i=1\ \text{for all }i
                               \text{ in every group}.
 \end{aligned}                                                       \tag{1}
$$
Here $|V|=d-c(V)$, and similarly for $H$. Let $B_{d,k}$ count
triples $(T,V,I)$ passing (1) up to simultaneous renaming.
Then
$$
     B_{d,k}\le 576\cdot 8(d+k)\,2^{d+k}\,
                         S_{4608(d+k)+96}.                          \tag{2}
$$
With no pins, $R$ full is equivalent to $V^{-3}T$ full.
In particular $T$ need not be full, unlike the original
[equal products test](equal-binary-products-for-two-images-of-a-full-cycle.md).
Each pin uses just one new sheet. The budget in (1) also says
that $k$ is exactly $c(V)+c(H)-d-1$.

For example take $T=(0\ 1)(2\ 3\ 4)$, $V=(1\ 2\ 3)$,
$I=\{3\}$. Then $H=(0\ 2)$, $J=(2\ 3)$, and
$R=(0\ 3)(1\ 2\ 4)$ becomes $R J=(0\ 2\ 4\ 1\ 3)$.
The equations at 0 and 4 kill $z_1,z_2$, so $z_0=1$ and
the only remaining relation is $z_3 z_4=1$. The pin kills this
free generator as well as joining the two cycles of $R$.

## The action on runs

Here is a more general lift, on $s$ names. It gives (1) on
taking $s=d+k$. In the [ordered runs](ordered-runs-for-the-equal-binary-product-test.md)
of the two-block action of $F(u,v)$ take $s$ copies of a
single run with sites $0,\ldots,6$ and use the permutation
$$
                     x=(0\ 5\ 3)(1\ 4)(2\ 6).
$$
The transport from a run to an $x$ cycle at site $j$ is $g_j$,
where
$$
                 (g_0,\ldots,g_6)=(1,1,1,a,b,c,e).
$$
Thus the permutation on all run sites is
$X:(i,j)\mapsto(i g_j g_{jx}^{-1},jx)$. Every $x$ cycle has
identity return, so $X$ has $3s$ cycles.

Define five permutations
$$
 \begin{aligned}
 A&=a^{-1}c b^{-1}a c^{-1}e b,& V&=b^{-1}e,&
 W&=e^{-1}c,& U&=a c^{-1} b,& P&=a^{-1}e^{-1}.
 \end{aligned}                                                       \tag{3}
$$
The first four are the returns on the internal cycles. Indeed
the route changes the site by $x^{-1}$ before advancing,
with transport $g_j g_{jx^{-1}}^{-1}$ at a symbol of site $j$.
The lists of symbols **before** these operations, writing
$E,F$ for the two types, are

| Return | List |
|---|---|
| $A$ | $F_0,E_5,E_1,F_3,F_6,E_4$ |
| $V$ | $F_1,E_6$ |
| $W$ | $E_2,F_5$ |
| $U$ | $E_3,F_4$ |
| $P$ | $E_0,F_2$ |

The last row is the path between runs. If $P$ is full, the
incidence graph is connected. Its cycle rank is $7s-s-3s+1$.
Thus the numerical conditions are exactly
$$
              |A|+|V|+|W|+|U|=s-1,\qquad P\text{ full}.             \tag{4}
$$

## A change of variables on the sheets

Put
$$
 \begin{aligned}
 K&=V W,\qquad Y=b^{-1}K,\qquad T=Y U,\qquad D=U Y=a b^{-1},\\
 L&=(T V)^{-1}W T V,\qquad B=b A^{-1} b^{-1}.
 \end{aligned}
$$
The four permutations $T,V,L,U$ can be arbitrary. Recover
$$
 W=T V L V^{-1}T^{-1},\quad K=V W,\quad
 a=U K,\quad b=U T^{-1}K,\quad c=b K,\quad e=b V.
$$
Direct multiplication gives
$$
 H=V^{-1}T^{-1}V^{-1}T^2=L B U,\quad
 P=K^{-1}U^{-1}V^{-1}K^{-1}T U^{-1}.
$$
Thus (4) uses $|V|+|L|+|B|+|U|=s-1$. The full group test reduces to
$$
         z_i z_{iT}=z_{iV},\qquad
         z_i=z_{iL}=z_{iB}=z_{iU}.                                \tag{5}
$$

Here are the eliminations. Write $q_j(i)$ for the letter at
site $j$ of run $i$, with the two exterior letters one.
The first run equation at $j$ states
$q_{jx-1}(i g_j g_{jx}^{-1})=q_{j-1}(i)q_j(i)$, where
$jx-1$ means subtract one from the site $jx$. The second is
$q_{j+1}(i)=(q_{jx}q_{jx+1})(i g_j g_{jx}^{-1})$.
Set $z_i=q_3(i)$. The required values are
$$
 \begin{array}{c|ccccccc}
 j&0&1&2&3&4&5&6\\ \hline
 q_j(i)&z_{i c^{-1}D}&z_{i b^{-1}D}^{-1}&z_i^{-1}&z_i&
       z_{iD}&z_{iD}^{-1}z_{ib}^{-1}&z_{ie}.
 \end{array}                                                       \tag{6}
$$
Indeed the first equation at 3 gives $q_2$ and the second
at 2 gives $q_6$. The first at 1 says
$(q_0q_1)(i)=z_{i b^{-1}}$, so the second at 3 gives $q_4$.
The first at 0 now gives $q_0$, the first at 4 gives
$q_1(ib)=q_4(i)^{-1}$ using the first at 1, and the second
at 4 gives $q_5$. Consistency of the equation at 1 requires
$$
                  z_{i b c^{-1}D}=z_i z_{iD}.                     \tag{7}
$$
The first at 5 together with the second at 1 gives
$z_{i c a^{-1}}=z_{i b}$, exactly $U$ invariance. The second at 5
gives $z_{ie}=z_{ib}z_{i bY}$ by that invariance, equivalently
$z_i z_{iT}=z_{iV}$. Now $b c^{-1}D=U V B$, so (7) is precisely
$B$ invariance.

The second at 0 and first at 6 require
$q_1(ic)=q_1(ie)=(q_5q_6)(i)$. The first equality is invariance
under $D^{-1} b W b^{-1}D=B^{-1}L B$, equivalent to $L$
invariance here. For the second equality,
$(q_5q_6)(i)=z_{iD}^{-1}z_{i bY}$, and (7) at $i bY$ gives
$z_{iD}=z_{i bY}z_{i bY D}$. Thus $(q_5q_6)(i)=q_1(ic)$.
The first at 2 repeats the equation for this product, and the
second at 6 repeats the identity $q_2q_3=1$. This proves (6)
and (5) in both directions in arbitrary groups.

## Installing the pins

Extend $T,V$ by the identity on fresh names $f_i$, one for each
$i\in I$. Take $L=1$ and $U$ the product of the transpositions
$(i,f_i)$. Then $B=H U$ and $|B|=|H|+k$ because each swap joins
a new singleton. Thus (4)'s length equation holds at $s=d+k$.
In (5) each fresh name has $z_{f_i}^2=z_{f_i}$, so $U$ invariance
gives the pins. The other invariance is exactly $H$ invariance
once the pins hold.

Now $P=V^{-1}U V^{-2}T U$ is conjugate to
$R(V U V^{-1})U$ by cycling the factors. The two final matchings
join $i V^{-1}$ to $f_i$ and then $f_i$ to $i$. Their product
has first return $J$ on the original names. In detail, on each
retained path the product advances from an original name to
the next one. From the last it visits the fresh names in reverse
order before returning to the first. Thus every cycle meets
the original set and the first return of the whole permutation
there is $R J$. This proves the cycle test.

Finally, from a lifted run system recover $a,b,c,e$ using
the ordered sites in each run. The transports along the $x$
cycles determine every $g_j$ from the three initial identities.
Recover $T,V,L,U$ and mark the subset of fresh runs at cost
at most $2^s$. The mates of the fresh runs give $I$. This
recovers exactly the requested data up to simultaneous renaming.
There are no fixed sites of $X$. Applying the ordered-run bound
with $7s$ sites and $s$ runs proves (2).

## When the product has to be shortest

For the general lift satisfying (4),(5), let $p=o(T,V)$ be
the joint orbit count, $r=o(L,B,U)$ and $j=c(H)-r$.
Then
$$
              j=p-1,\qquad |L|+|B|+|U|=|H|+2(p-1).                \tag{8}
$$
Indeed $P$ full gives joint transitivity of the two lists.
Since $H$ belongs to both subgroups, joining the $H$ cycles
within each orbit of the second list must connect the $p$
orbits of the first, so $j\ge p-1$. The transposition inequality
for $L B U=H$ gives
$|L|+|B|+|U|\ge |H|+2j$ by counting all joins and splits.
On vectors constant on the $r$ orbits, the map
$z\mapsto(z_i+z_{iT}-z_{iV})_i$ is injective by (5).
The [circulation calculation](mark-counts-in-coset-cycles-of-the-free-mother.md)
uses only $H$ invariance for inclusion of the image. It gives
$r\le s-c(V)+p$, since there are now $p$ connected components
on the cycles of $V$. Using (4) gives
$$
 |H|+2j\le |L|+|B|+|U|=c(V)-1\le |H|+j+p-1.
$$
This proves (8). In particular for transitive $T,V$ the
factorization of $H$ is shortest, and $H$ invariance suffices
for all three identifications. In the pinned construction the
additional $k$ components are exactly the fresh names.

[Checks](verify_seven_site_lifts.py) compare the first returns,
the two presentations, the pin operation and (8).
