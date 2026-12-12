# One observer recovers an unordered list of exact knot partners

Let the two cut banks have ranks $a,b\in\{1,\ldots,j\}$. For every matching $\pi$ there is a link in a triangulated $S^3$ consisting of one observer unknot $X$ and an unordered unlink of $j$ queries. Its positive absolute linking numbers with $X$ are exactly

$$
                   \{\, a+j\pi(a):1\le a\le j\,\}.
$$

Thus one observer and anonymous query components suffice for **exact** recovery of the entire matching. The query components require no registration with either bank, no prescribed time order, and no mutual linking data. The two numerical dictionaries occupy $O(j)$ tetrahedra in total, including all their gates. What remains to be priced are simultaneous probes of two specified dictionary sites. With the explicit page probes below the total size is

$$
 O\!\left(j+\sum_{a=1}^j
       \log\bigl(1+d_{\rm cyc}(a,\pi(a))\bigr)\right),
$$

where $d_{\rm cyc}$ is distance on the cycle of $j$ ranks. More general spatial orders of the dictionary sites are allowed below.

## Two additive dictionaries

Use the [triangular zero-surgery circuit](sparse-incidence-products-by-surgery-on-a-stationary-unlink.md#a-chain-of-products-with-the-same-sphere-topology). Input $X$ feeds just one initial gate. Its value is one, and the value at every later gate is the sum of the values of its parents, the number of directed paths from the input. For the first dictionary let

$$
 u_1=1,\quad u_{a+1}=u_a,\qquad v_1=u_1,\quad
 v_{a+1}=v_a+u_{a+1}.
$$

For the second dictionary let

$$
 w_1=v_j,\quad w_{b+1}=w_b,\qquad z_1=w_1,\quad
 z_{b+1}=z_b+w_{b+1}.
$$

In particular $v_a=a$, $z_b=jb$. All gates are distinct even for an equality instruction, which is just one directed edge. Split each gate into an in-gate and an out-gate to make the circuit bipartite. The stationary input feeds the initial in-gate. For each requested pair $(a,b)$, use one output query on its own page enclosing exactly the out-gate sites of $v_a,z_b$. All observed outputs are on the same gate parity. The stationary-unlink surgery gives a closed sphere, restores the observer unknot on deleting the queries and restores the whole query unlink on deleting the observer. The path formula gives the claimed absolute linking value for every query. Rectangular arrays and repeated pairs work just as well, with the first bank width as radix.

Given any reported value $L$, recover $a=1+((L-1)\bmod j)$ and $b=(L-a)/j$. Forgetting the choice of the observer among the marked components would lose at most $j+1$ possible readings. Only the union of the link and its observer role need finite local marks. Connecting this sphere to the [fixed-knot cut-and-capped sphere](shared-prefix-scars-on-the-fixed-knot-contact-backbone.md#physical-cuts-and-cap-charts) in balls outside their marked graphs and links preserves all linking numbers. The path on the latter gives both numerical bank orders. The bank stubs require no new individual glyphs.

## Physical size of the directory and probes

Place the gate groups for $a=b=1$, then $a=b=2$, and so on cyclically around the disk used by the surgery construction. Each group contains a fixed number of ports before and after gate splitting. Put the sole input next to its gate. A gate page must surround its own site, the predecessor sites, and its input site if present. Every such support lies in one group or two cyclically consecutive groups, including the edge $v_j\to w_1$. Choose its tree just inside the rim to reach only the selected ports. The terminal thickenings cross their own outward radial arcs once and avoid all other radial arcs. All the stationary gate circles, their pages and their fillings fit in $O(j)$ tetrahedra before adding the queries.

For a query joining groups $a,b$, the bounded-degree disk mesh made of [successively halved rings](trees-in-successive-pages-of-a-sparse-circle-join.md#an-explicit-bound-on-cyclic-words) connects their two ports by an interior path of length $O(1+\log(1+d_{\rm cyc}(a,b)))$. Use private terminal stubs so that the path only reaches those two peripheral sites. A small disk neighbourhood of the path gives the required page circle. Different outputs use different pages. The surgery proof meshes only the bounded spatial stars used by each contour and their adjoining vertical prisms. It needs no connecting paths from one output page to the next. Summing yields the bound in the introduction. For the zero-distance case the two ports in that group are distinct.

One may independently choose the spatial order of the $A$ and $B$ station groups, or interleave them in any cyclic order. Keep each bounded-size group consecutive. If $d(e)$ is the resulting cyclic distance of the two groups of each circuit edge or requested pair, the same proof gives $O(j+\sum_e\log(1+d(e)))$. For a gate with two incoming edges, use the union of their two paths to the target, remove any cycles, and thicken the resulting tree. Only the near-linear number of original circuit edges is charged, irrespective of the path counts generated after surgery.

For instance, let $\pi$ send $a$ to any of the $w$ positions of its corresponding aligned packet of width $w$, independently permuting each packet. There are $(w!)^{j/w}$ matchings when $w$ divides $j$, all with $O(j(1+\log w))$ tetrahedra. This gives sublogarithmic cost per partner if $\log w=o(\log j)$. It also costs a factor of order $\log w$ per partner in retained logarithmic multiplicity. For a general permutation the linear directory still leaves two separated sites to probe, and the estimate for all $j!$ permutations is $O(j\log j)$.

Even optimizing the two group orders jointly, the log-distance budget $W=j+\sum_e\log(1+d(e))$ can certify at most $\exp(O(W))$ distinct input matchings. Number the spatial groups in their chosen cyclic order. At each group write its type, its chain-start bit, and the signed cyclic offsets to its successor on that chain and, for an $A$-group, to its matched $B$-group. A direction bit and a self-delimiting binary integer cost $O(1+\log(1+d))$ per offset. The directory progression edges include these successive group pairs. Following successors from the two marked starts recovers both numerical orders and the matched pairs. Thus every matching admitted by any choice of layout has one such binary code. This counts the explicit log-distance price only. A joint material probe chart can improve upon charging each query its separate disk path.
