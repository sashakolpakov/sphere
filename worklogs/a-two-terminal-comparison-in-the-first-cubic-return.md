# A two-terminal comparison in the first cubic return

In the [two-equation presentation](the-exact-quotient-by-the-first-copy-transport.md) write $D=rs$, $Y=A\ell$, $p=\ell^{-1}I=Y^{-1}J^{-1}A$. Denote the label on an $A$-arrow by the lower-case name of its starting site and denote the label on $V$ at $i$ by $v_i$. A nonshortened row has the form $a_i a_{iY}=v_{ip}$. On an invariant auxiliary bank with $r=s=1$, $U$ is numerically trivial. The first full equation forces it to be trivial with labels, so $C=A$ and $V=A^2$ there. An auxiliary target $j$ therefore gives the product $a_j a_{jA}$. We use right actions.

Given old terminals $a,b$, this construction enforces equality of their labels and has two outputs with one auxiliary label left visible. It uses five auxiliary sites and transposes the two ports in the first return.

## The five sites and their two outputs

On five new sites $x,y,z,t,u$ use $A=(x\,y\,z)$, fixing $t,u$. On the seven indicated sites prescribe
$$
           Y=(a\,x\,t)(b\,y\,u),\qquad J=(y\,x\,u)(t\,a).
$$
In particular $Y$ fixes $z$. The passive targets $x,y,z,t,u$ have row sources $z,b,t,x,u$ respectively. Reading the products gives
$$
           z^2=xy,\qquad by=yz,\qquad ta=zx,\qquad xt=t^2,
           \qquad ub=u^2.
$$
The last two give $t=x,\ u=b$. Then $a=x^{-1}zx$ and $b=yzy^{-1}=x^{-1}zx$, since $xy=z^2$. Conversely $a=b$, $x$ free, $t=x,\ u=a,\ z=xax^{-1},\ y=a^2x^{-1}$ recover all five equations. The remaining two row sources are $a,y$, with targets $aA,bA$. Hence
$$
           v_{aA}=a x,\qquad v_{bA}=a^2 x^{-1}a .
$$
Eliminating $x$ gives $v_{bA}=a^2v_{aA}^{-1}a^2$. Defining $F_i=a_i^{-1}v_{iA}a_i^{-1}$, the exact boundary relations are $a=b$ and $F_b=F_a^{-1}$. These give the factors of the [additive dual cube calculation](the-dual-cube-equations-for-the-first-transport.md) after reduction modulo three. If both involved $A$ labels and $V$ labels vanish, every auxiliary label vanishes as well. The shortened row must be placed outside these seven sources.

## All simultaneous prefix conditions

Choose disjoint ordered pairs of old sites, and apply the gadget at each pair. Let $\tau$ be the product of the endpoint transpositions, and give the unpaired old sites a permutation $\nu$ of order dividing three for their $Y$-action. Extend $J$ to fix those sites. Write $A_0$ for the old first transport and put
$$
       K=A_0^{-1}\nu,\qquad L_0=K\tau,\qquad Z_0=D^{-1}L_0 .
$$
First return of $\ell$ to the old sites is $L_0$. In fact its two strings at a pair are
$$
   aA_0\longrightarrow x\longrightarrow z\longrightarrow u\longrightarrow b,
   \qquad
   bA_0\longrightarrow y\longrightarrow t\longrightarrow a .
$$
For $Z=D^{-1}\ell$ the same strings start at $aA_0D,bA_0D$, and first return is $Z_0$. Thus $\ell$ is full exactly when $L_0$ is full. Shortening the strings subtracts the same number from both transposition lengths in the comparison $D\le\ell$, showing this is equivalent to $D\le L_0$.

In this full-clock case the two other conditions are exactly
$$
                     \tau\le Z_0,\qquad \tau\le L_0 .
$$
For $J\le Z$, the small transposition $(t\,a)$ joins consecutive sites. The triangle $y,x,u$ requires $a,b$ in a common $Z_0$-cycle. It occupies a single end just before $a$ and two ordered ends just before $b$. Shrinking these short intervals gives the chord between $a,b$. The three ends have the triangle's cyclic order along the common cycle. Different triangles are compatible precisely when the projected pair chords do not cross.

The conjugate $I=A^{-1}J^{-1}A$ has triangle $(z\,u\,y)$ and transposition $(t, aA_0)$. On the $\ell$ clock its triangle again shrinks to an $a,b$ chord. The transposition is a parallel copy on the side from $a$ to $b$. To see this, $t$ immediately follows $y$ before $a$, and $aA_0$ immediately precedes the string $x,z,u,b$. There are no other chord ends between $y$ and $t$, or between $aA_0$ and $z$ (the intervening $x$ is not an $I$-end). Even when $aA_0$ is itself another terminal, that terminal's triangle ends come before it, so the two neighbor comparisons are unchanged. Thus inserting the transpositions creates no additional interleaving. Each orientation of every pair gives the same two prefix tests.

Equivalently the entire unshortened clock and prefix test in this gadget is
$$
 \begin{gathered}
       D\le K,\qquad L_0=K\tau\ \text{full},\\
       \tau\ \text{merges }|\tau|\text{ cycles both on }K
                         \text{ and on }D^{-1}K .
 \end{gathered}
$$
Indeed $\tau\le L_0$ gives $c(K)=1+|\tau|$. Then $\tau\le Z_0$ gives $c(D^{-1}K)=c(Z_0)+|\tau|$, and $D\le L_0$ says $c(Z_0)=1+|D|$. The converse reverses these counts. Since $c(A_0)=c(A_0D)$ in the involutive specialization, the split $D\le K$ gives $|D|\le 2|\nu|$. In particular with $13n$ old sites of the thirteen-residue family and $\nu$ cubic on the $13n-2|\tau|$ unpaired ones, $12n\le 2|\nu|\le 4(13n-2|\tau|)/3$, or $|\tau|\le2n$. Orienting more pairs cannot change this bound.

If comparisons were available at all pairs of $T=XsX$, their $A$-equalities would make $BXB^{-1}=s$ hold with labels. The clock count shows why this particular gadget cannot accomplish that across the full thirteen-residue stock. Its five passive labels and both boundary equations are available at admissible partial comparisons. The second full return and the remaining group equations are additional tests.

## A comparison that preserves both ports

There is a different gadget on eight passive sites $c,d,e,f,g,h,j,k$. Its exact boundary relation is conjugacy. Its outputs determine the conjugator. Take
$$
 A=(c\,d\,e)(f\,g\,h),\qquad Y=(a\,c\,e)(b\,f\,k)(d\,j\,g),
 \qquad J=(e\,h)(f\,j\,g\,k).
$$
Here $I=(c\,f)(g\,k\,h\,j)$ acts only on passive sites. The rows at targets $c,d,e,f,g,h,j,k$, in that order, read
$$
  h^2=cd,\quad ea=de,\quad jg=ec,\quad ac=fg,\quad
  gd=gh,\quad bf=hf,\quad dj=j^2,\quad kb=k^2 .
$$
They give $d=h=j=k=b$ and then $c=b$, $b=eae^{-1}$, $g=b^{-1}eb$ and $f=ae^{-1}b=a^2e^{-1}$. Equivalently $b=f^{-1}af$ with $f$ free. Every eliminated letter is recovered by the displayed substitutions. The sources $c,f$ give the outputs
$$
              v_{aA}=ce=f^{-1}a^3,\qquad v_{bA}=fk=af .
$$
Thus the exact two boundary relations after eliminating $f$ are
$$
        b=v_{bA}^{-1}a v_{bA},\qquad v_{bA}v_{aA}=a^4 .
$$
In particular killing either input kills its mate, and killing the outputs as well removes all eight auxiliary labels.

The two clock strings are
$$
        aA_0\longrightarrow c\longrightarrow a,\qquad
        bA_0\longrightarrow f,h,d,e,j,g,k\longrightarrow b .
$$
For $Z=D^{-1}\ell$ just change the initial sites to $aA_0D,bA_0D$. Both ports return to themselves relative to $A_0^{-1}$. For disjoint pairs and a cubic $\nu$ on unpaired terminals, the old first return is $K=A_0^{-1}\nu$. One still needs this to be full with $D\le K$. The $J$-cycles are inside the second string and are noncrossing in its printed order. The $I$ four-cycle has its order there also, and the across-string pair $(c,f)$ uses the first point of each string. Hence the other condition for simultaneous use is precisely that the terminal pair chords be noncrossing on $K$. In contrast to the five-site gadget, this one imposes no pair chord on $D^{-1}K$.

## Retaining two existing cubic orbits

The last gadget can also compare the products round two cubic orbits without changing their old first return. Write $i$ for the index on the $a$ side, and use $p$ for its desired cubic successor in the following formulas only. On the $b$ side use $p^{-1}$. Replace the $a$-containing $Y$-triples by $(a_i\,c_{p i}\,e_i)$; keep the $b$-containing triples and $J$ as printed. The short string from $a_iA_0$ now ends at $a_{p i}$ and the long string from $b_iA_0$ at $b_{p^{-1}i}$.

The rows still give $c_i=d_i=h_i=j_i=k_i=b_i$. The old $e_i$ row now reads $e_i a_i=b_{p i}e_{p i}$. The remaining two rows give $g_i=b_i^{-1}e_i b_i$ and $f_i=a_i b_{p i} b_i^{-1} e_i^{-1}b_i$. Consequently the boundary conditions can be written
$$
 e_i a_i=b_{p i}e_{p i},\qquad
 v_{a_iA}=b_{p i}e_i,\qquad
 v_{b_iA}=a_i b_{p i} b_i^{-1} e_i^{-1} b_i^2 .
$$
The first equations compare the ordered products around each $p$-orbit up to conjugacy, with the $b$ labels taken in $p$-order starting one site later. If $b_i=v_{b_i A}=1$ on a three-cycle then $e_i=a_i$, $a_{p i}=a_i^2$ and $a_i^7=1$. Either a square or a cube relation on one such $a_i$ makes that whole triple trivial.

Here are the placement tests for several such pairs of genuine triples. In the old $Z$ first return, the three $b$ sites of each group must give a noncrossing block in $p^{-1}$ order, jointly with the other $b$ blocks. On the old $\ell$ first return, all six sites of each group must form a noncrossing block, and within it the cyclic order must be
$$
       b_i,\ a_i,\ b_{p^{-1}i},\ a_{p^{-1}i},\
                        b_{p^{-2}i},\ a_{p^{-2}i}.
$$
To verify this, the string before $a_i$ contains $c_i$ and the string before $b_i$ contains
$$
       f_{p i},\ h_{p i},\ d_{p i},\ e_i,\ j_i,\ g_i,\ k_i .
$$
At $J$ the pair from $e_i$ to $h_i$ and the four-cycle from the group $j_i,g_i,k_i$ to $f_i$ give parallel nested arcs from the later side of $b_i$ to the earlier side of $b_{p^{-1}i}$. Since they share this cyclic order, they are noncrossing exactly under the stated $Z$ test. At $I$ the four-cycle on $h_i,j_i,g_i,k_i$ requires the same positive successor on the three $b$ sites. Its return from the later side of $b_i$ to $h_i$ before $b_{p^{-1}i}$ bounds the boundary interval containing $f_i$. The other end of the pair $(c_i,f_i)$ must lie in that interval, placing $a_i$ between the two $b$ sites as printed. Each such connected six-site diagram can coexist with others precisely when their endpoint blocks do not alternate. This gives both necessity and sufficiency for the added prefixes when the old clock conditions and the stated first returns hold.

There is a tempting modification that would restore individual conjugacy: add the action $c_i\mapsto c_{p i}$ to $J$. The $e_i$ row would then read $e_i a_i=b_i e_i$ again. However $J\le Z$ would put the $a$ triple in $p$ order in one $Z$-cycle. Every such cycle has the same order in $\ell$ since $D\le\ell$ implies $Z\le\ell$. The existing $I$ pairs and four-cycles require the reverse order on the three $a$ sites, as above. Therefore this modification cannot pass the prefix tests on a genuine triple.
