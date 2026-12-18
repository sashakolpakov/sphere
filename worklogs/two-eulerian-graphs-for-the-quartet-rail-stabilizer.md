# Two Eulerian graphs for the stabilizer on the two rails

In the [rail subfamily](cyclic-return-groups-on-the-two-rails-of-the-quartet-path.md) of the flag mother $\Gamma=A_4*_{C_3}S_3$, use $n=2g$, the numerical cycle $T=(0,\ldots,n)$ and an involution $\pi$ fixing only $n$. We require $\pi,T\pi T^{-1}$ to give one alternating path. Let $D$ be any matching fixing only $n$, and put
$$
 E=TDT^{-1},\qquad \delta=\pi D\pi,\qquad \phi=\pi E\pi .
$$
Both $\delta,\phi$ must be noncrossing in numerical order. The remaining condition is triviality of the group below. Write $c$ for the number of alternating circuits of $D,E$ excluding their path, and put
$$
                               r=g-c .
$$

* For a connected graph of $\pi,D,E$ the **full filled stabilizer** has a presentation on $r$ generators with $r$ relators. Two Eulerian graphs with the same $c+1$ vertices give the two eliminations. If the graph of the three permutations is disconnected, there is a quotient of order two.
* At fixed $g,r$ there are at most $C^g g!/c!\le (2C)^g r!$ numerical candidates even imposing just this connectivity and the two noncrossing conditions. This improves the [earlier exponent $2r$](free-words-at-any-full-minor-of-the-two-matching-test.md#unique-recovery-in-the-four-site-circuit-family) to $r$ for these inputs. Indeed the $U,V$ alternating components contract to the $\delta,\phi$ components along $U$, so $u=c$ there.

## The two graphs on the same components

Give the vertices of both graphs the names of the components of $D,E$. Root them at the path from $n$ to $0=Tn$. Each has $g$ edges and loops are allowed.

1. In $H$ each pair $e=\{i,j\}$ of $D$ gives a directed edge from the component containing $e$ to the component containing $\{Ti,Tj\}$, an $E$ pair.
2. In $K$ each $\pi$ pair joins the components of its endpoints.

There are equally many $D$ and $E$ pairs in each component, say $d_v$ of each. Thus $H$ is balanced, and $K$ has the same degree $2d_v$ as the underlying graph of $H$. The path vertex has one extra site but it is the fixed site of $\pi$. For $g\ge1$ all the $d_v$ are positive. In $H$, every transition $i\to Ti$ except $n\to0$ projects to an edge, and that last step stays at the root. Hence $H$ is connected. Connectivity of $K$ is exactly transitivity of $\langle\pi,D,E\rangle$. Under this assumption both cycle ranks are $g-(c+1)+1=r$. In particular
$$
                 r=1+\sum_v(d_v-1).
$$
There are at most $r-1$ vertices of degree greater than two.

## Two eliminations in a free group

In the rail formula put $x_i=c_{\pi i}$. Equivalently impose $x_n=1$, $x_{\pi i}=x_i^{-1}$ and for $j=Di\ne i$
$$
                      x_j x_i^{-1}=x_{Tj}x_{Ti}^{-1}.             \tag{1}
$$
Indeed $x_i^{-1}x_{Ti}=x_j^{-1}x_{Tj}$ rearranges to (1). On any component of $\pi,D,E$ away from $n$, setting $x_i$ to the nonidentity of $C_2$ and all other letters to 1 satisfies (1). Henceforth assume connectivity.

Choose a direction $i\to j$ for each $D$ pair $e$ and the direction $Ti\to Tj$ for the corresponding $E$ pair. Write $z_e$ for the common value in (1). Along either directed edge the new site value is $z_e$ **times the old value on the left**. A backward step uses $z_e^{-1}$. These definitions replace (1) by two equations for each new generator. A $\pi$ step takes the inverse of the whole current value.

Omit one edge of each alternating circuit and choose a spanning tree of $K$. The unomitted $D,E$ edges and the actual $\pi$ edges of the tree together make a spanning tree on the $2g+1$ sites. Propagate from $x_n=1$ along this tree. Each site variable other than $x_n$ is eliminated by its own incoming equation. For a closed alternating circuit the remaining equation says that the product of the signed multipliers in **reverse** walk order is 1. There is no initial site value in this equation, since all steps on the circuit operate by left multiplication. The other unspent equations are the $r$ tests $x_j x_i=1$ on $\pi$ pairs off the tree of $K$.

The $c$ circuit equations have an incidence pattern given by $H$. Each edge letter occurs once at each end, counting a loop twice, with no equation at the root. Choose a spanning tree of $H$ and work from leaves towards the root. Each nonroot equation solves for its parent edge letter, which occurs exactly once. After elimination the replacements use only edges off this tree and the next parent edge remains single. No positivity or agreement of signs at the ends is needed. This leaves just $r$ free letters and the $r$ unspent tests from $K$, as claimed. These changes of presentation preserve all solutions in **every** target group.

There is a direct binary form. Write $U,V$ for matrices whose columns are cycle bases of $H,K$ over $\mathbb F_2$, respectively. For each component choose a starting site, taking $n$ on the path. Let $L_i$ be the row vector of edge-letter parities from that start to $i$ along the component after omitting one circuit edge. Form a $g$ by $g$ matrix $W$ with row $L_i+L_j$ at the pair $\{i,j\}$ of $\pi$. Then the binary first Betti number is
$$
                        r-\operatorname{rank}(V^\top WU).
$$
Indeed the possible $z$ vectors after the circuit equations are $Ua$ since the reduced incidence matrix of $H$ has the same kernel as its full incidence matrix. Within a component the site values are its starting value plus $L_i Ua$. The $\pi$ equations say exactly that $WUa$ is a coboundary of $K$, equivalent to $V^\top WUa=0$. The starting values are then unique after grounding the root. A singular matrix therefore rejects the input. For $r=1$ one can instead work over the integers from the outset, obtaining the [one-generator cyclic test](cyclic-return-groups-on-the-two-rails-of-the-quartet-path.md#explicit-successful-allocations).

The substitution can be kept linear in $g$ by recording products and inversions with references to previously defined expressions. In the first computation order, leaf elimination in $H$ expresses each tree edge once from the original circuit equation with references to child expressions. Next propagate site values from $n$ on the site tree and record the $r$ tests. A sum of $2g$ original edge occurrences suffices for the circuit equations, and each tree step takes a bounded number of product or inverse operations. This is a size statement about the test, with the permutations already known.

## Counting through a centralizer

First count the possible $D$ at a fixed numerical $T$. Forget the numbering temporarily. The two coloured matchings $D,E$ are specified up to simultaneous conjugacy by the path size and the counts $a_j$ of circuits on $2j$ sites. Each type has joint centralizer of order
$$
                        h=\prod_{j\ge1}(2j)^{a_j}a_j! .
$$
The path has distinguished ends. A coloured circuit has exactly $2j$ choices for the image of a starting point, which determines every other image, including for a digon.

For fixed representatives of this type, there are $2^g g!$ permutations conjugating $D$ to $E$ before requiring a full cycle. On the full cycles among these the joint centralizer acts freely by conjugation. A commuting permutation fixes the unique $D$-fixed site, and commutation with a full cycle propagates that value. Each orbit gives exactly one numerical matching by naming that site $n$ and reading the full cycle. Thus the count for this type is at most $2^g g!/h$. Summed over types with $\sum a_j=c$, this costs at most $2^{O(g)}g!/c!$. In fact weighting each type by $c!/\prod a_j!$ lists the ordered sequences of $c$ positive half-lengths of sum at most $g$, with the remainder specifying the path.

Next give the two noncrossing matchings $\delta,\phi$, each at cost at most $(2g+1)\mathrm{Cat}_g$. With $D,E$ already named, $\pi$ exchanges $D,\delta$ and $E,\phi$ under conjugation. The subgroup generated by these four matchings is normalized by $\pi$. Its orbit at $n$ is preserved by $\pi$ because $\pi n=n$. Therefore connectivity of $K$ forces this orbit to be the whole set. Starting with $n\mapsto n$, one propagates all images of $\pi$ along these four named matchings, so there is at most one choice. This proves the count.

## Exact inventory of the numerical matching before registration

In fact the number of $D$ fixing $n$ with $c$ alternating circuits in $D,TDT^{-1}$ is exactly
$$
                    2^{g-1-c}{g\brack c+1},                     \tag{2}
$$
where brackets are unsigned Stirling numbers of the first kind. In particular the connected path case $c=0$ has $2^{g-1}(g-1)!$ choices. This counts the input to the registration and word tests. It gives no lower bound on their survival fraction.

Here is the full-cycle calculation in the centralizer argument. Fix $D,E$ of one type, with distinct fixed sites $a,b$. Take a uniform transporter $L$ with $LDL^{-1}=E$. On the real sum-zero subspace $V$ of the permutation representation on $m=2g+1$ sites,
$$
    {\bf1}_{L\text{ full}}=\frac1m\det(I-L|_V)
          =\frac1m\sum_{j=0}^{2g}(-1)^j \operatorname{tr}(\wedge^j(L|_V)).
$$
Indeed a permutation with two or more cycles fixes a nonzero vector in $V$. For a full cycle the characteristic polynomial there is $(t^m-1)/(t-1)$, of value $m$ at 1.

Write $L=L_0 h$ with $h$ uniform in the centralizer of $D$. Averaging $\wedge^j h$ is orthogonal projection to its invariant space. The independent flips of the $g$ pairs make every wedge containing any pair-difference basis vector noninvariant. The remaining subspace comes from vectors constant within pairs with the value at $a$ forced by sum zero. It is the ordinary permutation module on $g$ objects. Its exterior powers in degrees $j\ge2$ have no invariants, because a transposition of two members of any index set reverses that basis wedge while fixing the set.

At $j=1$ the invariant line is spanned by $v_a=e_a-\mathbf1/m$. Its image under $L_0$ is spanned by $v_b$ and the averaged trace equals
$$
               \frac{\langle v_b,v_a\rangle}{\langle v_a,v_a\rangle}
                         =-\frac1{m-1}.
$$
The degree-zero trace is 1. Thus the exact probability of a full cycle is $1/(m-1)=1/(2g)$, independently of the component profile. Dividing by the free centralizer action gives $2^{g-1}(g-1)!/h$ numerical matchings per type.

With $u$ marking each circuit, summing over the nonempty path and all circuit types gives
$$
 \sum_{D} u^{c}
 =2^{g-1}(g-1)!\,[t^{g-1}]\,
      \frac{1}{1-t}\exp\left(\sum_{j\ge1}\frac{u\,t^j}{2j}\right)
 =\prod_{j=1}^{g-1}(u+2j).
$$
Expansion by the recurrence for unsigned Stirling numbers gives (2). The path uses $2d+1$ sites with $d\ge1$, which accounts for extracting degree $g-1$. An equivalent distribution for a uniform $D$ is the sum of independent Bernoulli variables of parameters $1/(2j+1)$, $1\le j<g$. Consequently the mean number of circuits is $\frac12\log g+O(1)$ while the number of generators in the reduced test is typically close to $g$.

## The same formula counts the first registration test

The rail path condition on $\pi$ is exactly the zero-circuit case of the same calculation, with $\pi$ in the role of $D$. Among the $(2g-1)!!$ possible $\pi$, precisely
$
                 2^{g-1}(g-1)!\quad\text{pass that test}.
$
The fraction is $4^g/(2g{2g\choose g})\sim \sqrt{\pi_{\rm circ}}/(2\sqrt{g})$, where $\pi_{\rm circ}$ denotes the circle constant. Thus in these coordinates even a choice with no freedom of flips loses only a polynomial factor at this stage. The two inventories cannot be multiplied to give passing registrations. With $\pi$ fixed, $D$ must equal $\pi\delta\pi$ for one of the $\mathrm{Cat}_g$ possible $\delta$, and $\pi TDT^{-1}\pi$ must still be noncrossing. The balanced word test comes after both restrictions.

[Direct checks of the component counts, tree eliminations and binary form](verify_rail_tree_quotient.py)
