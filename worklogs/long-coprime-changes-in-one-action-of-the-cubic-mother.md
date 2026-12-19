# Long coprime changes in one action of the cubic mother

In the cubic mother $\Lambda=S_3*_{C_2}S_3$ prescribe the image of $P=\langle r,s\rangle$ as in the [six-block extension theorem](universal-extensions-of-one-symmetric-action-in-the-cubic-mother.md). Use the same transports, allowing the coefficient $Z$ to have cycles of lengths **one through five** besides one seven-cycle. Keep $Y$ an even involution, $Z$ odd, $\langle Y,Z\rangle=\mathfrak S_q$ and the three-cycle-count equality. The seven-cycle ensures $Z^4\ne1$ in the common image proof. No other short-cycle restriction is needed for that proof or for distinguishing kernels.

**Theorem.** For each $m\ge2$, one such prescribed action with $q=32m+10$ admits $2^m$ passing extensions indexed by binary strings of length $m$. They have distinct normal cores, the same image of order $96(q!/2)^6$ and a common fixed set for their matching involutions. For any two strings, write $d$ for their Hamming distance and $r_1,\ldots,r_b$ for the lengths of the maximal runs of differing positions. The nontrivial cycles of the product of their matching involutions have lengths
$$
                12r_j+1,\ 12r_j+1\qquad (1\le j\le b).
$$
In the [comparison notation](three-moved-letters-in-the-cubic-matching-comparison.md) one has
$$
                       e=b,\qquad t=10d-b,\qquad g=10d-2b.        \tag{1}
$$
In particular the change for complementary strings has order $12m+1$, one alternating circuit and defect $10m-2$. Taking $m$ divisible by every integer up to $L$ makes every prime divisor of the order greater than $L$.

There is also an exponential subfamily satisfying the long cycle, prime and large $t$ conditions **on every distinct pair**. The cycle profile of $Z$ here is broader than in the definition of $E_q$. The construction proves a finite positive lower rate for the displayed families.

## A switch on arbitrary permutations

Use function composition, rightmost first. First work in the pure square
$$
              K^2=yKz,\qquad \langle x_i\mid x_i x_{Ki}=x_{zi}\rangle=1.
$$
Suppose $S\cap KS=\varnothing$ and $z$ fixes $KS$ pointwise. For **any** permutation $R$ supported on $S$, put
$$
         u=K R K^{-1},\qquad K'=K u,\qquad z'=z R .
$$
Then $(K')^2=y K'z'$. Indeed $u K=K R$, $u$ commutes with both $z$ and $R$, and $K u K u=K^2 R u$. On $KS$ the group rows just kill all $x_j$ for $j\in K^2S$, in a different order. Outside $S\cup KS$ the rows agree. The entire group is unchanged. After cancelling each row at $Ki$ for $i\in S$, the letter $x_{Ki}$ occurs only in row $i$, so we can eliminate all the changed rows. See the [free product formula](rigidity-of-commuting-switches-on-one-return-cycle.md#the-exact-remaining-choices). The same $R$ works for different $K$, even when $KS$ varies.

## The sixteen names

On one block the following are image lists starting at zero.
$$
\begin{array}{c|rrrrrrrrrrrrrrrr}
 &0&1&2&3&4&5&6&7&8&9&10&11&12&13&14&15\\ \hline
 y&2&5&0&6&1&4&14&3&10&13&8&15&9&12&7&11\\
 z&1&4&7&3&0&15&6&2&9&12&5&11&8&13&14&10\\
 K_0&0&2&5&4&1&6&15&3&10&13&12&9&14&7&8&11\\
 K_1&2&5&4&1&6&14&0&3&8&10&13&12&9&7&15&11
\end{array}
$$
Direct multiplication gives both squares. Use $S=\{5,7\}$. Write $\ell=K^{-1}15=K5$ and $a=K3$, so $(\ell,a)$ is $(6,4)$ or $(14,1)$. Then $KS=\{\ell,3\}$ is fixed by $z$.

Here are cancellations in the full group. The rows at $3,6,11,13,14$ kill all five letters at their $K$ images.

* For $K_0$ this kills $4,15,9,7,8$. Rows $4,0$ give $x_0=x_1=x_0^2$, hence both vanish. Rows $1,2$ kill $2,5$. Now rows $8,10,9,12,15$ kill $10,12,13,14,11$, in that order.
* For $K_1$ the initial five are $1,0,12,7,15$. Rows $0,2,1,4$ kill $2,4,5,6$. Rows $12,8$ give $x_8=x_9=x_8^2$. Now rows $9,10,15$ kill $10,13,11$.

In both cases $2,15$ vanish before using either row in $S$. Rows $5,7$ then finish the elimination, killing $\ell,3$. This proves the group hypothesis of the switch.

Take $m$ numbered blocks. Use the bit in each block to select its $K$. For each $i<m$ interchange $5_i$ and $7_{i+1}$ in $R$. This interchanges $\ell_i$ and $3_{i+1}$ in $u$. In particular $K'$ agrees with $K$ at 0, so the strings give distinct extensions. Write $z'=z R$. Before the switches in each block $y,z,y^{-1}z$ have respectively $6,9,3$ cycles and $\langle y,z\rangle$ is transitive. Each switch joins two different components at that stage and merges two cycles in both $z$ and $y^{-1}z$. Consequently
$$
 c(y)+c(z')+c(y^{-1}z')=16m+2
$$
and $\langle y,z'\rangle$ is transitive. In $z$ the port 5 lies in a three-cycle and 7 in a separate two-cycle. Each joined cycle has length five.

## Reading a run

For two unswitched solutions $K,L$ put $h=K^{-1}L$. In a differing block $h$ is the cycle
$$
            (0\,1\,2\,3\,4\,5\,12\,11\,10\,9\,8\,14\,6)
$$
or its inverse. For the switched comparison write $v=L R L^{-1}$. Then
$$
                 (K')^{-1}L'=u h v=u(h v h^{-1})h.
$$
At the join after $i$ the multiplier before $h$ contributes
$$
            (\ell_i\,3_{i+1})(\ell_i\,h(3_{i+1})),
$$
since $h L^{-1}15=K^{-1}15$. Different joins have disjoint multiplier supports. If the next bit agrees this is the identity. Otherwise it fixes $3_{i+1}$ in the new comparison, inserting the cycle of that block with 3 removed just before $\ell_i$ in its old cycle. When $\ell_i$ was fixed, it replaces the removed 3. This gives one cycle of length $13+12(r-1)$ for a run of length $r$, including a run that starts after an agreeing bit.

## Matching extension and comparison counts

Apply the [two-bank formula](regular-block-quotients-and-the-two-bank-matching.md#the-universal-two-bank-exception) to these pure squares. The names are $U_j,V_j$. Let $Y$ exchange identical names between banks, let $Z$ act by $(z')^{-1}$ on $U$ and $y$ on $V$, and match $U_j$ to $V_{K' j}$ by $B$. Then $BYB=ZBZ^{-1}$, and the full signed presentation is the one just killed. For a second matching $C$ the product $H=BC$ acts as $(K')^{-1}L'$ on $U$ and as $K'(L')^{-1}$ on $V$. Thus each run contributes two cycles of the stated length. Put $D=\operatorname{supp} H$.

* On $U$ take the twelve positions other than $3,7,13,15$ in every differing block. At each run start also take 3 if this is the very first block, and otherwise take $\ell$ of the preceding agreeing block. The latter extra name and 3 are fixed by $z'$. Count exits from this set under $z'$ (the inverse has the same exit count). Position 2 exits to 7 in each differing block. Position 5 exits just at the end of a run, to 2 in the next agreeing block or to 15 in the final block. This gives $d+b$ exits.
* On $V$ take the $K'$ images of the preceding set. These are the twelve positions other than $3,7,11,15$ in every differing block and one extra per run. The extra is $a$ of the following agreeing block, or 15 of the last block if the run reaches the end. Under $y$ position 14 exits to 7 once per differing block. Each extra also exits, giving another $d+b$.

For either bank, the support of each run cycle meets its own $Z$ image and is disjoint from the $Z$ images of all other run cycles. This follows from the same lists. In particular a one-block gap on $U$ can receive an exit at 2 and supply the extra at 6 or 14, which are different. The joint orbits of $H,ZHZ^{-1}$ on the moved union therefore number $o=2b$. Now $|D|/2=12d+b$, so $t=|D|/2-|D\setminus ZD|=10d-b$ and $g=t-3e+o=10d-2b$.

## Forcing the full symmetric coefficient action

Here is an insertion at any pair $i,j$ common to all the matchings, in different banks. Add three names $x,y_*,f$. Extend every matching by $(x\,y_*)$ and both $Y,Z$ by $(y_*\,f)$. Multiply the extended $Z$ on the right by $(i\,x)(j\,y_*)$. This factor commutes with the extended matchings. The matching equation persists, as it holds on the three fresh names before multiplication.

Write $s_i$ for the signed letter at $i$, so the old row reads $s_i s_{Zj}=s_{Zi}$. The new rows are $s_i=s_x$ and $s_x s_{Zj}=s_{Zi}$ with the old $Z$ on the right sides of the subscripts. Eliminating $s_x$ recovers exactly the old group. The $Z$ cycles through $i,j$ gain one and two names respectively. The auxiliary $YZ$ before joining fixes all three new names. Both $Z$ and $YZ$ undergo two merges, so the coefficient cycle equality persists. The action stays transitive. We may further insert any number of fresh names immediately after $f$ in $Z$, fixing them by every matching and $Y$. This just prolongs cycles of $Z,YZ$ and changes no signed relation. Every insertion changes $Z$ only at sites fixed by $H$, preserving all the comparison counts.

Use these two disjoint insertions.

1. In the first block take $i=V_3,j=U_7$, with three extra names after $f$. The old $Z$ cycles of lengths four and two become five and seven.
2. In the second block take $i=V_7,j=U_{13}$, with one extra name after $f$. The old four-cycle and singleton become a five-cycle and a four-cycle.

The table and the switch show that both pairs are common. There are now $32m+10$ names. The number of pairs of $Y$ is $16m+2$. The cycle count of $Z$ remains $14m+1$, so $Z$ is odd.

A power of $Z$ isolates the seven-cycle $A=(0\,1\,2\,3\,4\,5\,6)$ in local numbering, starting at the first $f$ and continuing through the three extra names and $y_*$. Here $Y$ exchanges $0,4$, fixes $1,2,3$ and takes $5,6$ to two outside names $7,8$. Let $F=YAY$. Direct multiplication gives $(A^3 F)^2=(0\,8\,7)$. Its translates by $A$ connect all seven marked names. The component containing them in the graph of all conjugates of this triple is invariant under $Z$ and $Y$, since $Z$ preserves the seven names and $Y$ fixes 1. Transitivity makes this component the entire set. Connected triples generate the alternating group, and $Z$ is odd. This proves symmetric generation. The [six-block proof](universal-extensions-of-one-symmetric-action-in-the-cubic-mother.md) now gives the stated image, subgroup and normal core conclusions.

## Many simultaneous comparisons

Fix any forbidden finite prime set, cycle cutoff $L$ and constant $M>0$. Choose a positive integer $a$ divisible by the forbidden primes and so large that
$$
           12a+1>L,\qquad \frac{M}{(1+\log(32a))^2}<\frac{9}{148}.
$$
Put $m=an$ and repeat each bit of a length-$n$ string $a$ times. Use a binary code of minimum distance at least $n/4$ with $\exp(\Omega(n))$ strings. For example, greedily deleting balls of radius $\lfloor n/4\rfloor$ removes at most $(4/3)^n3^{n/4}<2^n$ strings per step, by weighting binomial coefficients by $(1/3)^i$. On every distinct pair the run lengths are divisible by $a$, the Hamming distance is at least $m/4$ and $e=b\le n$. Hence $t\ge9m/4$ and for $m\ge2$
$$
                   t>\frac{M q}{(1+\log(q/e))^2}.
$$
All changed cycles exceed $L$ and their orders avoid every forbidden prime. The cost in the exponential rate depends on $a$.

## Arbitrary switches on these ports

There is a precise limit to varying $R$ alone. Allow all permutations of the $2m$ ports in place of the adjacent switches. Each port originally occurs in a separate cycle of $z$ and also in a separate cycle of $y^{-1}z$. Thus multiplication by $R$ decreases each of their cycle counts by $|R|=2m-c_{\rm ports}(R)$. Equality of the coefficient sum with $16m+2$ is equivalent to $|R|=m-1$. Transitivity is equivalent to connectivity of the bipartite incidence graph of blocks and port cycles of $R$, with one edge per port. Indeed the old components remain connected because each old $z$ cycle is contained in a new one.

Under these two conditions the graph has $2m+1$ vertices and $2m$ edges, hence is a tree. Its port-cycle vertices have their given cyclic orders. Each block vertex has two edges, distinguished by 5 and 7, and a bit. Rooting the tree and writing its ordered traversal and these bounded labels recovers all data up to permuting the blocks. The inventory of these inputs up to relabelling is therefore at most exponential, including arbitrary choices of the two marker positions. A larger contribution would require choices beyond these two ports and the binary table.

[Exact checks of the square, word groups, six-block action, marker and comparison formulas](verify_long_coprime_changes.py)
