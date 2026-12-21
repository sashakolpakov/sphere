# Simultaneous full cycles for a matching and an order-three permutation

For every $m\ge1$, put $r=20m-3$. There are at least
$$
                      (2m-1)!!=\frac{(2m)!}{2^m m!}
$$
simultaneous conjugacy classes of permutations $\alpha,\pi$ on
$r$ names satisfying
$$
    \alpha^2=\pi^3=1,\qquad |\operatorname{Fix}(\alpha)|=1,
    \qquad \beta=\pi\alpha\pi^{-1},\qquad
    c(\pi\alpha)=c(\alpha\beta)=1 .
$$
The two matchings $\alpha,\beta$ form an alternating path.
The construction also gives nonfixed names $i$ with either
parity for the forward distance from $i$ to $\pi i$ under
$\pi\alpha$.

## Two walks

Read the ordinary permutation $\pi\alpha$ and the signed permutation
$$
        F(i,s)=(\pi^s\alpha i,-s),\qquad s=\pm1 .
$$
The square of $F$ on the positive copy is
$\pi^{-1}\alpha\pi\alpha=\pi^{-1}(\alpha\beta)\pi$.
Thus the two required cycle tests say exactly that both walks
are full.

Start with one name fixed by both permutations. Repeatedly
expand a $\pi$-fixed name $u$ by adjoining $a,b,A,B$. Keep
the old $\alpha$ at $u$, add the matching pairs $(a\,A)$
and $(b\,B)$ and take $\pi=(u\,a\,b)$ there, with $A,B$
fixed by $\pi$. In the ordinary walk an arrival at $u$
becomes the sequence $a,A,b,B,u$. In the signed walk an
arrival with initial exponent $+$ uses the same list, and
one with initial exponent $-$ uses $b,B,a,A,u$. Exponents
alternate in each sequence. The two lists cover all ten
signed states and preserve the final sign at $u$. This proves
both walk tests at every stage.

This gives a rooted ordered binary tree with the $\pi$-fixed
names as leaves. The fixed name of $\alpha$ selects the root
and each triple lists its two children in order after its
incoming name. Fix one such tree with $2m$ leaves, having
$2m-1$ triples and $8m-3$ names.

## Connecting two leaves

Choose any perfect matching on the leaves. At each matched pair
replace the two leaves by fourteen names, taking the old names as
$0,3$ in their tree order and retaining their outside $\alpha$
pairs. Within the list use
$$
\begin{aligned}
 \pi   &=(0\,1\,2)(3\,4\,5)(6\,7\,8)(9\,10\,11),\\
 \alpha_{\mathrm{internal}}
       &=(1\,6)(2\,9)(4\,7)(5\,10)(8\,12)(11\,13).
\end{aligned}
$$
Here $12,13$ are fixed by $\pi$. The ordinary walk outputs
$$
\begin{array}{c|rrrrrrr}
0&1&7&5&11&13&9&0\\
3&4&8&12&6&2&10&3 .
\end{array}
$$
The signed walk, indexed by the port reached by $\alpha$
and the exponent used for the first $\pi$ step, outputs
$$
\begin{array}{c|rrrrrrr}
0,+&1&8&12&7&5&9&0\\
0,-&2&10&4&8&12&6&0\\
3,+&4&6&2&11&13&10&3\\
3,-&5&11&13&9&1&7&3 .
\end{array}
$$
The exponents alternate. Each table accounts for all its states
once, and returns to the same outside port with the same net
sign change as the old leaf. Hence all replacements together
preserve the two full cycles. The number of names increases by
$12m$.

## Reading the matching

No auxiliary marks are needed. The $\pi$-fixed names are exactly
the copies of $12,13$. Their matching partners distinguish the
triples of $6$ and $9$. The other triples adjacent by matching
pairs to those distinguished triples are precisely the port
triples of $0,3$. Two port triples belong together exactly when
they share a distinguished neighbour. Each has a unique matching
pair leaving this list of four triples and two singletons, giving
its outside port. Replacing each list by its two leaves recovers
the rooted ordered tree and its matching of leaves. The order
prevents any quotient by a further permutation of leaves. This
proves the count.

For the parity assertion use any port $0$. The directed distance
from $0$ to $\pi0=1$ is $r-6$, which is odd. At the parent slot
$a$ of any replaced leaf, the walk enters the list on its next
step and reaches $\pi a$ after eight steps, an even distance.
Both witnesses move under both $\pi$ and $\alpha$.

[Checks of the walks and recovery](verify_two_full.py).
