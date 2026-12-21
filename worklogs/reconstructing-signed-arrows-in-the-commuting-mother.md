# Reconstructing signed arrows in the commuting mother

In the [mixed return test](the-binary-pairing-on-mixed-returns-in-the-commuting-mother.md)
count simultaneous conjugacy classes of transitive actions of
$\Gamma=\mathbf Z^2*\mathbf Z^2$ on $n$ sites for which some
choice of the primitive orbit words gives $\beta(G)=0$.
The bound below counts the actions themselves even when the
set of choices of words is infinite.

On each orbit of either commuting pair call its two permutations
$p,q$ in their listed order $a,A$ or $b,B$. Use a signed description
if possible,
$$
          p=X^s,\qquad q=X^t,\qquad s,t\in\{-1,0,1\},
          \qquad (s,t)\ne(0,0),                               \tag{1}
$$
with $X$ a single cycle there. An orbit of size $m$ with word
$(u,v)$ has $m\mid su+tv$. Charge one exception on this orbit
if $(su+tv)/m$ is odd. One can choose the least costly description.
For a singleton one may also just use (1), choosing a nonzero
binary pair orthogonal to the word.

Let $b_1,b_2$ be the site counts on the two banks lacking (1),
and $e$ the total number of exceptions on orbits using (1).
For a fixed triple of these parameters the number of actions is
at most
$$
                      C^n b_1!\, b_2!\,e! .                    \tag{2}
$$
In particular arbitrary signed powers (1) on both banks with
words $(t,-s)$ have an exponential bound. So do arbitrary
primitive words when the three parameters total $O(n/\log n)$.
No assumption on the number of joint orbits of the mixed pair
enters the constant in (2). The assertion applies in particular
to the trivial group test. If also counting the orbit words,
one can multiply by an exponential in $n$ plus their total
absolute length by writing their signed coordinates in unary.

## Recovering the mixed permutations

Write $F=Ba,H=A b$ as before. By the binary pairing each joint
orbit satisfies the plane equality in the product convention.
A distinguished such orbit of size $k$ has a code of $O(k)$ bits
up to renaming. For clarity, put one vertex per cycle of each
permutation and one edge per site with the two cycle orders.
Keep a spanning tree and cut all other edges into two stubs
each. Record the rooted ordered tree with stubs and mark the
distinguished edge or its two stubs. After the tree edges are
contracted, sequentially splicing the two lists at each edge,
the number of circuits counted by $c(FH)$ is unchanged. The
single remaining list with $2l$ stubs has $l+1$ circuits on
pairing them, by the equality. Thus the pairing is noncrossing.
Two crossing pairs used first would split and then join,
whereas $l+1$ requires every pair to split. Parentheses on the
list recover all pairs. A tree alone requires no such list.

Mark a spanning tree between the mixed orbits with arrows of
the four original permutations. This is possible by transitivity.
Root this tree. Mark the relevant end of each tree arrow at its
site by generator, direction and parent or child role. At each
orbit use a deterministic order of its sites from its rooted
code, then a fixed order of possible marks at a site. Write the
child orbits recursively in this order of the ends leading to
children. The unique incoming tree connection in each child
identifies the other end, including when the arrow points from
child to parent. These records cost $O(n)$ bits and recover
all tree arrows. They supply a numbering of all sites, $F,H$
and the tree, even when there are many identical mixed orbits.

## The remaining arrows

Mark the signed type at each site on both banks, including a
separate mark for the sites without (1). Supply both permutations
on each of the two latter sets. The number of commuting pairs
on $b$ labelled sites is $b!$ times the partition number of $b$.
Indeed each conjugacy class of the first permutation contributes
$b!$ by the centralizer formula. This gives the first two
factorials in (2).

On signed orbits introduce one binary variable per directed
$X$ arrow. Use these labels for (1), reading the inverse step
at the other end of its arrow. Give zero labels to the supplied
pairs. This assignment always satisfies the commuting squares.
On a signed orbit the lattice word has value
$$
               \frac{su+tv}{m}\sum_{i\text{ in the orbit}} x_i
               \quad\text{over }\mathbf F_2 .
$$
Impose zero labels on the tree arrows and all $F,H$ arrows.
The kernel of these rows has dimension at most $e$. Indeed adding
the $e$ indicated sums would give an assignment for $G$ with
these same pins. It must vanish. A pure change of coordinates
would already be constant on mixed orbits and then constant
everywhere by the tree arrows. Each $X$ variable occurs in
some original generator by (1).

Choose at most $e$ additional $X$ arrows whose coordinate
functionals kill this kernel, and supply their numerical images.
Mark both sets of ends in the two banks. Within each bank the
arrows biject their source and target sets. This costs at most
$C^n e!$ choices in all, including when there are no such arrows.

## Decoding without the unknown orbits

A step of a mixed word starts at a known site for its first
generator and ends at a known site for its second. Hence the two
types, including their signs, are known immediately. This uses
constancy of each type on its commuting orbit. A zero exponent
and a supplied permutation are known steps. Each other step
uses one $X$ arrow. Store a recovered arrow in both directions.
The marked tree arrows also give known steps.

Whenever a two-step path has one known step, use it from the
appropriate end. The other step now has both endpoints known.
The sign tells which directed arrow to store. Continue until
no new arrow is found. At a stall every mixed row uses zero
or two unknown arrows. Giving bit one to all unknowns and zero
to the rest would satisfy the mixed rows, the tree pins and
all supplied coordinate pins. The kernel after these pins is
zero, so there are no unknowns. This reconstructs both pairs
and proves (2).

## All mixed orbits can be singletons

Take $a=b$ a full cycle on $n\ge3$ sites and $A=B=a^{-1}$
numerically. Use $(1,1)$ on the first pair and $(n,0)$ on the
second. Both are primitive in the respective orbit lattices.
Here $F=H=1$ and $d=n$. The first lattice word makes the labelled
$A$ inverse to $a$. The singleton mixed returns give labelled
$B=a^{-1}$ and $b=a$. The second word kills the sole remaining
cycle product of $a$, proving triviality. The tree records $n-1$
arrows. The remaining cycle sum on the second pair accounts for
one additional binary pin in the proof.

[Independent checks of reconstruction, tree pins and exceptional words](verify_signed_arrow_recovery.py).
