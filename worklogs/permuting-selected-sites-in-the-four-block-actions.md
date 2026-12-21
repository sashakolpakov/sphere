# Permuting selected sites in the four-block actions

In the [joining construction](joining-the-four-block-actions-at-selected-sites.md)
of the flag mother, start with $m$ disjoint nonempty input sets
on $d$ sites in total. Each has permutations $a,P,D,T$ with $T$
full on that set, $P\le D\le T$ and $P a^2=(D a)^2 T$.
Write $c=Da$ and $L=D^{-1}T$. On a set of $b>0$ selected sites
take an arbitrary permutation $\sigma$, extended by the identity.
Write $\tau=a\sigma a^{-1}$ and put
$$
      a'=a\sigma,\quad T'=T\sigma,\quad
      D'=D\tau^{-1},\quad P'=P\tau^{-1}.
$$
Then $D'a'=c$ and $P'(a')^2=c^2 T'$.
Assume $T'$ full, $P'\le D'\le T'$, and that the group test
passes with a fixed point of $a'$ as pin. We require that
each selected $i$ and $a i$ are on the same $L$ cycle and that
**different selected sites use different $L$ cycles**.
The input sets do not have to pass any group test.

Take $\mu$ to be the first return of $P$ to the images of the
selected sites, transported back by $a$. Put $p=c(\mu)$,
$o=o(\mu,\sigma)$, and let $e$ count the even cycles of $\sigma$
on the $b$ sites. Then
$$
         e=p-o=m-1,\qquad
         c(\mu)+c(\sigma)+c(\mu\sigma^{-1})=b+2o .               \tag{1}
$$
Consequently, starting with any fixed finite collection of
input sets and allowing repetitions, there are at most
$\exp(O(d))$ outputs up to naming the full cycle. Rational
rank alone suffices. This holds for arbitrary cycle lengths
of the joining permutation.

## A character of the switched products

Give each even cycle alternating values $r_i$ over $\mathbb Q$,
zero elsewhere. Require the sum on each $\mu$ cycle to be zero.
These are at most $p-o$ independent conditions, since the sum
on each joint orbit already vanishes. Write $s_{a i}=r_i$,
including on the unselected sites. We can find potentials $f$ with
$$
          f_{D i}-f_i=s_i,\qquad f_{L i}-f_i=r_i-s_{L i}.
$$
Indeed $s$ has sum zero on each $P$ cycle and thus on each $D$
cycle. The second right side has zero sum on each $L$ cycle by
the assumption on $i,a i$. The $D,L$ cycles have tree incidence
in each input set, so integration gives simultaneous potentials.
It follows that
$$
           f_{T i}-f_i=r_i,\qquad f_{P i}-f_i=s_i .
$$
The second equation uses $P\le D$, since the open $D$ interval
from $i$ to $P i$ comprises whole $P$ cycles other than the
one at $i$. Also $f_{a i}=f_i$ at a selected site. For
$a i\ne i$ sum the $L$ differences from $i$ to $a i$.
Only $r_i$ and $-s_{a i}$ occur.

Put $x_i=f_i-f_{c i}$. Then
$$
 \begin{aligned}
 x_i+x_{a i}-x_{T i}-x_{c T i}
 &=f_i-f_{T i}-s_{a i}+f_{P a^2 i}-f_{D a^2 i}\\
 &=-2r_i .
 \end{aligned}
$$
Here $x_i=-r_i$ at each selected site.
The additive rows after switching, read at $\sigma^{-1}i$, replace
the first $x_i$ by $x_{\sigma^{-1}i}$. This adds $2r_i$ and
annihilates every row. Any nonzero assignment gives a nonconstant
$x$ since opposite values occur. Subtract its value at the pin
to contradict the group test. We conclude $e\le p-o$.

## The cycle calculation

The new last difference is $\tau L\sigma$. Its first return
to the selected sites is $\sigma^2$. Indeed from selected
$i$ follow $L$ starting at $\sigma i$ until entering $a\sigma i$.
On that entry $\tau$ sends the walk to $a\sigma^2 i$. Now
follow $L$ to $\sigma^2 i$. This also works if either of these
two $a$ arrows is fixed, using a full turn for the first leg and
no steps for the second in the respective cases. These walks
use every site of the $b$ affected $L$ cycles. Thus
$$
               c(\tau L\sigma)=c(L)-b+c(\sigma)+e .
$$
Here and below $c(\sigma)$ counts only the selected sites.
The other difference $(P')^{-1}D'$ is conjugate to $P^{-1}D$.
Consequently the two prefix chains, ending at $T$ and $T'$,
give
$$
 c(\mu\sigma^{-1})-p
       =c(P')-c(P)=1-m+b-c(\sigma)-e.
$$
The first equality follows by suppressing all sites outside the
marked images. Apply the cycle inequality to $\mu,\sigma$ to get
$$
                    2(p-o)+1-m\le e\le p-o .
$$

Form a bipartite graph on the $m$ input sets and the $o$ joint
orbits, with one edge for each of the $p$ cycles of $\mu$.
It is connected since $T\sigma$ is full. Thus $p-o\ge m-1$.
Equality holds throughout, proving (1), and this graph is a tree.

## Counting without names

Each orbit has a transitive pair $\mu,\sigma$ satisfying cycle
equality. Encode it up to names by
[two shortest prefixes](a-full-clock-for-the-unrestricted-nine-comparison-count.md#construct-the-clock-using-transpositions)
in linear bits. Each input set has a choice of type from the
fixed collection and a bitmap of selected sites. Now each
incident edge at either kind of vertex has a slot given by a
local cycle of $\mu$. Encode the tree rooted at an input set,
marking parent slots and traversing children in local slot order,
giving vertex descriptions on first arrival. Each edge needs
one cyclic offset to identify the two readings of its $\mu$
cycle. Their lengths sum to $b$, so the total cost is $O(d)$
bits. This reconstructs the full action. A choice of pin to
name the full order costs at most $d$ further choices.

[Checks](verify_permuting_selected_sites.py) exercise the cycle
count, potential equations and equality test.

## Allowing all the sites of both six-sheet inputs

Here is a second exponential bound, with no group assumption.
Allow repeated $L$ cycles, but require that the marked images
$a i$ lie on **distinct $P$ cycles**. Require also that any
selected $i$ with $a i\ne i$ is the only selection in its $L$
cycle. Fixed selections may share $L$ cycles arbitrarily.
These hypotheses hold simultaneously on the
[two six-sheet inputs](joining-the-four-block-actions-at-selected-sites.md#two-six-sheet-actions)
for $0,1,4$ on $S$ and $0$ on $R$, including when a subset of
the sites is used. On $S$ the three images are $0,2,4$.
Consequently **every** permutation of those sites that satisfies
the prefix and full-cycle conditions gives one of only exponentially
many actions up to names.

Let $\lambda$ be the first return of $L$ to the $b$ selected sites.
Put
$$
 \ell=c(\lambda),\quad u=b-c(\sigma),\quad
 w=o(\lambda,\sigma),\quad v=o(\lambda,\sigma^2).
$$
The first return of $\tau L\sigma$ to the selections is
$\sigma\lambda\sigma$. From $i$ start on the $L$ cycle at $\sigma i$.
The first marked image encountered after a positive number of steps
is $a\lambda\sigma i$. The action of $\tau$ at entry takes it to
$a\sigma\lambda\sigma i$, followed by the stretch up to
$\sigma\lambda\sigma i$, possibly empty. These walks exhaust the
touched cycles since they use every stretch between successive
marks and images. The calculation also works whenever the nonfixed
pairs have disjoint endpoints away from the fixed selections and
each image is immediately followed by its own source in the
cyclic list of selected sites and images.

The change in $c(P)$ is $-u$ since each transposition in a shortest
factorization joins two cycles on the marked images. The change in
$c(D)$ is the same by the prefix condition. Thus
$$
 c(\lambda\sigma^2)-\ell=c(\tau L\sigma)-c(L)=u-m+1.             \tag{2}
$$
Since $|\sigma^2|=u-e$, we get $e\le m-1$.
The graph joining the $w$ orbits to the $m$ inputs by the $\ell$
cycles of $\lambda$ is connected since $T\sigma$ is full, so
$\ell-w\ge m-1$. Also $v-w\le e$, since squaring splits just
the even cycles. Now apply the cycle inequality to
$\lambda,\sigma^{-2}$.
$$
 \begin{aligned}
 0 &\le b+2v-c(\lambda)-c(\sigma^2)-c(\lambda\sigma^2)\\
   &=2(v-w)-2(\ell-w)-e+m-1\\
   &\le e-m+1\le0 .
 \end{aligned}
$$
In particular $e=m-1$, $\ell-w=m-1$ and $v-w=e$.

To count, first encode the $v$ orbits of $\lambda,\sigma^2$ by
cycle equality as above, using the inverse for the second permutation.
One even cycle of $\sigma$ pairs two cycles of $\sigma^2$ of equal
length. On the $v$ orbits these edges give a forest, since they
have $w$ components and $v-w$ edges. Each edge needs one offset,
specifying the image under $\sigma$ of one element on the first
cycle. This determines the interleaving in full. The unpaired
cycles have odd length and a unique square root on their own sites.
Encode each tree by local slots as before, marking paired cycles
and the parent slot at each vertex. This recovers each of the $w$
joint orbits with both permutations. Finally the connected graph
on these orbits and the inputs is a tree by $\ell-w=m-1$.
Its local slots are the $\lambda$ cycles. The same traversal and
offset count gives $O(d)$ bits in total. All component descriptions
can include unary sizes within that cost.

For repetitions on both sides the
[general rank calculation](simultaneous-joins-with-repeated-cycles-in-the-four-block-action.md)
applies without any hypothesis on endpoint order.
