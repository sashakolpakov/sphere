# The control alphabet of a positive power clock

Fix $q$ local letters $x_i$ with indices in $\mathbb Z/q$ and a disjoint alphabet of $k$ control letters. Fix a control $f_i$ at each position and positive integers $m_i$. In the [signed pole rotation](one-negative-letter-and-a-bijection-between-the-two-sets-of-poles.md) take all local rows
$$
                            x_i=x_{i+1}^{m_i}f_i .
$$
Take also a control row whose positive word is
$$
                       \prod_{i\text{ in order }\pi} x_i f_{i-1}
$$
for any list $\pi$ of all positions. Other control rows and all column orders can be arbitrary. A necessary condition for the rotation to be planar is
$$
                                     q\le64k+1 .
$$
The bound measures distinct control letters, even if separate equations later identify them in the presented group. The proof applies before any group test.

## A balanced trivial presentation for every order

To distinguish this restriction from a relation obstruction, take $q$ divisible by four, $f_i=b,b,c,c$ periodically starting at zero, all $m_i=1$ except $m_0=2$, and $c=c b c$. Use the displayed ordered row for $b$. This is a balanced positive presentation with $O(q)$ occurrences and every row and column having length at least two. Its group is trivial for every order.

Indeed $c=b^{-1}$. Moving through the ordinary rows from $x_1$ to $x_0$ gives $x_1=x_0 b^{-1}$ (all controls are powers of $b$). The exceptional row becomes $x_1 b=x_1^2 b$, giving $x_1=1$. Hence $x_0,x_1,x_2,x_3$ take the values $b,1,b^{-1},1$ periodically. The net $b$ exponent is zero in the $x$ factors of the ordered row and independently in its control factors. This gives $b=1$. The planar test below in fact excludes this particular two-control schedule for every order when $q\ge16$.

## Two occurrences of the same control constrain three consecutive types

Write $I_a,O_a$ for the incoming and outgoing pole of a letter. In the signed turn graph the first positive occurrence of the local row connects $I_{x_i}$ to $I_{x_{i+1}}$. Thus the incoming local poles contain the numerical cycle. The last $x_{i+1}$ in that row leads from $O_{x_{i+1}}$ to $I_{f_i}$, and the final control goes from $O_{f_i}$ to $O_{x_i}$.

Omit the last index in $\pi$ for the rest of the proof. Fix a triple $(\gamma,\beta,\delta)$ and select all remaining $i$ with
$$
                    (f_{i-2},f_{i-1},f_i)=(\gamma,\beta,\delta).
$$
Denote the $\beta$ occurrence from row $x_{i-1}$ by $u_i$ and the occurrence after $x_i$ in the ordered control row by $v_i$. At $I_\beta$ both corresponding darts go to $O_{x_i}$. Every one of these $O_{x_i}$ joins the common $O_\delta$ by its own row. In the cyclic order restricted to the selected $2s$ darts, the pair $u_i,v_i$ must therefore be consecutive. The two parallel edges to $O_{x_i}$ separate the sphere into two sides; every other selected $O_{x_j}$ belongs on the side containing $O_\delta$, since it is joined directly to it. Consequently the other side contains no selected dart. This holds also if $\beta=\delta$, since $I_\beta$ and $O_\delta$ are distinct poles.

The order of the same ordinal pairs at $O_\beta$ is reversed, so they are still consecutive in the restriction. There every $u_i$ goes to $O_{x_{i-1}}$ and all these endpoints connect directly to $I_\gamma$. Every $v_i$ goes to an incoming local pole, since its index was not terminal, and these endpoints all lie on the numerical cycle. These two sets are connected away from $O_\beta$ and are disjoint. Contracting them separately shows that the $u$ and $v$ classes cannot alternate at $O_\beta$: two parallel edges to the first vertex separate the plane, while all the edges to the other vertex must lie on its side. Thus in the restricted cyclic order there is at most one interval of each class. At most two disjoint consecutive mixed pairs fit, proving $s\le2$ per triple.

For the period-four example take $i\equiv1\pmod 4$, of which at least $q/4-1$ are nonterminal. This gives the stated exclusion for $q\ge16$.

## Summation over the whole alphabet

Let $d^-_\beta$ be the number of distinct types immediately preceding $\beta$ in the cyclic control list and $d^+_\beta$ the corresponding number immediately following it. The underlying simple bipartite graph, with left and right copies of the controls and one edge for every occurring ordered consecutive pair, is planar. Indeed the pair $(f_{i-1},f_i)$ is represented in the original graph by the path
$$
                           I_{f_{i-1}},\ O_{x_i},\ O_{f_i};
$$
all paths have distinct interiors. Thus the number of simple edges is at most $4k$, including the cases of one or two vertices, and
$$
                            \sum_\beta(d^-_\beta+d^+_\beta)\le8k.
$$

For a fixed $\beta$, discard the triples with $\gamma=\beta$ or $\delta=\beta$ for a moment. Remove small disks around $I_\beta,O_\beta$ and join their rims in the paired ordinal order; this adds one to the genus. The $u_i$ passages across this one added strip are disjoint since the original two pole rotations are opposite. Each selected occurrence now gives a path
$$
            I_\gamma\longrightarrow O_{x_{i-1}}
            \xrightarrow{\text{through the }u_i\text{ ordinal}}
            O_{x_i}\longrightarrow O_\delta .
$$
Indeed its middle passage uses the last $\beta$ in the local row $x_{i-1}$, in reverse. Since triples with either equal neighbour were discarded, no two selected indices are consecutive cyclically. All the internal local poles of these paths are distinct and both ends avoid the two removed poles. Suppressing the disjoint interiors gives a bipartite multigraph on at most $d^-_\beta+d^+_\beta$ vertices in a genus-one rotation. Each edge has multiplicity at most two, by the triple bound. A simple graph on a torus with $v$ vertices has at most $3v$ edges, also for small $v$, so there are at most $6(d^-_\beta+d^+_\beta)$ retained occurrences. The discarded triples cost at most $2(d^-_\beta+d^+_\beta)$ by the same multiplicity bound. Sum over $\beta$ and restore the one globally omitted position to obtain $q\le64k+1$.

Thus a repair using separate controls on a sublinear number of clock positions cannot support this pattern. Changing the number of local $x$ visits to a preceding or succeeding local letter, or letting a readout use other ordinal paths, changes the hypotheses.
