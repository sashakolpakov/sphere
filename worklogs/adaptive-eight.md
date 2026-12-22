# A sharp bound for state-dependent eight-site switches

Fix permutations \(Y,Z\) on \(n\) sites. Write products rightmost
first and consider
\[
                  D^2=YDZ,\qquad x_i x_{Di}=x_{Zi}.              \tag{1}
\]
The [eight-site change](independent-solutions-of-one-connected-twisted-square.md)
can be made with arbitrary exterior contacts. Allow new occurrences
to be found in the **current** permutation after each change.
For the precise local rule below, every connected component of states
has size at most
\[
                              3^{n/12}.                           \tag{2}
\]
This is sharp for every positive multiple of twelve, including for
connected coefficient pairs with the common prefix condition and
trivial groups in (1). In particular
\[
                           S_{72m}\ge \frac{3^m}{576m}.
\]
The exponential rate here is slightly larger than that from
independent disjoint eight-site switches. The upper bound concerns
one component under this rule. It does not bound the number of
components or treat arbitrary switches with support at most eight.

## The local rule and its group

Choose eight distinct names \(P,Q,u,v,a,b,c,d\) with
\[
              ZP=u,\quad ZQ=v,\qquad Za=a,\ Zb=b,\ Zc=c,\ Zd=d .
\]
Use the following change of consecutive strings in the cycles of
\(D\). The last names \(A,B\) are the exterior targets and may
also be \(P,Q\).
\[
\begin{array}{ll}
 P,a,A & Q,b,v,u,c,d,B\\
 P,a,u,v,d,c,A & Q,b,B
\end{array}                                                       \tag{3}
\]
The first line is the old state, the second the new one. No other
arrows change. The names on the two lines need not be in separate
cycles. Interchanging \(P,Q\), \(u,v\), \(a,b\), \(c,d\) reverses
the change. To recover the original example take
\((P,Q,u,v,a,b,c,d)=(0,5,2,4,1,6,7,3)\).

Put \(p=(a\ v\ c)(u\ b\ d)\). The second line uses \(Dp\).
The numerical equation is preserved because
\[
 D^{-1}pD=(P\ b\ u)(v\ Q\ c),\qquad
 Z^{-1}pZ=(a\ Q\ c)(P\ b\ d)=(D^{-1}pD)p .
\]
For the group, let \(I=\{a,b,c,d,u,v\}\). Both \(A,B\) and
\(Zu,Zv\) are outside \(I\), since the preimages of the six names
are already specified on each side. No rows other than those
at the eight names involve letters of \(I\). In the first state
the four fixed-point rows kill \(x_A,x_v,x_d,x_B\). The remaining
four rows set
\[
        x_u=x_{Zv},\qquad x_c=x_u^{-1}x_{Zu},\qquad
        x_a=x_P^{-1}x_u,\qquad x_b=x_Q^{-1}.
\]
Thus after eliminating the six letters the eight rows leave
exactly \(x_A=x_B=1\). The reversal gives the identical conclusion
in the second state. This is an equivalence over arbitrary groups.

## Recovering a state from orientations

Call the sites moved by \(Z\) active. In the cyclic lists of \(D\)
delete the fixed sites of \(Z\), retaining as a gap after each active
site the number of fixed sites up to the next active one. Cycles
of fixed sites alone are untouched. A zero gap is a directed
adjacency between two active sites. The only zero adjacency changed
by (3) is \(v,u\), which is reversed. Indeed \(u\) initially has
at least two fixed sites following it, and the incoming gap of
\(v\) is one. The analogous statements hold after the move.
Thus the unordered zero adjacencies, with multiplicities, are
invariant. Every adjacency ever reversed is isolated among them.

In a fixed connected component let \(E\) be the set of unordered
pairs ever reversed and write \(h=|E|\). They are disjoint. In a
particular state call their two sites first and last, according to
their order in \(D\). The anchor of a pair is the \(Z\)-preimage
of its first site.

**Every pair is attached to its anchor in every state.** This
means the anchor has gap one and the next active site is the
first site of the pair. Both possible anchors are distinct and
outside the pair by (3). The assertion holds at an occurrence
of the move. While attached, the pair cannot lose the property
by a move at a different pair. That move cannot use the same
anchor as one of its ports \(P,Q\), since the \(Z\)-images of
those ports are its own two sites. Nor can the anchor itself
be either site of the moving pair, since those sites have gaps
zero and at least two. The anchor and the site after it are
therefore unaffected. Reversibility proves the assertion throughout
the component.

An anchor inside another pair has to be that pair's last site.
Each site can anchor at most one pair. The attachments are therefore
chains rooted at active sites outside the pairs, possibly with
cyclic chains. Only the last pair of a chain can move, because its
own last site must have gap at least two. A cyclic chain could
never change by any move, contradicting the definition of \(E\).
There are no such chains.

For each root let \(j\) be the number of pairs in its chain
and \(t\) the gap at the last site of the last pair, or at the
root when \(j=0\). A move removes a final pair from one chain
and appends it to another. Indeed the new anchor cannot have a
pair attached and is outside the moving pair. Each chain has
just one such terminal position. At the receiving root \(j,t\)
both increase by one, and at the other they both decrease by
one. This follows from (3), since the receiving anchor keeps
one fixed site and inserts the two fixed sites \(d,c\) after
the new pair. Thus \(t-j\) is invariant at each root. It is
at least one for every root whose chain is ever nonempty. When
its first pair moves off the root, \(j=1\) and \(t\ge2\), and
such a move is possible somewhere because that pair belongs
to \(E\) and cannot change anchors earlier.

Accordingly, for each nonempty chain the expanded list at its
root has the form
\[
 r, f_0, u_1,v_1,f_1,\ldots,u_j,v_j,f_j,
                   g_j,g_{j-1},\ldots,g_1,\ \text{remainder}
\]
up to the next root. Here \(u_i,v_i\) are the ordered pairs and
all \(f_i,g_i\) are fixed sites of \(Z\). The inequality
\(t\ge j+1\) ensures the displayed names are available.
The pair \(u_j,v_j\) carries \(f_j,g_j\) with it in the
opposite order when moved. Every other pair retains its own
two fixed names in the same order, by direct inspection of (3).
Removing the pairs and their two fixed names leaves invariant
cyclic lists. Conversely, within the given component the
orientations determine the anchors, hence the ordered chains,
and also determine the orders of the two fixed names of each
pair relative to any reference state. Reinserting the chains
as displayed recovers \(D\). In particular there is no extra
factor for different sequences reaching a state.

## Counting the orientations

On the \(2h\) sites in the pairs keep the directed edges
\(i\to Zi\) with both ends among those sites. An edge cannot
join sites of the same pair because both possible anchors of
a pair lie outside it. Select the first site of each pair.
An edge can never have both sites selected, since the first
site of one pair cannot anchor another.

First take all reciprocal edges, meaning two-cycles of \(Z\) on
these sites. On the pairs themselves these contacts make a graph
of maximum degree two, one contact per site at most. There is
no cyclic component, including a doubled edge. In such a component
each pair would have its anchor in the component, contrary to
the chain property. Thus they make paths, counting isolated
pairs. Let their number be \(l\).

Order the \(t\) pairs of a path from left to right, placing
each contact between the right site of a pair and the left site
of the next. A selection avoiding simultaneous selection at a
contact chooses first a run of left sites and then a run of
right sites, with either run possibly empty. There are \(t+1\)
possibilities. Only the two outer sites of this path remain free
of reciprocal contacts. No remaining directed edge joins those
two outer sites. For \(t=1\) that would be an edge within a
pair. For \(t\ge2\) it would forbid both outer sites being
selected, leaving only the all-left and all-right choices.
One cannot get from either to the other by flips of individual
pairs, contradicting membership in \(E\).

Choose independently on each path, uniformly from its \(t+1\)
possibilities. Its two outer sites have selection probabilities
\(t/(t+1)\), and joint selection probability \((t-1)/(t+1)\).
For the probability of avoiding all remaining forbidden edges
we may upper bound by making these two indicators independent
with the same marginals. Indeed, after the other indicators
are fixed, the requirement on them is either impossible, empty,
or forces one or both to be zero. The probability of both zero
was zero and can only increase. Do this on one path at a time.
We can then further upper bound the probability using independent
fair bits, since each marginal was at least one half.

The remaining directed graph on the \(2l\) outer sites is a
union of paths and cycles, with cycle lengths at least three.
Let \(r\) count the paths, including singletons. The probability of
no adjacent ones for independent fair bits on a path of \(s\)
sites is at most \(q^{s-1}\), and on a cycle is at most \(q^s\),
where \(q=3^{-1/6}\). Indeed the path probabilities start at
\(1,3/4\) for sizes one and two, and the cycle probabilities
at \(1/2,7/16\) for sizes three and four. Each sequence satisfies
\(a_s=a_{s-1}/2+a_{s-2}/4\) thereafter, by counting independent
subsets (for cycles one can also take the trace of powers of
the matrix with rows \((1,1),(1,0)\) and divide by \(2^s\)).
The inequalities follow from \(q>9/11\) and
\(q^2\ge q/2+1/4\).

Each of the \(r\) path starts has a distinct \(Z\)-preimage
outside the pairs, and that root is used in some state because
the corresponding pair flips. Each such root retains at least
one fixed site in the invariant lists. Counting the four names
of each pair and these root contributions gives
\[
                              n\ge4h+2r .
\]
Finally \(t+1\le3^{(t+1)/3}\) for every positive integer \(t\),
by checking one and two and then taking successive ratios.
The number of orientations in our component is at most
\[
         \left(\prod_{\text{paths of reciprocal contacts}}(t+1)\right)
                 q^{2l-r}
           \le 3^{(h+l)/3-(2l-r)/6}
           =3^{(4h+2r)/12}\le 3^{n/12}.
\]

## Attaining the bound

For \(m\ge1\) use \(2m\) indices. Let \(J\) pair
\((1,2),(3,4),\ldots\) and \(S\) pair
\((2,3),(4,5),\ldots,(2m-2,2m-1)\), fixing both ends.
Thus \(SJ\) is full. Use six names
\(r_i,f_i,u_i,v_i,c_i,d_i\) per index. Take
\[
   Z=\prod_i(r_i\ u_i)\prod_{i<Ji}(v_i\ v_{Ji}),\qquad
   D:\quad r_i\to f_i\to u_i\to v_i\to c_i\to d_i\to r_{Si}.
\]
Let \(Y=D^2Z^{-1}D^{-1}\). Direct substitution gives its
two-cycles \((u_i\ v_i)\) and the rule
\[
                     r_i\to f_i\to c_i\to d_{Ji}\to r_{SJi}.
\]
The long cycle and the \(Z\) edges give joint transitivity.
For \(Y^{-1}Z\) use
\[
            r_i\to v_i\to u_{Ji}\to d_{SJi}
                     \to c_{JSJi}\to f_{JSJi}\to r_{JSJi}.
\]
Consequently
\[
     c(Y)+c(Z)+c(Y^{-1}Z)=(2m+1)+9m+(m+1)=12m+2 .
\]
The pair therefore admits a
[common full cycle](a-full-clock-for-the-unrestricted-nine-comparison-count.md#construct-the-clock-using-transpositions)
above both in transposition length.

The rows at \(f_i,c_i,d_i\) kill the letters at
\(u_i,d_i,r_{Si}\), respectively. Then \(r_i,u_i,v_i\)
kill the letters at \(f_i,v_i,c_i\), in that order. Thus the
group is trivial. For each \(J\)-pair independently leave the
state alone or choose either index \(i\) of the two. Move the
pair \((u_i,v_i)\) from \(r_i\) to \(v_{Ji}\), which is possible
by (3) because \(Z v_{Ji}=v_i\) and \(v_{Ji}\) has a fixed site
after it. Choices for different \(J\)-pairs use disjoint names
among their eight sites. This yields \(3^m\) distinct passing
states, all in one component. The
[three-block calculation](a-twisted-square-in-the-three-block-mother-action.md#cyclic-generator-of-order-three)
reads the full permutation \(D\) from the matching. For a fixed
clock there are at most \(48n\) readings per unmarked output,
which gives the claimed lower bound with \(n=12m\).

## An arbitrary chain of prerequisites

Here is a connected example where the possible anchors change
with the state through an arbitrarily long dependency. For
\(h\ge 1\) take \(r_i,f_i\) on \(0\le i\le h\), and
\(u_i,v_i,c_i,d_i\) on \(1\le i\le h\). Use
\[
\begin{aligned}
 D&=(r_0\ f_0)\prod_{i=1}^h(r_i\ f_i\ v_i\ u_i\ c_i\ d_i),\\
 Z&=(r_0\ u_1)(r_1\ v_1\ u_2\ r_2\ v_2\ \cdots\ u_h\ r_h\ v_h),
\end{aligned}
\]
where the second cycle of \(Z\) starts with \(r_1,v_1\) and
appends \(u_i,r_i,v_i\) for \(i=2,\ldots,h\). All fixed points of
\(Z\) immediately kill the letters at \(r_i\) and at \(v_i,d_i\).
The row at \(v_h\) kills the letter at \(u_h\), and then the
other \(v_i\) rows descending kill their \(u_i\) letters. The
rows at \(u_i,r_i\) kill the remaining letters.

For \(Y=D^2 Z^{-1} D^{-1}\) substitution gives
\[
 (r_0\ f_0\ d_1\ r_1\ f_1\ c_h\ c_{h-1}\ \cdots\ c_1)
   \prod_{i=1}^h (u_i\ v_i)\prod_{i=2}^h (r_i\ f_i\ d_i),
\]
where the descending string includes each \(c_i\) once. Similarly
\(Y^{-1}Z\) has the cycles
\[
 (r_0\ v_1\ \cdots\ v_h\ d_1\ f_0),
 \quad(u_1\ c_1\ \cdots\ c_h\ f_1\ r_1),
 \quad(u_i\ d_i\ f_i\ r_i)\quad(2\le i\le h).
\]
Thus the coefficient pair is transitive and the cycle sum is
\(2h+(3h+3)+(h+1)=6h+4\), the required value.

The only zero adjacencies initially are \(v_i,u_i\). One can move
the first pair to \(r_0\), then the second to \(v_1\), and so on,
reversing the order inside each pair when moving it. Conversely,
for \(i>1\) having \(u_i\) first requires \(v_{i-1}\) as its
anchor, hence \(u_{i-1}\) first as well. The reachable orientations
are exactly the \(h+1\) prefixes.

[Checks](verify_adaptive_eight.py)
