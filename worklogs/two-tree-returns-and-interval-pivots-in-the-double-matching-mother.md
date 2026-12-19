# Two tree returns and interval pivots in the double-matching mother

Use the [switched square presentation](repairing-permuted-square-rows-in-the-double-matching-mother.md). Let $p,q$ be the two shore permutations before the left $C$ and right $T$ switches, and let $t$ give the right-to-left step of $T$. Row $i$ alternates the positive letters $x_i,x_{ti}$ with the inverses of $x_{qi},x_{pti}$. We use the ordinary row order $x_i x_{pti}^{-1}x_{ti}x_{qi}^{-1}$ unless arbitrary switches are specified.

## Normal generation and insertion at multiple fixed points

Write $\delta=t^{-1}pt$. Suppose the bipartite incidence graph of the cycles of $\delta,q$, with edge $i$ between its two cycles, is a tree. Then for any choice of both switches the square group is free on the $\langle p,q\rangle$-orbits with the pin orbit killed. In particular it vanishes if $(p,q)$ is connected.

Mark edge $i$ whenever $x_i=x_{qi}$. By row $i$ this is equivalent to $x_{ti}=x_{pti}$ in either ordering of its negative letters. All but one marked edge at a vertex of either kind force the remaining equality by going around its cycle. Removing leaf edges successively marks the tree. The asserted orbit identifications now follow, and conversely they satisfy every row.

Call these original sites marked. Insert any ordered list of fresh sites before each marked arrival in $p$ and before the same arrival in $q$, using the identical list both times. Arrange the fresh sites in arbitrary runs in $t$, inserting runs immediately before marked fixed points of $p$ whose $p$-cycle received no insertions. The new square group equals the old one. On an inserted site $i$, its two local outgoing arrows agree; the equality between its letter and that of its next site in the insertion list is therefore equivalent to the same $p$-equality at $ti$. It propagates backwards from each fixed run endpoint. Thus every inserted letter equals the letter of its final marked arrival. Substituting on the marked rows gives their old words, except that the positive/negative repeat at a new run entrance may be a different letter. Both before and after the change that row is equivalent to $x_i=x_{qi}$ by cancellation in either order. Conversely identify every inserted letter with its marked arrival to satisfy all the new rows. This permits factorial distributions in the algebraic test when the two plane comparisons admit them.

## A three-bank reduction with one arbitrary successor

Use $3k$ names $A_i,B_i,D_i$. Permutations of the $i$-list act on the left. Let $\lambda$ be full and use

$$
\begin{array}{c|ccc}
 & A_i&B_i&D_i\\\hline
p&A_i&D_{\lambda i}&B_i\\
q&D_i&A_{\psi^{-1}i}&B_{\psi i}\\
t&B_{\rho i}&A_{\alpha i}&D_{v i}
\end{array}
$$

The matching defined by $t$ is permitted for any number of $t$-cycles. The reduced group below uses the ordinary row order. Denote the corresponding letters by $a_i,b_i,d_i$. The $B$ row gives $a_i=b_{\psi i}$. Substituting, the $A,D$ rows give

$$
b_{\psi i}=d_i b_{\rho i}^{-1}d_{\lambda\rho i}
          =d_i b_{vi}^{-1}d_{vi}.
$$

Write $x_i=b_i^{-1}d_i$, $f=v\rho^{-1}$. Equivalently the two transports are

$$d_{\lambda i}=d_i x_i^{-1}x_{fi},
\qquad d_{\psi i}=d_i x_{vi}x_{\psi i}.$$

Suppose the cycles of $f$ are intervals in the cyclic order $\lambda$, traversed forwards. Denote the interval of $i$ by $I(i)$ and its first site by $s(I)$. Pin $d$ at a first site and set $z_I=x_{s(I)}$. The first transport along $\lambda$ gives $d_i=z_{I(i)}^{-1}x_i$ by telescoping; at every next first site $d$ returns to one. The other transport now gives exactly

$$
                 x_i x_{vi}=z_{I(i)}z_{I(\psi i)}^{-1}.
$$

The remaining numerical tests can be applied without constructing the dart tables. The first two Euler equalities are $\psi^{-1}\le\lambda$ and $f\le\lambda$ in absolute order. Indeed the cycle counts of $p q$ and $q t^{-1}p t$ are respectively $c(\psi)+c(\lambda\psi)$ and $c(f^{-1}\lambda)+c(f)$. Both pairs have a common shore hub, and every $q$-cycle touches it in each pair: in $(p,q)$ it contains $D_i$ and in $(q,t^{-1}pt)$ the site $A_i$ goes by $t$ into the $p$-hub. For the last test put

$$
 W=\rho v\psi^{-1},\qquad H=\psi\alpha,\qquad
 E=\alpha^{-1}\rho^{-1}\lambda^{-1}v^{-1}.
$$

It asks for transitivity of $(t q^{-1},t^{-1}p^{-1})$ and $c(W)+c(H)+c(E)=2k+1$. Indeed $tq^{-1}$ preserves $A$ by $\alpha\psi$ and alternates $B,D$ with square $W$ on $B$. The other permutation rotates the three banks with cube $E$ on $B$. In particular if $G=WHE=\rho f\lambda^{-1}\rho^{-1}f^{-1}$ is full then $W,H,E$ are factors of a shortest product for $G$ on a pass.

## An exact order-two quotient and its registration cost

Take $k=2j+1$ with order $\lambda=(a_0,a_1,b_1,\ldots,a_j,b_j)$ on the *inner* names, distinct from the three outer banks. Use $f=(a_i,b_i)_{i=1}^j$ and $v=(a_i,b_{\pi i})_{i=1}^j$ for an arbitrary permutation $\pi$, both fixing $a_0$. Set $\rho=fv$. For $\psi=\lambda^{-1}f$, the square group has order two for every $\pi$. This $\psi$ fixes the nonzero $a$'s and rotates $a_0$ and the $b$'s in reverse order. The row at $a_i$ for $i>0$ gives $x_{b_{\pi i}}=z_i^{-1}$. Each $b$ row then identifies its interval letter with the one at its $\psi$-successor. Together these equalities identify all $z$, including $z_0$. The $a_0$ row gives exactly $z_0^2=1$. The first two numerical comparisons hold, but $W=f\psi^{-1}=\lambda$ in this example, and the last comparison requires $W=G$.

Even allowing every $\psi$ passing the first comparison, this two-site-interval sector has at most exponentially many classes with bounded finite group and all numerical tests. Here are the details. For $i>0$ the previous elimination gives

$$
       z_{I(\psi a_i)}^{-1} z_i =
                     z_{\pi i} z_{I(\psi b_{\pi i})}^{-1}.
$$

The singleton row is $z_0^2=z_0 z_{I(\psi a_0)}^{-1}$. Assign a generator to each orbit of $\langle f,\psi\rangle$ and send every $z$ into the generator of its orbit. All difference rows vanish. The singleton row only imposes order two on its own generator. Finiteness thus requires $\langle f,\psi\rangle=\langle f,W\rangle$ transitive.

The permutation $\rho$ acts by $\pi$ on nonzero $a$'s, by $\pi^{-1}$ on $b$'s and fixes $a_0$. The permutation $f\lambda^{-1}$ rotates the $a$-bank, including $a_0$, in reverse order and fixes the $b$'s. Its $\rho$-conjugate has the same support. Hence $G=\rho f\lambda^{-1}\rho^{-1} f$ is full, with the $f$-pairs consecutive. Both $W$ and $f$ are prefixes of $G$ on a pass. Name $\lambda$ and record $\psi^{-1}$ by its noncrossing prefix in that order. This fixes $f,W$ in the $\lambda$ names. Independently name $G$ and record its two noncrossing prefixes $f,W$. Transitivity of the named pair permits at most $k$ ways to align the two records: the image of one site propagates under the two generators. From $Gf$ read the conjugate of the full $a$-cycle, recovering $\pi$ up to a rotation. Finally $H$ is a prefix of $G$ and determines $\alpha$. These records have exponential total size in the sense of number of choices. For a lower bound using these equations, longer intervals or more general cycles of $v$ leave additional factors in $W=f^{-1}v^2\psi^{-1}$.
