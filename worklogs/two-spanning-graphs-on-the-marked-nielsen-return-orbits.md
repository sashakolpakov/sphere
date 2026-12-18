# Two spanning graphs on the marked Nielsen return orbits

In the [single-permutation flag mother](a-single-permutation-and-a-nielsen-automorphism-in-the-flag-mother.md), the two banks of an arbitrary passing action separately connect the orbits of its marked registration. This gives an exact division of the commutator defect between a permutation-map genus and the cycle rank of either spanning graph.

Let $\rho$ permute $u_i,w_i$, $1\le i\le m$, with each cycle mixed. Assume its cycles together with the edges $u_iw_i$ connect all names. Let $t,v$ be the two first returns, $\rho_0(u_i)=u_{ti}$, $\rho_0(w_i)=w_{vi}$, and $\alpha=\rho\rho_0^{-1}$. Mark the start of every maximal single-bank run of each mixed $\rho$-cycle. There are $r$ marks on either bank. For every mixed cycle there is one paired $t$-row and $v$-column, and $\alpha$ has a single alternating cycle on their marks. Indeed write its blocks in order $U_1 W_1 \cdots U_k W_k$, with initial marks $u_j^*,w_j^*$. Then $\alpha(u_{j+1}^*)=w_j^*$ and $\alpha(w_{j+1}^*)=u_{j+1}^*$, with cyclic indices. It fixes every other site. Write $q=c(\rho)=c(t)=c(v)$.

Put $A(u_i)=w_i$, $A(w_i)=u_{vti}$ and $D=A\rho_0^{-1}$. Form the $L$ orbits of $\langle D,\alpha\rangle$. In each $v$-column join each unmarked $w$ site to any marked $w$ site of that column, regarding the ends as vertices among these $L$ orbits. This gives a multigraph $G_w$ with $m-r$ edges, retaining loops. The choice of the marked site has no effect since all column marks are in one $\alpha$-orbit. Similarly make $G_u$ using only the $t$-rows. Write $o_u,o_w$ for their component counts, including isolated vertices. For the Nielsen presentation with rational first Betti number $b$ one has
$$
                         o_w-1\le b,\qquad o_u-1\le b.              \tag{1}
$$
Thus at $b=0$ each graph by itself connects all $L$ vertices and $L\le m-r+1$. The graphs provide edge-disjoint spanning trees if the added edges are distinguished by bank.

## The two linear maps

For a permutation $p$, use the pullback operator $P_p z=z\circ p$. On two-bank vectors let $N(x,y)=(x+y,y)$. The characters of the Nielsen presentation satisfy $(P_\rho-N)(x,y)=0$, so $b$ is the nullity of this square matrix and of its transpose. A rational orbit potential $f$ has values $a_i=f(u_i)$, $b_i=f(w_i)$. Its $D$-invariance says
$$
                   b_i=a_{ti}=a_{v t v^{-1} i}.                    \tag{2}
$$
Its $\alpha$-invariance makes all marked $a,b$ values in a paired row and column equal.

A potential on the components of $G_w$ has $b_i$ constant on each $v$-column. Then $a_{vti}=b_{vi}=b_i=a_{ti}$, so $a$ is also constant on $v$-columns. Set $y_i=a_{ti}-a_i$ and $x_i=a_i+k_R$ on each $t$-row $R$. The $y_i$ are constant on $v$-columns. Choose the unique $k_R$ making $x$ at the marks of $R$ equal to $y$ on the paired column. This makes $z=(x,y)$ itself $\alpha$-invariant. Therefore $z\circ\rho=z\circ\rho_0=(x+y,y)$. This is a linear map into the character kernel. A zero image implies $a_{ti}=a_i$ and $a$ is already $v$-invariant, with $b_i=a_i$. Now $f$ is constant on index pairs, $\rho_0$-cycles and $\alpha$-cycles, hence on the connected diagram. Conversely a constant potential maps to zero. This proves the first inequality.

On components of $G_u$, $a$ is constant on $t$-rows and $b_i=a_i$. Equation (2) gives $a_{vti}=a_{vi}$. Put $x_i=a_i-a_{vi}$ and $y_i=a_{vi}+k_S$ on each $v$-column $S$. Now $x$ is constant on $t$-rows and $y_{v^{-1}i}=y_i+x_i$. Choose $k_S$ so that $y_{v^{-1}i}=a_i+k_S$ at the marked $w_i$ in $S$ equals $x$ on its paired $t$-row. Thus $z\circ\rho_0^{-1}$ is $\alpha$-invariant. It follows that $z\circ\rho^{-1}=z\circ\rho_0^{-1}=(x,x+y)=N^{\mathsf T}z$. This map lands in the transpose kernel. Its kernel again consists of the constants, proving the other inequality.

## Exact cost of cycles in each spanning graph

Suppose also that the flag cycle equality $c(\rho)+c(A\rho^{-1})=m+2$ holds. The permutation map $(D,\alpha^{-1})$ has $L$ components. Its total genus $g$ satisfies
$$
 2L-2g=c(D)+c(\alpha)+c(D\alpha^{-1})-2m=m+c(D)-2r+2.
$$
Here $c(\alpha)=2m-2r+q$, while $D\alpha^{-1}=A\rho^{-1}$. The first return of $D$ on the $w$-bank is $t^{-1}v t v^{-1}$. Thus $d=m-c(D)$ is the matrix rank of $tv-vt$ on $m$ coordinates. For either bank $s\in\{u,w\}$, its graph cycle rank is exactly
$$
       \beta(G_s)=m-r-L+o_s=d/2-g+o_s-1.
$$
In particular $g\le d/2+b$. When the rational abelianization vanishes, both graphs have the same cycle rank $d/2-g$. Equality $g=d/2$ holds precisely when both are trees. For commuting first returns with $b=0$, both are necessarily trees and $g=0$.
