# Five-site alternating paths suffice

In the [universal matching equation](an-involution-and-short-cycles-in-the-universal-twisted-square.md), every solution on $m$ names can be replaced by a solution on $5m$ names for which **every component of the two matchings is a path on exactly five sites**. For fixed old coefficients the new coefficients are fixed too. The correspondence is bijective onto the specified five-role sector and preserves the full signed group.

On the bounded universal inputs, the new $Z$ has cycle lengths in $\{1,2,4,6\}$. The new $BZ$ has exactly five times each of the old $BZ$ cycle lengths. If fixed points of $Z$ are undesirable, precede the construction by the [two-bank realization](regular-block-quotients-and-the-two-bank-matching.md#the-universal-two-bank-exception), taking the old $Y$ fixed-point-free and old $Z$ of cycle lengths at most three. The resulting $Z$ then has lengths in $\{2,4,6\}$.

## Fixed coefficients and moving paths

Write $J=Y_{\rm old}$, $S=Z_{\rm old}$ and $K=B_{\rm old}$. Thus $J^2=K^2=1$ and
$$
                          K J K=S K S^{-1}.                     \tag{1}
$$
Let $E=S^{-1}J$. On five roles, each with the same $m$-element fibre, take the new $Y$ to exchange roles $1,2$ and $3,4$, fixing 0, always with identity transport. Take
$$
       Z_{\rm roles}=(2,4,0,3,1),\qquad
       Z_{\rm transports}=(E,1,J,J,1)
$$
as arrays in role order $0,1,2,3,4$.

Given $K$, put $U=JK$ and $V=UEU$. Use path coordinates $g=(1,U,U,V,V)$: the site $(j,i)$ belongs to path $g_j i$. The new $B$ exchanges roles $0,1$ and $2,3$ at equal path coordinates, fixing role 4 pointwise. In fibre coordinates the transports of these exchanges in forward order are $U^{-1}$ and $V^{-1}U$. Hence the five roles on each component are visited successively as $0,1,2,3,4$, with $B$ acting on the first and third edges.

In path coordinates $BYB$ is the untransported matching with pairs $(0,3),(2,4)$, and $Z$ sends the two $B$-pairs onto these role pairs. Its moving transport at role $j$ is $g_{Zj}Z_jg_j^{-1}$. Equal transports on each pair are necessary and sufficient for the matching equation. Explicitly they read
$$
                       UE=VU^{-1},\qquad JU^{-1}=VJV^{-1}.    \tag{2}
$$
They impose no test on the fixed role 4, which $Z$ sends to the fixed role 1 of $BYB$. Eliminating $V$ gives $JEU=UEUJ$. With $U=JK$ this is
$$
                 (EJ)^{-1}K(EJ)=KJK^{-1}.                      \tag{3}
$$
It forces $K^2=1$ by conjugacy to $J$, and $EJ=S^{-1}$. Thus (3) is precisely (1), including its involution requirement. Conversely any matching of the indicated role pattern determines $U,V$ from its two exchanges; (2) then recovers one old $K$. No division by labellings of the paths is needed.

## Signed groups

The elimination (2)–(3) was in an arbitrary group. Apply it to transports acting on the fibre times an arbitrary label group, with all coefficient transports unlabelled. A lift of an involution assigns inverse labels to the ends of each pair. In the matching equation the moving involution is conjugate to the unlabelled $Y$. Thus at a fixed point its transport is the identity: following the conjugating arrow to its $Y$-fixed point and back cancels. Reading $BZB=YBZ$ with right labels gives precisely $a_i a_{ZBi}=a_{Zi}$, the signed presentation.

For the new action, the two lifted forward $B$ transports determine lifted $U,V$ uniquely, still with $g_0=1$. The reverse arrows are their inverses and the fixed role has identity transport. For the old action (3) likewise forces both the inverse labels and the fixed-point condition even if $K$ has fixed points. Substitution therefore gives mutually inverse word maps on the two sets of labels for every label group. Taking either presented group as target proves the claimed group isomorphism.

## Planarity and cycle lengths

The untransported $Y$ edges and the $Z$ edges at roles 1 and 4 identify the four fibres at $1,2,3,4$ in the orbit calculation. The $Z$ loop at 3 reads $J$; the circuit from role 2 through 0 reads $EJ=S^{-1}$. These generate a transitive subgroup when $J,S$ do, and role 0 is attached. Thus the new coefficient pair is connected.

One has $c(Y)=3m$. The $Z$ role circuits are $(0,2),(1,4),(3)$, with returns $JE,1,J$. Since $JE=JS^{-1}J$, their lifted lengths are twice the old $S$-lengths, two, and the $J$-lengths. There is one role circuit of $Y^{-1}Z$, namely $(0,1,3,4,2)$, with return $E$. Consequently
$$
  c(Y)+c(Z)+c(Y^{-1}Z)-5m=c(J)+c(S)+c(J^{-1}S)-m .
$$
In particular the new pair admits a common full clock exactly when the old connected pair does. The single $BZ$ role circuit is $(0,3,2,1,4)$. Its return at 0 is
$$
     J U^{-1} V J V^{-1} U E=J U^{-1}J E=J K S^{-1}J,
$$
using (2). Its cycle lengths equal those of $KS$, by inversion and conjugacy, proving the stated factor five.

## A factorial test family on these paths

The same five roles also give a fixed connected planar pair with $Z$ of lengths only 2 and 4 and factorially many exact matching solutions. Here take the five $Z$ transports to be $(1,1,J,J,T)$ instead. On $m=2r$ names let $J$ exchange $+i,-i$ and let $T$ exchange $-i,+(i+1)$ for $1\le i<r$, fixing the two remaining ends. The $Z$ role returns are $J,T,J$ and the $Y^{-1}Z$ return is $JTJ$. The coefficient group is transitive since $J,T$ form one path. Its surplus is $2m-2|J|-2|T|=2$, so the coefficients are common prefixes.

Now (2) reduces to $V=U^2$ and $JUJ=U^2$, including with group labels. The $T$ transport is at the unpaired role and does not enter the equations. If $3\mid r$, choose any permutation $u$ of the $r$ names with all cycles of length three. Take $U=u$ on the positive copies and $U=u^{-1}$ on the negative ones. These give
$$
                     \frac{r!}{3^{r/3}(r/3)!}
$$
different solutions at the same fixed pair. All are recoverable from the first moving $B$-edge.

Their signed group is **exactly $F_{2r/3}$**. The lifted equation $J\widetilde UJ=\widetilde U^2$ implies $\widetilde U^3=1$ by conjugating again. Conversely it is enough to have $\widetilde U^3=1$ and $J\widetilde UJ=\widetilde U^{-1}$. Each old $u$-triple together with its sign copies is a regular six-site $S_3$ action. In a labelled lift all transports inside this orbit are endpoint differences: a closed walk represents the identity of $S_3$ by regularity, hence has trivial transport by the two defining relations. The potentials are constant on the three $J$ pairs. Setting one reference potential to one leaves two independent potentials, and any choice satisfies the relations. The $r/3$ orbits have no common letters. Thus the five-site path condition itself allows a factorial stock; this particular stock retains two independent free generators per triple.
