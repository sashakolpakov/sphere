# A twisted cube from two involutions in the flag mother

Compose rightmost first. On $n$ numbered sites let $t$ be the numerical successor.
Write $D\le F$ for a prefix in transposition length, so
$|D|+|D^{-1}F|=|F|$, with $|F|=n-c(F)$.
Fix
$$
                         D\le F\le t,\qquad Z\le t.
$$
Choose **one** permutation $W$. Define $X=D^{-1}W^2$ and require
$$
                         WX=FXZ.                                  \tag{1}
$$
The entire remaining group test is
$$
             \langle x_i\mid x_i x_{Wi}x_{Xi}=x_{Zi}x_{WZi}
                                      \quad(0\le i<n)\rangle=1.    \tag{2}
$$
Let $B_n$ count the passing quadruples $(D,F,Z,W)$, including all the coefficient choices. Let $b_n$ be the largest count at fixed coefficients. Then
$$
          b_n\le B_n\le384n S_{64n},\qquad
          S_N\le C^N \max_{360N\le n<420N} b_n .                    \tag{3}
$$
There are at most $4^{3n}$ choices of the three prefixes. In particular unbounded log count per site in any subfamily transfers to unmarked spheres. One can choose just $D,Z,W$ and test $D\le WXZ^{-1}X^{-1}\le t$.

* At $D=1$ this gives $W^3=F W^2 Z$, with $X=W^2$ in (2).
* At $D=F$ it gives **exactly** the [universal twisted square](universality-of-the-pure-twisted-square-in-the-flag-mother.md). Indeed $WX=W^2 Z$ gives $X=WZ$ and $W^2=FWZ$. Cancel the common final letter in (2). This proves the second inequality involving $S_N$ in (3).
* For general $D$ one can read both equations at once. Give the arrow out of $i$ under $W$ the group label $x_i$, and $D,F,Z$ the label 1. Multiply labels in path order. The equality of the targets in (1) is the numerical equation and equality of the two label products is precisely (2).

## The two involutions

Use the [wheel calculation](double-quadrangulations-and-the-two-wheel-pairing-systems.md#a-wheel-with-separated-hub-partners) on $k$ sites with numerical successor $c$. We use the wheel with repeated incidences allowed. The permutations $\sigma,\tau$ on these sites will both be involutions, and $\tau$ will be fixed-point-free. Put
$$
                 B=c^{-1}\tau c,\qquad
                 q=\sigma\tau\sigma,\qquad p=B\sigma B.
$$
The two required prefixes in the wheel calculation are exactly $q,cpc^{-1}$. Thus it suffices and is necessary that $p,q$ each be noncrossing in $c$. They need not be noncrossing together.

For clarity, in the [free subgroup coordinates of the flag mother](native-sphere-tables-from-three-set-partitions.md) use four sites $L_j,M_j,U_j,V_j$ per index. The three permutations are

1. the full cycle on $L$ in $c$ order and all triples $(V_j,M_j,U_j)$,
2. the full cycle on $M$ in $c$ order and all triples $(L_j,V_{cj},U_j)$,
3. the matching $(L_j,U_{\sigma j})(M_j,V_{\tau j})$ over all $j$.

The first pair is connected. Its two cycle counts are $k+1$ each and its difference consists of $2k$ transpositions. Each pair involving the matching is connected by the long cycle and its matching neighbours. The product counts with the matching are $c(q)+c(q^{-1}c)$ and $c(p)+c(p^{-1}c)$ respectively. Thus these are the three connected permutation tests, including fixed sites of $\sigma$.

Pin the letters for the two long cycles to 1. Eliminating a matching letter equates the two products on its ends. With letters $a,b$ on the first and second families of triples this gives
$$
            a_j=b_{\sigma j}b_j^{-1},\qquad
            b_j=a_{cj}^{-1}a_{\tau cj}.                            \tag{4}
$$
Consequently $a_{\sigma j}=a_j^{-1}$ with $a=1$ on fixed sites. Once the second equation defines all $b$, just one first equation per pair of $\sigma$ suffices.

## How collisions produce the extra letter

The following construction allows other patterns too. On $4m$ cyclic sites choose $2m$ sites $U$ and write $V$ for their complement. Require a noncrossing perfect matching $q$ exchanging $U,V$, with $cU$ a union of its pairs. Write $I=U\cap cU$ and $J=U\setminus I$, each of size $m$. Choose **any** bijection $\pi:I\to J$. Let $\sigma$ match by $\pi$, fixing $V$, and put $\tau=\sigma q\sigma$. This realizes the prescribed $q$.

For $j\in U$ set $h(j)$ equal to the member of $U$ in the $q$-pair containing $cj$. Its image is $I$, each value occurring twice. Since $\sigma$ exchanges $I,J$ and fixes $V$, $\tau$ exchanges $cU,cV$. Hence $B$ exchanges $U,V$ and $p$ is supported on $V$. In both cases $cj\in U$ and $cj\in V$, (4) gives $b_j=a_{h(j)}^{-1}$. Thus the group has just the $m$ letters on $I$ and the $m$ rows
$$
                      a_{h(\pi i)} a_i=a_{h(i)}\qquad (i\in I).   \tag{5}
$$
The two functions $h\pi,h|_I$ have combined indegree two. Each can have collisions everywhere on its image. For this general construction check only that the transported matching $p$ on $V$ is noncrossing and that (5) presents the trivial group.

## Eight positions per index

Take $k=8n$, $m=2n$ and the cyclic order of the integers modulo $8n$. Subscripts are modulo $n$. Use
$$
      T_i=8i,\qquad R_i=8i-1,\qquad e_i=8i-5,\qquad f_i=8i-2 .
$$
Take $U$ to consist of these four lists. The other four are denoted by $e_i^-=8i-7,\ e_i^+=8i-6,\ f_i^-=8i-4,\ f_i^+=8i-3$. The matching $q$ has the pairs
$$
      (8i+1,T_{Zi}),\quad(e_i^+,e_i),\quad(f_i^-,R_i),\quad(f_i^+,f_i).
$$
The last three groups lie in the gaps between successive blocks of the first group, with the last pair nested in the third. The first group is noncrossing exactly for $Z\le t$. In general on alternating sites $l_i,r_i$ in index order, the matching $r_i\sim l_{H i}$ is noncrossing exactly when $H\le t$. Indeed its product with the successor acts on the two shores by $H$ and $H^{-1}t$.

Here $I$ consists of $T,R$ and $J$ of $e,f$. Take
$$
        \pi T_i=f_{Xi},\qquad \pi R_i=e_{Wi}.
$$
Directly $h(T_i)=T_{Zi},\ h(R_i)=T_i,\ h(e_i)=h(f_i)=R_i$. Both maps in (5) hit only half the sites, each twice. The $R$ rows eliminate $a_{T_i}=a_{R_{Wi}}a_{R_i}$. With $x_i=a_{R_i}^{-1}$ the $T$ rows are exactly (2).

The four parts of $B$ on $U$ are
$$
   BT_i=f^+_{XZi},\qquad BR_i=f^-_{Xi},\qquad
   Be_i=e^+_{Wi},\qquad Bf_i=e^-_{Wi}.
$$
Thus $p$ matches $f^+_{XZi}$ to $e^-_{WX i}$ and $e^+_{W^2 i}$ to $f^-_{Xi}$.
The $V$ order reads $e_i^-,e_i^+,f_i^-,f_i^+$ repeatedly. By the alternating-site calculation, $p$ is noncrossing exactly when the permutation
$$
          f_i\longmapsto e_{F i},\qquad e_i\longmapsto f_{D^{-1}i},
       \qquad F=WXZ^{-1}X^{-1},\quad D=W^2X^{-1},
$$
is a prefix of the alternating order on $e,f$. Its cycle count is $c(D^{-1}F)$ and its complement has $c(D)+c(F^{-1}t)$ cycles. The equality is precisely $D\le F\le t$. This proves the claimed transfer in both directions for this pattern.

## Forgetting the names

There are $4k$ sites in the three-permutation table and two tetrahedra per site. An unmarked output admits at most 48 readings by colours and shores. In each reading the first long cycle is distinguished by its length. Fixing $L_0$ fixes all labels by the first two permutations, since they are transitive together and fixed in advance. There are at most $k$ choices. Read $\sigma,\tau$ from the third permutation, then $X,W$ from $\sigma$ and $Z$ from $q$. These determine $D,F$. This proves $B_n\le48k S_{8k}$. In particular the auxiliary involutions and the bijection introduce no independent factorial into the count.

[Checks of the two involutions, prefixes, inverse and free words](verify_twisted_wheel_cube.py)


## Independent choices over one natural symmetric action

For every odd $m\ge3$ there are fixed $D\le F\le t,\ Z\le t$ on $9m+1$ sites, generating the full symmetric group, with at least $2^m$ different solutions of (1) and (2). All $2^m$ give distinct simultaneous conjugacy classes since the centralizer of the coefficients is trivial. Here $1<D<F$. We give the coupling explicitly, as the order of the two group factors at the coupling matters.

On sites $0,\ldots,5$ the following two solutions have the same coefficients $D=1,\ F=(0\,3\,4)(1\,2),\ Z=(0\,1)(2\,4\,5)$:
$$
       W_0=(0\,2\,5\,1)(3\,4),\qquad W_1=(0\,2\,1\,3)(4\,5).
$$
In both cases $X=W^2$ fixes 4 and $W^3=FW^2 Z$. Omit row 4 of (2) temporarily. For $W_0$, rows 1 and 3 kill $x_1,x_3$, row 0 gives $x_2x_5=1$ and row 2 kills $x_4$. For $W_1$, row 3 kills $x_2$, row 1 gives $x_1x_3=1$ and row 2 gives $x_4x_5=1$. Thus
$$
                              x_4 x_{W4}=1
$$
already without row 4. Restoring row 4 gives $x_4=x_5x_{W5}$. For $W_0$ this kills $x_5$, then $x_2=1$ and row 5 kills $x_0$. For $W_1$ it kills $x_4$, then $x_5=1$ and rows 5,1,0 finish.

Use $m$ copies, choosing the solutions independently. On $3m+1$ additional sites take the full cycle in order
$$
      a_1,b_1,c_1,\ldots,a_m,b_m,c_m,* .
$$
Use this cycle for both $W,F$ on these sites and the identity for $Z,D$. All its rows kill $x_{W^2 i}$. Initially take disjoint unions and use $X=W^2$. Write $4_j$ for site 4 in copy $j$. Put
$$
         h=\prod_j(a_j\,4_j),\qquad g=X h X^{-1}=\prod_j(c_j\,4_j).
$$
The last expression is independent of all choices. Replace the coefficients and the auxiliary permutation by
$$
                  D'=g,\quad F'=F g,\quad Z'=Z h,\quad X'=X h.
$$
Leave $W$ unchanged. Then $D'X'=W^2$ and $WX'=F'X'Z'$ since $gX=Xh$.

The full numerical order for the prefixes is the concatenation of the following lists followed by $*$:
$$
                     a_j,5_j,b_j,c_j,0_j,1_j,2_j,3_j,4_j .
$$
The long $F'$ cycle reads all lists restricted to $a_j,b_j,c_j,0_j,3_j,4_j$ and then $*$, and the other nonsingletons are $(1_j\,2_j)$. The $g$ pairs are noncrossing in the long cycle. In $Z'$ the nonsingletons per list are $(a_j\,5_j\,2_j\,4_j)$ and $(0_j\,1_j)$. This proves the two prefix tests.

Only rows $a_j,4_j$ have changed. The initial calculations still kill $x_{a_j},x_{b_j}$ and give $x_{4_j}x_{W4_j}=1$. Row $4_j$ now kills $x_{c_j}$, and row $a_j$ gives the omitted equality $x_{4_j}=x_{5_j}x_{W5_j}$. Thus the whole group is trivial for every choice.

For the coefficient group number the long $F'$ cycle starting at $a_1$ by $0,\ldots,6m$ temporarily. The rotation $H$ of just this cycle belongs to the group, by taking the $(6m+2)$-nd power of $F'$. The pairs of $g$ now have ends $6i+2,6i+5$ for $0\le i<m$. Hence
$$
              L=gH^6gH^{-6}=(2\,5)(1\,4).
$$
The supports of $L$ and $H^4 L H^{-4}$ meet just at 5. Squaring their product gives a 3-cycle on $2,5,8$. Rotating it gives all consecutive triples in the step-three order, which is full since $6m+1$ is prime to three. They generate the alternating group on the long cycle. Indeed successive adjacent triples extend this group one site at a time by conjugating the newest triple and taking inverses.

The coefficient group is transitive, since $Z'$ reaches all remaining sites from the long cycle by iteration. Any translate of that cycle's support intersects it in at least $3m+1$ sites. Thus its alternating group and its conjugates generate the alternating group on all names, adjoining any new point with two old ones by a 3-cycle. The permutation $g$ is odd, giving the full symmetric group.

This establishes exponential multiplicity over fixed symmetric coefficients. An unbounded logarithmic rate would require more than these two choices per six-site copy.
