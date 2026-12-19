# Three moved letters in the cubic matching comparison

**Main result.** If the permutation Euler defect $2g$ defined in (3) is at most $2G_*$ on every pair of extensions with common fixed set, the log count is $O(q+G_*\log(2q))$. The proof uses the binary rank and iterates a tensor estimate on shrinking sets of components. A weaker sufficient hypothesis lets the defect grow with the number of changed cycles. The [last section](#an-equivalent-lower-bound-target-over-one-reference) reduces the unrestricted question to counting just the exceptional alternatives over one passing reference.

Use the [single epimorphism of the cubic mother](universal-extensions-of-one-symmetric-action-in-the-cubic-mother.md). Fix $Y,Z$ and a passing involution $B=KZ^{-1}$. Allow any second solution $C$ of the matching equation with the same fixed points as $B$. We need the binary rank of the reference only. Write
$$
        T=Z B Z^{-1}=B Y B,\qquad R=B Z B,\qquad h=B C,\qquad
        D=\operatorname{supp} h .
$$
Products are functions composed rightmost first. The set $D$ is invariant under $B$ and $C$, since $B h B=h^{-1}$. The [change equation](long-alternating-cycles-for-extensions-of-the-cubic-mother.md) takes the form
$$
              \gamma=\beta h,\qquad
              \gamma= Z h Z^{-1},\qquad \beta=T h^{-1}T .      \tag{1}
$$

A row of the reference signed presentation is indexed by a transposition $\{i,Ti\}$ of $T$. Its three letters, allowing repetitions, are the $B$ pairs at $i,Ti,Z^{-1}i$, with a fixed point interpreted as zero in the binary test. Indeed $Z^{-1}Ti=B Z^{-1}i$, so the third pair is well-defined. Call a letter moved if its pair lies in $D$. The number of moved occurrences in a row is zero, two or three. Exactly one is impossible by (1), since the supports of $h,\beta,\gamma$ are $D,TD,ZD$ respectively and each is contained in the union of the other two. Write $t$ for the number of rows with **three** moved occurrences. The triple intersection $D\cap TD\cap ZD$ has size $2t$, because a fixed point of $T$ does not belong to $ZD$.

**Bound.** For $q$ names the number of choices of $C$ with $t\le t_0$ is at most
$$
                    A^q \lfloor 5t_0/2\rfloor!                \tag{2}
$$
for an absolute $A$. If $t=0$ then $C=B$.

The comparison statistic is symmetric. In fact $D$ is unchanged under swapping $B,C$, and the support relation gives $2t=2|D\cap ZD|-|D|$ by counting incidences. The orbit partition for (3) is that of $h,\gamma$, both of which invert on swapping.

## Reading the second involution

Choose $D$ at exponential cost. On the moved $B$ pairs form a graph using a link between the two moved occurrences of each two-occurrence row. If this graph has $c$ components then $c\le t$. Indeed give each component a binary variable, extended by zero off the moved pairs. Every two-occurrence row is automatic. The $t$ remaining rows must kill all $c$ variables since the signed presentation of $B$ is trivial.

Work now on the individual names of $D$. Keep the $T$ edges and directed $R$ arrows having both ends in $D$, with the two types distinguished, to form $G$. Each transposition $\{i,Ti\}$ gives its possible $T$ edge and the two possible arrows
$$
           B Z^{-1}i\longrightarrow B i,\qquad
           B Z^{-1}Ti\longrightarrow B Ti .
$$
Fixed points of $T$ supply no such edges because the source of the possible arrow is fixed by $B$. Thus a three-occurrence row contributes three edges, a two-occurrence row one and a zero row none. Delete all $3t$ edges of three-occurrence rows to form $G_0$.

The permutation $h$ maps $G_0$ into $G$ preserving the two types and the arrow directions.

* If $i,Ti\in D$ but $Z^{-1}i\notin D$, then $\gamma i=i$ gives $h i=T h T i$. Hence the $T$ edge goes to a $T$ edge.
* If $i,Z^{-1}i\in D$ but $Ti\notin D$, then $\beta i=i$. Thus $\gamma^{-1}i=h^{-1}i$, so $Z h^{-1} Z^{-1}i=h^{-1}i$. Using $B h B=h^{-1}$ gives $R h B Z^{-1}i=h B i$. This verifies the arrow. The other choice of moved endpoint is the same argument with $Ti$ as index.

Record $G'=hG_0$ as a subset of the edges of $G$, using $O(q)$ bits. The involution $C=B h$ interchanges $G_0$ and $B G'$ where the latter means relabelling by $B$. Give the two graphs separate colours, including on edges shared by them.

The union $G_0\cup B G_0$ has at most $2c$ connected components. Its quotient by $B$ is the graph on the moved pairs above, and every path there can be followed from either name of its starting pair. Replacing $B G_0$ by $B G'$ removes at most $3t$ edges, as $G'$ misses just $3t$ edges of $G$. Thus $G_0\cup B G'$ has at most $5t$ components.

On these components $C$ acts by an involution. On $b$ objects there are at most $4^b\lfloor b/2\rfloor!$ involutions, by selecting two equal-sized shores for the nontrivial pairs and a bijection between them. On each component choose one image point in the specified target. The product of the possible target sizes is at most exponential in $q$. This determines $C$ everywhere by propagation, since for each colour the $T$ neighbour and both the incoming and outgoing $R$ arrows are individually unique when present. Off $D$, $C$ equals $B$. This proves (2).

## A cycle-count version

Put $a=|D\cup TD\cup ZD|$. Let $e$ count the changed alternating circuits of $B,C$ and $o$ the number of orbits of $h,\beta$ on this union. Each such circuit gives two nontrivial $h$ cycles. Thus each of $h,\beta,\gamma$ has transposition length $|D|-2e$. Define the nonnegative integer $g$ by the permutation Euler formula
$$
                  2g=3(|D|-2e)-2a+2o .
$$
Nonnegativity and parity also follow by taking minimal transposition factorizations of $\beta,h,\gamma^{-1}$, whose concatenation is the identity. At least $a-o$ transpositions joining previously disconnected components must merge cycles and as many must split them. Since every point of the union belongs to two or three supports, $3|D|=2a+2t$. Therefore
$$
                             t=3e-o+g .                         \tag{3}
$$
For the [long-cycle restriction](long-alternating-cycles-for-extensions-of-the-cubic-mother.md) we have $e\le q/(2L+2)$. A single application of (2) would pay for the tensor on all $q$ points. Repeating it on successively smaller permutation sets gives a stronger bound.

## Iterating on components

**Theorem.** Let $\mathcal F$ be a family of passing extensions of a single prescribed $P$ action. Assume $g\le G_*$ for every comparison of two members with identical fixed sets of their matchings. Then
$$
                  \log|\mathcal F|\le O(q+G_*\log(2q)).          \tag{4}
$$
In particular $G_*=O(q/\log(2q))$ suffices for exponential growth. The hypothesis only needs the binary rank of every member, with the numerical matching equations. All constants in (4) are absolute.

Restrict to a common fixed set at a cost of at most $2^q$. The invariant of the iteration is a set of $p$ nonempty parts, with the following properties.

* All current matchings agree off their union and permute the parts.
* The induced involution on these $p$ objects determines the whole matching. More locally, whenever two matchings send a given part to the same target part, they agree pointwise on the source.

Singleton parts give the initial assertion with $p=q$. Stop if $p=0$ or $p\le20G_*$. At that point the remaining cardinality is at most $p!$.

Otherwise set $L=\lceil 40q/p\rceil$. Apply just the [tensor row estimate](long-alternating-cycles-for-extensions-of-the-cubic-mother.md#a-rank-estimate-for-cycle-lengths) to the induced permutations on $p$ objects. It picks a reference $B$ and a subfamily of size at least the current size divided by $L^{2p}$, in which every nontrivial cycle of the induced difference has length greater than $L$. For every surviving $C$, the moved set $D$ of $h=BC$ is a union of whole parts. In fact a part fixed by the difference has the same target under both involutions, so the two matchings agree on it by the local invariant. On the other parts a cycle length of $h$ is a multiple of its length on parts. Thus $e\le q/(2L+2)$ on the original names as well.

Keep a common $D$ at cost at most $2^p$. Both $t$ and the graphs $G,G_0$ are fixed now. By (3),
$$
              t \le G_*+3q/(2L+2) < p/20+3p/80 .
$$
Keep a common $G'$ by specifying the $3t$ edges it misses in $G$. There are $O(q)$ edges available, so the logarithmic cost is $O(p\log(2q/p))$ by the binomial bound. Form the new components of $G_0\cup B G'$, on $D$ alone. Their number satisfies $p'\le5t<p/2$.

To restore the local invariant, order the names inside each new component once. For every new source component keep the position of the image of its first name in the ordered target. This position is at most the size of the source, since $C$ sends it bijectively to its target. For $p'>0$ the product of all sizes is at most $(q/p')^{p'}$. Thus this last restriction again costs $O(p\log(2q/p))$ in the logarithm. With these positions fixed, specifying any target determines the map from its source by coloured propagation. All survivors equal $B$ off $D$. The new parts do not have to refine the old parts.

Each restriction can retain a largest class. The loss at the step, including the tensor, has logarithm $O(p\log(2q/p))$. The sum of these bounds is $O(q)$ since $p$ at least halves at every step. The terminal $p!$ costs $O(G_*\log(2q))$ in the logarithm. This proves (4).

## Linear defect can occur on the same symmetric image

Here allow arbitrary cycle lengths for $Z$ in the six-block problem. For every $r\equiv 3\bmod 10$ there is one fixed $P$ action of degree $6q$, $q=15r+2$, with $2^r$ passing extensions. For choices at Hamming distance $j$ the comparison has $g=2j$. This supplies a test of the defect hypothesis in (4). These permutations are outside the shorter cycle list used to define $E_q$.

Use $r$ copies of the following table. The $B$ choice is independent on each copy.
$$
\begin{aligned}
 Y&=(0\,7)(1\,8)(2\,14)(3\,10)(4\,11)(5\,12)(6\,13),\\
 Z&=(0\,1\,14)(2\,3)(7\,9\,8\,11\,12)(10\,13),\\
 B_0&=(0\,9)(1\,11)(2\,12)(3\,13)(4\,8)(5\,10)(6\,7),\\
 B_1&=(0\,9)(1\,10)(2\,13)(3\,8)(4\,12)(5\,7)(6\,11).
\end{aligned}
$$
Both choices fix 14 and satisfy $ZBZ^{-1}=BYB$. In the signed group take letters $u_i$ at $i=0,\ldots,6$, their inverses at their partners. For $B_0$ the rows at 4, 5, 6 kill $u_1,u_3,u_0$, then 0, 1, 2, 3 kill $u_4,u_2,u_6,u_5$. For $B_1$ the last three rows kill $u_5,u_0,u_4$. Row 1 gives $u_1=u_2$ and row 2 kills $u_3$, so row 0 kills $u_1$ and row 3 kills $u_6$.

Join the $r$ triples of $Z$ into one cycle by sending $14$ in each copy to 0 in the next copy cyclically. Insert two new consecutive names in one of these steps and fix them in $B,Y$. These operations permute outgoing arrows at $B$-fixed sites only, preserving the equation and all signed rows. On a single copy $Y,Z,YZ$ have respectively $8,7,2$ cycles and the action is transitive. The join merges $r$ cycles in each of $Z,YZ$ and connects all copies. The insertion increases just $c(Y)$ by two. Hence the cycle sum is $q+2$.

The comparison has $t=4,e=2,o=4$ on each differing copy by substitution, hence $g=2$. The new wiring preserves all these comparisons since it modifies $Z$ by right multiplication on common fixed points, so that $T,h,\gamma$ are unchanged apart from extra inactive points.

For the image, a power $U$ of $Z$ gives just the long cycle in its own order since $3r+2$ is coprime to ten. The supports of $U$ and $V=YUY$ meet precisely at the two new points $a,b$, consecutive in that order on both. The commutator $UVU^{-1}V^{-1}$ is $(a\,b)(Ub\,Vb)$. Its conjugate by $U^3$ has just $Vb$ in common with its support, so commuting the two gives a three-cycle through $Vb,Ub,U^4b$. Its conjugates by powers of $U$ connect the entire long cycle. The component of the conjugate triples containing this cycle is preserved by $Z$ and by $Y$ since $Y$ fixes $a$. Transitivity and oddness of $Y$ prove $\langle Y,Z\rangle=\mathfrak S_q$.

Here $Y$ is odd and $Z$ even. The same projection proof as for the [fixed epimorphism](universal-extensions-of-one-symmetric-action-in-the-cubic-mother.md#the-image-is-known-before-choosing-the-extension) works with sign vector $110000$ on $s$ in place of $000101$. Its signed group has order 96 and contains $(t_0,111111)$. Thus all the extensions on this prescribed pair have the same permutation image of order $96(q!/2)^6$ and distinct normal cores. The independent choices here have exponential inventory. Every nonidentity change has order three.

[Checks of both comparison graphs, propagation, the binary rank, the cycle identity and the linear-defect construction](verify_three_moved_letters.py)

## A weaker sufficient hypothesis for the exponential bound

The same iteration absorbs a defect nearly linear in $q$. Fix any finite set of primes $\mathcal P$ and constants $M,\epsilon>0$. It suffices to have
$$
           g \ \le\ G_*+
         \frac{M q}{(1+\log(q/e))^{1+\epsilon}}                 \tag{5}
$$
for comparisons with $e>0$ and $\operatorname{ord}(BC)$ coprime to every prime in $\mathcal P$. There is **no condition** on comparisons with an order divisible by any of these primes. Under (5), (4) holds with constants depending on $\mathcal P,M,\epsilon$. In particular $g=O(e)$ suffices even if $g$ is sometimes linear in $q$.

Here is the needed strengthening of the local invariant. Give each part its own coordinates. For each source the internal coordinate map to its target is the same for all survivors, independently of which target is used. To arrange this after a step, for each isomorphism class of coloured components take a template. Choose coordinates by one colour-preserving isomorphism of each component with its template. All possible images of a fixed source have the same target template, namely the one with colours exchanged. Fix the coordinate of the image of the source root in that template, using at most the source size as before. Propagation fixes the entire internal map, as required.

Consequently every difference $BC=B C^{-1}$ preserves coordinates when it sends a part to another part. Indeed starting at the $C$-target of a source, first undo that source's internal map and then apply the very same map on the way to its $B$-target. Thus the order on parts equals the actual order, and each cycle on parts simply repeats once for each coordinate. Singleton parts start with the required invariant.

At a step with $p>20G_*$ use the [prime factors in the rank estimate](long-alternating-cycles-for-extensions-of-the-cubic-mother.md#weights-that-may-depend-on-the-reference) on the $p$ parts. This costs a factor at most $4^{p|\mathcal P|}$. In the same estimate take
$$
  L=\left\lceil\max\left\{80q/p,\
             \exp\big((40M q/p)^{1/(1+\epsilon)}\big)\right\}\right\rceil .
$$
Every surviving comparison with the selected reference now qualifies for (5) or is the identity. Since $e\le q/(2L+2)$, one has $g\le G_*+p/40$ and $3e\le3p/160$. Thus $5t<p/2$ as before. The additional logarithmic cost is at most a constant times
$$
          p\log(2q/p)+q^{1/(1+\epsilon)}p^{\epsilon/(1+\epsilon)} .
$$
This is summable to $O(q)$ on the halving sequence. This proves the assertion.

One can replace the reciprocal power in (5) by any nonincreasing function $\phi(u)$ of $u=\log(q/e)$ such that $\int_0^\infty \phi(u)\,du<\infty$, assuming $\phi$ nonnegative and finite at zero. Indeed choose $\log L$ at least one greater than the length of the level set $\{u\ge0:\phi(u)>p/(40M q)\}$ and keep $L\ge80q/p$. To sum the extra costs, at fixed $u$ sum the $p$ with $p<40M q\phi(u)$. Their sum is at most $80M q\phi(u)$ by halving. Integrate this bound. For example a denominator $(1+u)\log^{1+\epsilon}(2+u)$ is sufficient. No such uniform estimate on comparison defects has been proved here.

## An equivalent lower-bound target over one reference

There is no need to exclude every exceptional pair. In fact one can require the following conditions **simultaneously** on all the alternatives being counted.

Fix $L_0\ge1$, a finite set of primes $\mathcal P$ and $M>0$. Within the [universal family defining $E_q$](universal-extensions-of-one-symmetric-action-in-the-cubic-mother.md), maximize over the coefficient pair and a single passing reference $B$. Let $H_q$ count, at the maximum, the other passing matchings $C$ with the same fixed set such that

* every nontrivial cycle of $h=BC$ has length greater than $L_0$, and $\operatorname{ord}(h)$ is coprime to the primes in $\mathcal P$,
* with $D=\operatorname{supp} h$ and $2e$ the number of its nontrivial cycles,
$$
          \frac{|D|}{2}-|D\setminus ZD|
               > \frac{M q}{(1+\log(q/e))^2}.                   \tag{6}
$$

Then, with an absolute constant in the exponent,
$$
 H_q\ \le\ E_q\ \le\
       \exp\!\left(O\big((1+\log L_0+|\mathcal P|+\sqrt M)q\big)\right)
       (1+H_q).                                                  \tag{7}
$$
In particular unbounded log count per name for $1+H_q$ is equivalent to the original lower bound. Formula (6) needs only the cycle data of $h$ and a set difference. In the permitted list of short $Z$ cycles, a two- or three-cycle meeting $D$ partially contributes either zero or $-1/2$ to the left side. Its positive terms apart from the two possible exceptional cycles therefore come from whole cycles contained in $D$.

Use the iteration for (5) with $G_*=0$, $\epsilon=1$, and increase $L$ to at least $L_0$. Its total logarithmic cost, including the extra prime tests and the initial fixed set, is $O((1+\log L_0+|\mathcal P|+\sqrt M)q)$. At the selected tensor row, if at most $2(1+H_q)$ candidates survive, stop. Otherwise discard all the exceptional alternatives for that reference, retaining at least half the candidates. The candidates apart from the reference now satisfy the reverse weak inequality in (6) because the cycle and prime conditions hold on the original names. Its left side is exactly $t$. This directly supplies the bound on $t$ needed for halving, even without the $3e$ term of (3). The extra losses of two at the successive steps are absorbed in (7). The first inequality is immediate.

For example, along any subsequence with $f=(\log E_q)/q\to\infty$, take $L_0=\lfloor\exp(\sqrt f)\rfloor$, $\mathcal P$ the first $\lfloor\sqrt f\rfloor$ primes and $M=f$. Then one reference must retain at least $\exp((f-O(\sqrt f))q)$ passing alternatives satisfying all the restrictions. This is a necessary concentration of any superexponential count, conditional on its existence.
