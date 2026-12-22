# Only transpositions between distinct rows in the four-block test

Use the [four-block test](arbitrary-orders-in-the-four-block-mother.md)
with rightmost-first products. Its input on \(d\) sites is a fixed
transitive plane pair \(\rho,\sigma\), so
\(c(\rho)+c(\sigma)+c(\rho\sigma)=d+2\). For a partial matching \(V\)
put
\[
 H=V\sigma,\qquad \kappa=V\sigma V,\qquad
 Y=H^2\sigma H^{-2}=\kappa\sigma\kappa^{-1}.
\]
Require \(|V|=d+1-c(\rho)-c(\sigma)\), where \(|V|\) counts its
transpositions, and \(c(\rho Y)=c(\rho\sigma)\). The group has
generators \(h_i\), with positive cyclic products along \(\rho\)
and \(\sigma^{-1}\) equal to one, and \(h_{H i}h_i\) constant on
each \(V\)-cycle. Require this group to be trivial.

## A universal restriction

Take \(d=6m\) and impose the following profile.

* \(\sigma\) has \(2m\) triples. Designate one site \(s_i\) in each
  triple and prescribe these sites as the exact support of \(V\).
* \(\rho\) fixes the \(s_i\). On the other sites it has one
  distinguished cycle of length \(m\) and \(m\) cycles of length three.

In particular \(V\) joins distinct rows of \(\sigma\) in disjoint
pairs. There is no need for long runs of selected sites within a row.
In fact \(H\) has all cycles of length six and \(H^3\) acts by the
unknown matching in each of the three roles.

Let \(J_m\) be the maximum number of passing matchings on one fixed
named input with these designations. Then
\[
 J_m=P_m,\qquad
 J_m\le 48(4m) S_{8m},\qquad
 S_N\le C^N \max_{1\le m\le18(2N+3)} J_m ,                         \tag{1}
\]
where \(P_m\) is the [paired-edge-head count](paired-edge-heads-and-cubic-words-in-the-free-mother.md).
Thus recovering just the transpositions between different rows at
exponential cost would already establish an unrestricted exponential
upper bound. This remains true if the proposed recovery also receives
the two connected plane charts up to independent renaming, with a
bounded number of marks per site, since they have exponential inventory.

## Direct conversion and inverse

Start with the directed map of that count. Write its vertex permutation
as \(g\), and number the oriented edges \((a_i,b_i)\), tail first.
On its \(4m\) slots the old edge involution is
\(\alpha=\prod_i(a_i\ b_i)\). For a matching \(\pi\) of the \(2m\)
arrows put \(\beta=\prod_i(a_i\ b_{\pi i})\), the switched edges.
Adjoin fresh sites \(s_i\) and take
\[
         \rho=g\oplus 1,\qquad
         \sigma=\prod_i(a_i\ s_i\ b_i),\qquad
         V s_i=s_{\pi i},\quad V a_i=a_i,\quad V b_i=b_i.
\]
Here \(\rho\) uses the old vertex orders without reversal.
In particular \(c(\rho)=3m+1\), \(c(\sigma)=2m\) and the required
length is \(m\). Directly
\[
     H:a_i\mapsto s_{\pi i},\quad s_i\mapsto b_i,\quad b_i\mapsto a_i,
       \qquad
     Y=\prod_i(a_i\ s_{\pi i}\ b_{\pi i}).
\]
Deleting the marked sites from the cycles of \(\rho\sigma\) and
\(\rho Y\) gives \(g\alpha\) and \(g\beta\) respectively. In both
products a marked site occurs between a tail and the image under
\(g\) of its head, so no entire cycle disappears. Joint orbits
correspond as well, since collapsing each triple to the connection
between its old ends preserves connectivity on the old slots.
Thus the fixed pair is transitive plane, and the second cycle count
is precisely the requirement \(c(g\beta)=m+1\).

The fixed-site words kill \(h_{s_i}\). The inverse triple gives
\(h_{b_i}=h_{a_i}^{-1}\). At a matched pair the extra equation is
\(h_{b_i}h_{s_i}=h_{b_{\pi i}}h_{s_{\pi i}}\).
Consequently there is exactly one generator per arrow pair, occurring
positively at its two tails and negatively at its two heads. The
remaining products read the incident slots in their original vertex
orders. The distinguished vertex word follows from the others by
the [missing-word calculation](paired-edge-heads-and-cubic-words-in-the-free-mother.md#the-mother-and-its-stabilizer)
on the fixed connected plane map. This is an elimination over arbitrary
groups. For a pass, \(g,\beta\) are transitive even if transitivity
of the second pair is included separately. Indeed the incidence columns of the sums of paired
edges on the vertices are independent by the binary word rank. Each is
unchanged by exchanging the heads. If the switched graph had two
components these \(m\) columns would have rank at most \(m-1\).

Conversely remove all \(s_i\) and take
\(a_i=\sigma^{-1}s_i, b_i=\sigma s_i\). These give exactly the old
arrows and the restriction of \(\rho\) gives \(g\). Both tests run
backwards. There is one arbitrary numbering of the fixed triples,
independent of the matching. With that numbering \(V\) and \(\pi\)
determine each other, so no labelling factor occurs and (1) follows.

## A second plane graph for general supports

For an arbitrary input of the four-block test, not necessarily the
restriction above, set
\[
       P=\rho\sigma,\qquad A=\sigma^{-1}V\sigma,\qquad
       B=\kappa V\kappa^{-1}.
\]
Then \(Y=\sigma A B\), by expanding \(\kappa=V\sigma V\).
For the binary test the assignments with both sets of cycle sums
zero have precisely the form
\[
       h_i=g_i+g_{\sigma^{-1}i},\qquad g_{Pi}=g_i .                  \tag{2}
\]
Indeed the second term is also \(g_{\rho i}\), so the cycle sums
vanish. The only kernel in \(g\) is the constant subspace by
transitivity, and the dimension \(c(P)-1\) of the image equals the
cycle rank of the connected bipartite incidence graph.

For a transposition \(e=(i,j)\) of \(V\), put
\(a_e=g_{\sigma^{-1} i}+g_{\sigma^{-1}j}\) and
\(b_e=g_{\kappa i}+g_{\kappa j}\). Its binary extra equation on (2)
has left hand side
\[
 h_i+h_j+h_{\kappa i}+h_{\kappa j}
       =a_e+b_e+(g_i+g_{A i})+(g_j+g_{A j}),
\]
since \(\sigma^{-1}\kappa=A V\).
Full binary rank therefore forces \(P,A,B\) jointly transitive.
Indeed a function constant under all three gives a solution and
must be constant. Form a rotation by doubling each position of each
\(P\)-cycle, in the order \(B\) then \(A\), and use the corresponding
transpositions within each copy. The first return after an edge step
followed by a rotation step, starting on the \(B\) copy, is \(PAB\).
There are \(c(P)=|V|+1\) vertices, \(2|V|\) nontrivial edges and
\(c(PAB)=|V|+1\) face cycles, hence the connected plane equality.
Unmatched ends may equivalently be retained as fixed points of the
edge permutation. This calculation allows overlap between the two
transposition supports.

[Checks](verify_four_block_joiners.py)
