# Reading the twisted-square error around its cycles

In the flag mother $\Gamma=A_4*_{C_3}S_3$, use **left** permutations, with the rightmost factor applied first. Fix $V=(0\,1\,\ldots\,n-1)$, $n\ge3$. Choose prefixes in transposition length
$$
                  Y\le K\le V,\qquad Z\le V .
$$
Now $D$ is an **arbitrary permutation**, without a numerical equation or another return test. Put
$$
     C=DK^{-1},\qquad M=DZD^{-2}Y,\qquad
     u_i=x_i x_{Yi}^{-1}x_{D^{-1}Yi}^{-1}.
$$
For a permutation $P$, let $W(P;w)$ mean one ordered product of $w_i$ around each cycle of $P$, set equal to 1. Form
$$
           G=\langle x_i\mid W(C;x),\ W(M;u)\rangle .           \tag{1}
$$
If $N_n$ counts the named quadruples $(Y,K,Z,D)$ with $G=1$, then
$$
                         S_{6n}\ \ge\ N_n/(48n).                \tag{2}
$$
In particular it suffices to find one prefix triple at each of a sequence of sizes admitting superexponentially many passing $D$. The construction contains the [universal twisted square](universality-of-the-pure-twisted-square-in-the-flag-mother.md), so this criterion is also necessary for superexponential growth. The extra freedom is simultaneous variation of the first cycle system through $K$ and the second through the error permutation $M$.

## The three-block Schreier action

Use the three banks $b_i,c_i,e_i$ in the [free colour kernel of the flag mother](a-twisted-square-in-the-three-block-mother-action.md). Put
$$
     L=D V D^{-1},\qquad L_1=D Z D^{-1},
$$
so $L_1\le L$. Use matchings $(1,T^{-1},U^{-1},p)$ with
$$
\begin{aligned}
 T&=(L_1)_b\prod_i(c_i\ e_i),&
 U&=L_e\prod_i(b_i\ c_i),\\
 p(b_i)&=c_{Yi},&p(c_i)&=e_{Ci},&p(e_i)&=b_{D^{-1}i}.
\end{aligned}
$$
The two clocks here need not be equal. The anchor $\langle T,U\rangle$ is transitive by $L$ and the two matchings of banks. The return of $UT^{-1}$ on $b$ is $LL_1^{-1}$, and every cycle meets $b$. Writing $c$ for cycle count gives
$$
 c(T)+c(U)+c(UT^{-1})=n+c(L_1)+n+1+c(LL_1^{-1})=3n+2.
$$
Thus the [three positive cycle systems](three-positive-cycle-systems-from-complementary-packet-transports.md#direct-calculation-in-the-flag-stabilizer) give the filled point stabilizer exactly by $W(p), W(Tp), W(Up)$ on the $3n$ site letters. Triviality gives a sphere registration.

## Elimination independent of the first clock

The $p$-cycles return to $b$ by $K^{-1}Y$. The $Up$-cycles read $Y$ on $b$ and have return $D V K^{-1}D^{-1}$ on $e$. Hence
$$
 c(p)+c(Up)=c(K^{-1}Y)+c(Y)+c(VK^{-1})=2n+1 .
$$

Form the bipartite graph of these two sets of cycles using only the $b,e$ letters as edges. It is connected. Indeed the $p$ vertices identify indices along $K^{-1}Y$. The $b_i$ edges additionally identify them along $Y$. The edge $e_{Di}$ is in the same $p$ vertex as $b_i$, and the $Up$ return on these edges identifies the indices along $VK^{-1}$. These three permutations generate a group containing $V$. Every vertex meets the edges used.

This is a tree on $2n+1$ vertices. With $c_i=x_i$ freely assigned there is at most one way to satisfy all the $p,Up$ words, by solving at leaves. The unique assignment is given by
$$
                   b_i=x_i x_{Yi}^{-1},\qquad e_i=x_{D^{-1}i}^{-1}.
$$
Each $p$ segment starting at $b_i$ and ending before the next $b$ gives $x_i x_{K^{-1}Yi}^{-1}$. The $Up$ words on $b$ telescope and all mixed $Up$ pairs cancel. This proves the elimination without any commutativity assumption.

The remaining permutation $Tp$ acts by $C$ on $c$. Starting at $b_i$ it reads $b_i e_{Yi}=u_i$ and returns at $b_{L_1D^{-1}Yi}=b_{Mi}$. These are exactly (1).

## Forgetting the names

In a fixed oriented colour reading, the unique long $U$ cycle identifies $e$ since $n\ge3$. The $T$ transpositions then identify $c$, and the $U$ transpositions identify $b$, with their common indices up to relabelling. Read $D^{-1},Y,C$ from $p$, and recover $K=C^{-1}D$, $Z=D^{-1}L_1 D$. The recovered $D^{-1}L D=V$ leaves at most $n$ simultaneous renamings on the specified successor. The 48 colour and shore readings give (2).

## Relation to the original equation

Under $M=1$, equivalently $D^2=YDZ$, put $z_i=x_{Di}$. The equations $u_i=1$ become $z_{Zj}=z_j z_{Dj}$ by setting $i=DZj$, since $YDZ=D^2$. If $K=Y$ the other system follows. Indeed $x_{Yi}=x_{D^{-1}Yi}^{-1}x_i$, and the successor of $Yi$ under $DY^{-1}$ is $Di$. These products telescope. Hence $M=1,K=Y$ contains every original pass. The universal theorem bounds $S_N$ by an exponential in $N$ times the maximum number of original passes for a fixed prefix pair in a linear size range. There are at most $4^{3n}$ possible prefix triples, which proves the necessity claim.

## Changing the first cycle system kills a free generator

Take $n=5$ and use the following image lists in order from zero.
$$
\begin{aligned}
 Y&=[0,1,2,4,3],& K&=[1,2,0,4,3],\\
 Z&=[4,2,1,3,0],& D&=[1,3,2,4,0].
\end{aligned}
$$
Here $M=(0\,4)(2\,3)$ with singleton 1, and $C=(0\,2\,3)$ with singletons 1 and 4. The $M$ words, up to cyclic reduction, require
$$
             x_3^{-1}x_1^{-1}=1,\quad x_0=1,\quad
             x_4^{-1}x_3^{-1}x_2^{-1}x_3=1 .
$$
With this $K$ the singletons kill $x_1,x_4$, so these words kill the other three letters. Returning to $K=Y$ changes $C$ to $(0\,1\,3)$ with singletons 2 and 4. The group is now infinite cyclic on $x_1$, with $x_3=x_1^{-1}$.

[Verification of the two ordered word systems against all three original returns](verify_twisted_square_cycles.py)
