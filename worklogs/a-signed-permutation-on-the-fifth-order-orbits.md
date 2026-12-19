# A signed permutation on the fifth-order orbits

Work in the [four-list action of the flag mother](four-active-sites-per-copy-in-the-flag-mother.md#a-twisted-cube-with-two-common-prefixes). The [nine-site construction](a-nine-sheet-cube-and-square-lift-in-the-ternary-action.md) already gave the cube equation, at cost $54m$ in place of $30m$. Here we treat **all** its solutions with $t^5=1$. Products act rightmost first.

For given coefficients $y,z$ the choices are exactly
$$
      p^2=z^{-1}y,\qquad A=zp,\qquad A^5=1,\qquad t=A^2.        \tag{1}
$$
Indeed $p=z^{-1}t^{-2}$ gives $y=t^3p$ and $t^3=t^{-2}$. Thus one pairs equal-length cycles of $z^{-1}y$, choosing their interleaving, and takes the unique internal square root on each unpaired odd cycle. This counts ordinary solutions subject to the order test. We give a restriction on the pairings required by the **integral** stabilizer test, plus an exact noncommutative test.

## A restriction on the incidences

Index rows by the $v$ cycles of $A$, which are the $t$-orbits. Index columns by the cycles of $p$. Record how often each row visits each column. Write $C$ for this matrix modulo two. On the even columns only, instead sum with alternating signs on successive sites around the column, over the integers. Write $D$ for that $v\times e$ matrix. There are $e$ even columns and $q$ odd columns.

**Necessary conditions for a trivial filled stabilizer.**

* $C$ has **exactly $e+q$ distinct rows**, linearly independent over $\mathbb F_2$.
* The nonzero rows of $D$ fall into exactly $e$ classes up to sign. Representatives form an integral basis of $\mathbb Z^e$. Each class contains equally many copies of each sign. The $C$ rows are identical throughout each such class.
* A fixed point of $A$ lies in an odd column and its $C$ row occurs just once. In particular the fixed points use different odd columns.
* With $f$ fixed points of $A$, we have $2e+q\le v=(m+4f)/5$.

These tests make no assumptions on the common prefixes or transitivity. For instance in the fixed-point-free case the cycles of $z^{-1}y$ have average length at least five. Indeed there are $2e+q$ of them. If there are exactly $m/5$ such cycles then every nonzero row of $D$ has just one opposite partner, and every zero row is distinguished by the odd columns.

## Exact group on the two orbit systems

Use labelled permutations with labels multiplied in traversal order. Use capital letters with hats for labelled lifts. Let $\widehat P$ lift $p$ with labels $b_i$, and put
$$
       \widehat A=z\widehat P,\qquad \widehat B=y\widehat P^{-1}.
$$
They both cover $A$ and have respective outgoing labels $b_i,b_{p^{-1} i}^{-1}$. For a labelled cube root they are $\widehat t^{-2},\widehat t^3$. Equivalently, $\widehat H=\widehat A\widehat B^{-1}$ is diagonal, commutes with $\widehat A$ and satisfies $\widehat H^2=\widehat A^5$. Indeed these equations give back $\widehat t=\widehat A^2\widehat H^{-1}$ with the required powers.

Write $u_i$ for the label of $\widehat H$ at $i$. The complete stabilizer presentation on $b,u$ is
$$
 u_i=b_i b_{p^{-1}i},\qquad
 u_i b_i=b_i u_{Ai},\qquad
 u_i^2=b_i b_{Ai}b_{A^2i}b_{A^3i}b_{A^4i}.                  \tag{2}
$$
In fact $\widehat H$ has label $b_{p^{-1} i} b_i$ at $Ai$, giving the first equality by commutation. The other two express commutation and the fifth-power identity. This is an equivalence in every label group and the substitutions are inverse. The fifth-power identity need only be used once per orbit, and the last commutation along each orbit follows by going around the orbit (at a singleton retain the commutation unless independently proved).

## The integral calculation

Write $E$ for the site-by-orbit membership matrix of $A$, $W$ for the diagonal matrix with entries five divided by the corresponding orbit size, and $(R b)_i=b_i+b_{p^{-1}i}$. In the abelianization $u$ is constant on each orbit. After this identification (2) has integral presentation matrix
$$
          N=\begin{pmatrix}R&-E\\-W E^t&2I\end{pmatrix}.       \tag{3}
$$
On any pass $N$ is unimodular. Assume this throughout. Let $X$ be the bottom right block of $N^{-1}$. For an arbitrary source $h$ on the orbits, solve
$$
          R b=E u,\qquad 2u-W E^t b=h,\qquad u=Xh .
$$

Since $R$ is identity plus a permutation, $\|Rb\|^2=2 b^t R b$. As $E^t E=5W^{-1}$, this gives
$$
 u^t W^{-1} h=2u^t W^{-1}u-b^t E u
              =-\tfrac12 u^t W^{-1} u .
$$
Consequently
$$
                M=I+X,\qquad M^t W^{-1} M=W^{-1}.             \tag{4}
$$
This integer isometry is a signed permutation. It permutes the shortest coordinate vectors up to signs, then those on their orthogonal complement. At a singleton the second equation for the source gives $2u_i=h_i\bmod 5$, so the corresponding row of $M$ is exactly minus the coordinate row.

Call a cycle of $M$ positive if its signs multiply to $+1$ and negative otherwise. An integer vector fixed by $M$ is a combination of disjoint signed indicators, one per positive cycle, with entries $\pm1$ throughout that cycle. The fixed lattice is precisely
$$
                     \ker_{\mathbb Z} X=W D\mathbb Z^e .       \tag{5}
$$
Indeed $u=0$ gives $b$ alternating on even $p$-cycles and zero on the odd ones. The possible sources $-WE^t b$ are exactly the right side, and their coefficients are unique by invertibility. Thus there are $e$ positive cycles. None contains a singleton of $A$, so $WD=D$. Comparing the two integral bases of (5) gives the asserted row description for $D$. Its column sums vanish, forcing the signs within each positive cycle to balance.

Repeat (5) modulo two. Now $b$ is constant on each cycle of $p$, including the odd ones. Since $W=I\bmod 2$,
$$
               \ker_{\mathbb F_2} X=C\mathbb F_2^{e+q}.
$$
Again the columns are independent by invertibility. A basis of this kernel consists of the ordinary indicators of **all** cycles of $M$, proving the assertions for $C$. In particular there are exactly $q$ negative cycles and the partition into cycles is read just by grouping identical rows of $C$. Every singleton of $A$ has its own negative cycle, and its row of $D$ is zero. This proves the fixed-point assertion. Positive cycles have length at least two by the sign balance, giving $2e+q\le v$.

## What remains to be imposed on the pairings

For fixed $y,z$, only the even columns are unknown pairings. The odd columns that remain unpaired are determined by their support in the given $z^{-1}y$. Supplying the set to be paired costs at most $2^m$. If $e$ is small, the paired columns can be specified with at most $m^{2e}$ choices of partners and offsets. Thus when $e=O(m/\log m)$ the whole fifth-order sector contributes at most exponentially many choices, including the prefix coefficients for a fixed full order. For larger $e$ the repeated rows are simultaneous constraints on all pairings. Their necessity alone does not imply normal generation in (2).

The inequality can be sharp on an actual noncommuting pass with an even column. Take the following image lists from zero.
$$
     A=[1,3,4,2,0,6,8,9,7,5],\qquad p=[5,4,3,6,2,9,8,0,7,1].
$$
Use $z=Ap^{-1}, y=Ap$. Then $c(y)=c(z)=5$, $p$ is a ten-cycle and $\langle z,p^2\rangle$ is transitive, so the two coefficients admit a common full cycle. There are two five-cycles in $A$, with opposite signed counts $1,-1$ in the unique column up to a common sign. The verifier checks triviality by simplifying the full three returns in the mother action.

[Check of the substitutions, matrices and orbit counts](verify_fifth_order_orbits.py)
