# Interacting Latin switches from partial systems of triples

Use the [switch fixed point equation](routing-permutations-and-auxiliary-rank-in-the-signed-matching-model.md) $\Phi(P)=P$. The [two Latin banks](binary-layers-and-latin-routing-in-the-switch-network.md#two-latin-stages-preserve-the-class) can share one prescription even when the permitted symbols on a line depend on all its other coordinates. The second bank reads an inverse permutation. The construction uses the actual symbols, with extra ports for the ones currently unavailable.

For $s$ coordinates and $D>s$ symbols put
$$
 X=\{x\in [D]^s:\ x_i\text{ all distinct}\},\qquad
 M=2s|X|,\qquad d=2D,\qquad n=D-s+2.
$$
Write $(D)_j=D(D-1)\cdots(D-j+1)$, so $|X|=(D)_s$. For each choice of parameters and pair order the network and its whole program list are fixed.

* Each pair of coordinates has an exact choice rule by disjoint sets in a finite graph determined by the earlier pairs. Every selection extends. At a first pair the choices are exactly partial Steiner triple systems on $n$ symbols, independently at every setting of the other coordinates.
* For a matching of $\lfloor s/2\rfloor$ pairs one obtains at least $(1/24-o(1))M\log D$ in the logarithm of the fixed point count along $n=3^j$ and $s=n$. Even requiring two successive changes at a positive fraction of the terminals gives $\Omega(M\log D)$ by the construction below.
* In a run with $B$ selected components, the logarithmic count is $O(s^2|X|)+B\log D$. Each component consumes at least six states in its pair. For a second pair meeting just one full first pair, the minimum rises to 24. There is also an obstruction to extending certain full first layers by full second layers.

This is a family of genuine fixed points. For the target $\log(\#P)/(Md)\to\infty$ one needs many more interacting choices. The [additional circuit and rotation tests](internal-circuit-pairings-and-visible-program-transitions.md) for passing to sphere counts are separate.

## The tables and the two banks

Fix a total order on the unordered pairs of coordinates. Class $a$ visits each stage $b$ once, in the induced order of the pairs $\{a,b\}$. Insert its own stage $a$ anywhere. Terminal and switch names are triples $(a,\epsilon,x)$ where $a\in[s]$, $\epsilon\in\{+,-\}$ and $x\in X$. For $y\in X$ let $p_y$ be the permutation of $[D]$ sending $i$ to $y_i$ for $i\le s$, completed in increasing order on the remaining arguments and values. A port has the form $(j,\eta)$ with $j\in[D]$ and $\eta\in\{+,-\}$. The program of name $(a,\epsilon,y)$ acts by $p_y$ on the first index if $\epsilon=+$ and by $p_y^{-1}$ if $\epsilon=-$. It preserves $\eta$.

For $t\ne a$ choose a symbol $h_{ta}(x)$ outside the set of entries of $x$, or the empty value $\bot$. Require the following.

1. For fixed $t,x$ all nonempty $h_{ta}(x)$ are distinct.
2. If $h_{ta}(x)=c\ne\bot$ then $h_{ta}(x[t\gets c])=x_t$, where the bracket changes just that one coordinate.

The update $T_{ta}$ replaces $x_t$ by $h_{ta}(x)$ when nonempty, and otherwise leaves $x$ alone. It is an involution. Put $T_{aa}=1$. Let $Y_a$ be the composite of the updates $T_{ta}$ on class $a$ in its visit order. Require
$$
      Y_t(x)_a =
       \begin{cases} h_{ta}(x),&h_{ta}(x)\ne\bot,\\
                      x_a,&h_{ta}(x)=\bot
       \end{cases}
       \qquad (t\ne a).                                             \tag{1}
$$
Then the permutation $P(a,\epsilon,x)=(a,\epsilon,Y_a(x))$ is a fixed point of the wiring below. Distinct tables give distinct $P$ since (1) recovers every entry by testing for a change.

### Fixed wiring, including all spare ports

Fix stage $t$ and all coordinates other than $t$. The available symbols form $C$ of size $m=D-s+1$. The line consists of one state $x(u)$ for each $u\in C$. Abbreviate its switches $(t,+,x(u))$ and $(t,-,x(u))$ by $A_u,B_u$ respectively.

* A class $(a,\eta)$ arriving with state $x(u)$ enters $A_u$ at port $(a,\eta)$. From $B_c$ at output port $(a,\eta)$ with $a\le s$, it proceeds to its next stage with state $x(c)$. Use the input and output terminals at the ends of this sequence.
* From $A_u$ output $(c,\eta)$ with $c\in C$ go to $B_c$ input $(u,\eta)$. For $w\notin C$ connect $A_u$ output $(w,\eta)$ to $B_u$ input $(w,\eta)$.
* For every $j>s$ connect $B_u$ output $(j,\eta)$ to $A_u$ input $(j,\eta)$.

These are bijections between complementary sets of ports. In particular the last two rules use only the fixed line and port numbers. They do not require predicting which outputs are used by terminal paths.

On the proposed $P$, a nonempty entry $c=h_{ta}(x(u))$ sends $(a,\eta)$ through $A_u$ to $B_c$ at $(u,\eta)$. At $B_c$ the program is the inverse of the permutation at $A_c$, which sends $a$ to $u$ by rule 2 and (1). Thus it restores the class. For an empty entry with $a\ne t$ the symbol is $x_a\notin C$, so the second wire rule leads to $B_u$ with precisely that symbol, and the inverse again restores the class. For $a=t$ the symbol is $u$ and the same state returns. This proves that every terminal step applies exactly $T_{ta}$. It proves $\Phi(P)=P$ on these arrays. We do not claim that every fixed point of the network has this description.

### Internal circuits

Write $r_t(x)=\#\{a:h_{ta}(x)\ne\bot\}$, excluding $a=t$. In the line at $x=x(u)$, the active arguments $1,\ldots,s$ of the permutation at $A_u$ use $1+r_t(x)$ symbols in $C$. The other active arguments use $s-1-r_t(x)$ symbols outside $C$. This leaves exactly $r_t(x)$ spare arguments $j>s$ mapping outside $C$. Each gives a closed two-switch circuit through $B_u$ and back, for either port sign.

The remaining $m-1-r_t(x)$ spare arguments map to symbols $c\in C$ other than $u$. These unused pairs $\{u,c\}$ are symmetric by rule 2. For either sign a closed circuit runs through $A_u,B_c,A_c,B_u$. Indeed the unused argument at $A_c$ giving $u$ is exactly the index returned by $B_c$. This counts every unused argument once, and gives the exact circuit number
$$
               q=s|X|(m-1)+\sum_{t,x}r_t(x).
$$
The count alone does not establish independence in the circuit test.

## The choices at an arbitrary pair

Take the next pair $\{a,b\}$, in a fixed orientation for the description. Let $U$ be the prefix of class $a$ before stage $b$, and $V$ the prefix of class $b$ before stage $a$. Both preserve both coordinates $a,b$. Each is determined by the earlier choices. Since each coordinate is updated only once in each class, the two instances of (1) here, including emptiness, reduce to
$$
        h_{ab}(x)=h_{ba}(Ux),\qquad h_{ba}(y)=h_{ab}(Vy).             \tag{2}
$$
Thus $w(x)=h_{ab}(x)$ must be constant on the cycles of $H=VU$ and determines the other direction by $h_{ba}(y)=w(U^{-1}y)$.

Here is a graph giving all choices. Its vertices are the demands $(x,c)$ for $w(x)=c$, with $c$ a symbol. Declare a vertex forbidden if $c$ occurs in $x$ or $Ux$, or is already used by an earlier neighbour in row $a$ at $x$ or row $b$ at $Ux$. Join vertices by these three rules, interpreting the last two only where the bracket gives an injective tuple.
$$
\begin{array}{rcl}
 (x,c)&\longleftrightarrow&(Hx,c),\\
 (x,c)&\longleftrightarrow&(x[a\gets c],x_a),\\
 (x,c)&\longleftrightarrow&(U^{-1}((Ux)[b\gets c]),x_b).
\end{array}                                                        \tag{3}
$$
The second and third rules implement the two involutions. Discard a whole connected component if it contains a forbidden vertex or two demands with the same $x$ and different $c$. Each remaining component projects injectively onto a subset of $X$, a union of $H$-cycles. Select any collection of these components whose projected sets are disjoint. Give $w$ their prescribed values and use $\bot$ everywhere else.

This is exact. Each nonempty choice forces all demands in its component, by (2) and the inverse rules. Conversely the selected components give a well-defined function and meet every requirement. Later pairs leave the earlier equations unchanged. No future stage changes a coordinate already updated in the relevant class. In particular every partial choice extends by leaving later pairs empty.

The triple $(x_a,x_b,c)$ at a surviving vertex consists of three distinct symbols. The last two rules transpose the first or second entry with the third. Thus all six permutations occur in the same component. Since $H$ preserves $x_a,x_b$, the component uses at least six distinct cycles of $H$. Also no choice of two components can overlap on even one of these cycles. This bounds the number selected at the pair by $c(H)/6$. More precisely one can use the number of cycles meeting surviving demands in place of $c(H)$.

### Counting programs by the selected components

Let $B$ bound the total number of components selected throughout the construction. For a specified set of $e$ permitted pairs the number of resulting fixed points is at most
$$
                         2^{e|X|}D^B.                              \tag{4}
$$
Record the support of $w$ at each pair by one bitmap. Given the earlier pairs, take the first still uncovered support point in a fixed order. A symbol there identifies the entire component in (3). Continue until that support is covered. The masks determine when to stop reading symbols, and the completed records are prefix-free for fixed masks. This proves (4).

For a sharper instance-dependent bound, at each pair in (4) one can record the support by a single bit for each cycle of $H$, since the earlier choices determine $H$. A version without support masks uses the following bound at a pair. If row $a$ has $u$ previously **full** entries and row $b$ has $v$, with full meaning nonempty on all states, the number of choices with this new pair required full is at most
$$
                 (m-1-\max(u,v))^{c(H)/6}.                        \tag{5}
$$
At the first uncovered point at most that many symbols are available, and each choice covers at least six cycles. When no symbol is available the full extension fails. For a complete recursion with varying counts these bounds can be multiplied along a branch maximizing the product, by bounding each sum over children by the number of children times its largest summand.

For $D$ comparable with $s$, an unbounded normalized log count in (4) requires $B=\omega(Md/\log D)$ along some sequence. In particular the sum of the cycle counts at the pairs must be that large. These bounds apply to the arrays satisfying (1).

### A sufficient estimate in the other direction

Fix a size cutoff $L\ge6$. At each pair let $A$ be the number of surviving components of size at most $L$ for the prefixes currently reached, and take
$$
                         h=\left\lfloor\frac{A}{2LD}\right\rfloor .
$$
There are at least $(LD)^h$ choices of $h$ components with disjoint projections. Each state occurs in at most $D$ surviving components since the demand there specifies the component. Selecting one therefore excludes at most $LD$ candidates, including itself. The successive selections have at least $A/2$ choices at each step. Dividing by $h!$ gives the bound when $h>0$, and the empty selection always works.

At each step choose uniformly from these unordered collections, recomputing $A,h$ from the prefixes. Write $h_e$ for the resulting random size at pair $e$. The resulting fixed point count is at least
$$
                       (LD)^{\mathbb E\sum_e h_e}.
$$
Indeed the probability of any history is at most $(LD)^{-\sum_e h_e}$ on that history. Distinct histories give distinct $P$, so the expected reciprocal probability is their number, and convexity gives the estimate. With $s$ comparable with $D$ and $L$ fixed, it would suffice that the expected number of surviving small components averaged over all pairs be $\omega(D|X|/\log D)$. This is a condition on **interacting** prefixes. Having that many components at each pair tested separately from the identity does not give the estimate.

## A first pair and its exact lower count

At a pair with neither endpoint previously used, $U=V=1$. For each setting of the other $s-2$ coordinates there are $n$ available symbols. A surviving component of (3) is exactly an unordered triple of distinct symbols, giving the six demands on the ordered pairs from this triple. Disjoint projected sets mean that no two triples share a pair. Requiring the layer full gives exactly a Steiner triple system on those $n$ symbols.

Consequently a matching of $\lfloor s/2\rfloor$ coordinate pairs gives at least
$$
              \operatorname{STS}(n)^{\lfloor s/2\rfloor (D)_{s-2}}     \tag{6}
$$
fixed points, where $\operatorname{STS}(n)$ counts labelled systems. Here is an elementary lower estimate along $n=3^j$. On three fixed groups of $p$ symbols put arbitrary systems within the groups and take as transversal triples an arbitrary Latin square of order $p$. Every pair occurs once. The result recovers the choices, so
$$
 \operatorname{STS}(3p)\ge \operatorname{STS}(p)^3\mathcal L_p,\qquad
 \log\mathcal L_p\ge p^2\log p-2p^2
$$
by the [successive matching bound](latin-squares-as-triangles-in-spheres.md#source-entropy-and-the-missing-factor). Starting at one symbol, induction gives $\log\operatorname{STS}(n)\ge n^2\log(n)/6-O(n^2)$. For example the loss $n^2$ suffices by substitution. With $s=n$, $D=2n-2$ and $|X|=(D)_{s-2}n(n-1)$, (6) gives a logarithm at least $(1/24-o(1))M\log D$.

## A second pair meeting one full first pair

Suppose $\{a,b\}$ was a full first pair, and $\{a,c\}$ is next at $a$ and first at $c$. Freeze all the coordinates outside these three, leaving a symbol set $W$ of size $n+1$. Write $u,v,z$ for the entries at $a,b,c$. With $x_c=z$ the first pair gives a Steiner system $F_z$ on $W\setminus\{z\}$. Write $F_z(u,v)$ for the third point on the pair.

The new pair has $V=1$ and $U$ sends $v$ to $F_z(u,v)$. Hence the two directions of the new table agree. At each fixed $v$ they are a partial Steiner system $G_v$ on $W\setminus\{v\}$, by the two transpositions of (3). Their additional constraint is exactly
$$
                     G_v(u,z)=G_{F_z(u,v)}(u,z)                    \tag{7}
$$
including empty entries.

Fix $u,z$ and a possible third symbol $w$. The set of $v$ with $G_v(u,z)=w$ is invariant under the two matchings
$$
                         v\mapsto F_z(u,v),\qquad
                         v\mapsto F_z(w,v).
$$
Indeed apply (7) first at $u$ and then at $w$, using the symmetry of the triple. The set excludes $u,z,w$, and also $F_z(u,w)$ since its first matching partner would be $w$. On the remaining $n-3$ symbols both matchings are perfect and have no edge in common, as a pair has only one third point in $F_z$. Their union has alternating cycles of even length at least four. A chosen triple forces the same triple at every $v$ on its cycle. All these demands lie in one component of (3). Its size is therefore at least $6\cdot4=24$, improving (4) to at most $|X|/24$ selected components for this pair. If every such alternating cycle has length at least $L$, the bound is $|X|/(6L)$.

A full second pair would partition the $n-1$ possible $v$ at each $u,z$ into these cycles, allowing $w$ to vary. Thus it is impossible if one $F_z$ has all the indicated cycles of length $n-3$ with $n>5$. Another obstruction occurs for the Steiner system on the nonzero binary vectors of length $j\ge2$, where the third point is the sum. Every available alternating cycle is then a four-cycle of the two translations. Yet $n-1=2^j-2$ is not divisible by four.

## Many compatible choices with two changes on the same terminal

Partial first pairs admit interactions. Split $3\lfloor s/3\rfloor$ coordinates into disjoint groups of three. In a group use first $\{a,b\}$ and then $\{a,c\}$, leaving its other pair empty. As before, fix all outside coordinates and put $p=\lfloor |W|/5\rfloor$. Take five disjoint sets $A,B,C,E,F$ in $W$, each of size $p$, and fix a Latin square $L:A\times B\to C$.

Whenever $z\in E\cup F$, let the first partial system use the triples
$$
                        \{u,v,L(u,v)\},\qquad u\in A,\ v\in B .
$$
Take no first triples for other $z$. This choice is fixed throughout the family. For the second layer take subsets $A'\subset A$ and $E'\subset E$, both of size $h=\lfloor p/4\rfloor$. For every $u\in A',v\in B,z\in E'$ choose $w\in F$. Put the triple $\{u,z,w\}$ simultaneously in $G_v$ and $G_{L(u,v)}$.

The choices can be made successively with at least $p/4$ possibilities each. Forbid reusing $w$ at the same $(u,v)$, the same $(v,z)$, or the same $(L(u,v),z)$. Each restriction forbids at most $h$ values. This gives partial Steiner systems on both sides. Indeed in a given $G_v$ no pair of the types $(u,w)$ or $(z,w)$ repeats, and $(u,z)$ has exactly one choice. For a given $G_{L(u,v)}$, the same check uses that fixing $u,L(u,v)$ determines $v$. The two index sets $B,C$ are disjoint.

For (7), interpret an absent first triple as leaving $v$ unchanged. At a nonempty second demand the prior swap is active only if the $a$ coordinate is the element $u\in A'$ and the $c$ coordinate lies in $E\cup F$. It then interchanges exactly the two chosen settings $v,L(u,v)$ of the $b$ coordinate. In the other orientations of the triple the first swap is inactive. This proves invariance on every nonempty demand, hence also on its complement because the swap is an involution. The two layers use different third points whenever they are both active. The selected triples thus satisfy (2) and the two table rules.

All choices are recovered since $G_v$ recovers $w$. The groups of three coordinates impose no conditions on one another, even when the choices depend on all outside symbols. The resulting count is at least
$$
               (p/4)^{\,h^2p\lfloor s/3\rfloor (D)_{s-3}} .         \tag{8}
$$
With $D=2s$ this has logarithm $\Omega(M\log D)$. In the class $a$ of each group the $h^2p$ input settings $(u,v,z)$ per outside setting used above all change first coordinate $b$ and then coordinate $c$. Including both signs, these form a positive fraction of all terminals as $s$ grows. This gives an interacting lower bound at a smaller scale than the required $\omega(Md)$ in the logarithm.

[Checks of the fixed wires, component rule, full first pair and interacting choices](verify_interacting_latin_switches.py)
