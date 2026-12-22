# Two orbit counts for the unrestricted twisted cube

Consider the [three-letter test](three-letter-square-root.md) in
$\Gamma=A_4*_{C_3}S_3$. Permutations compose rightmost first.
On $m$ names require
$$
 h^3=YhZ,\quad o(Y,Z)=1,\quad cY+cZ+c(Y^{-1}Z)=m+2,
$$
where $c$ counts cycles and $o$ counts joint orbits. Require only
that $m$ be odd and the binary matrix
$I+P_h+P_{h^2}+P_Z$ have nullity one. Both follow from $G_h=C_2$.
There is no restriction on the order or imprimitivity of $h$.

Put $D=ZY^{-1}$ and $d=cD$. **Even counting the coefficients**,
the number of simultaneous conjugacy classes for prescribed $m,d$
is at most
$$
                       C^m\min\{(d-1)!, (m-d)!\}.                 \tag{1}
$$
Thus either $d=O(m/\log(2m))$ or $m-d=O(m/\log(2m))$ suffices
for an exponential bound. In general the factorial argument is at
most $\lfloor(m-1)/2\rfloor$. At fixed named $Y,Z$ multiply by
at most $m$, since one image determines any simultaneous
relabeling of transitive coefficients.

We give more precise costs in (3) and (5). The first uses the
orbits of $\langle h^2,Z\rangle$. The second uses a different
pair of powers and the **left** binary kernel.

## Counting a pair of permutations and their roots

For any pair $A,B$ on $m$ sites, put
$$
 a=cA,\quad b=cB,\quad q=o(A,B),\quad
 j=m+2q-a-b-c(BA^{-1}).
$$
The pair up to simultaneous renaming costs at most $C^m m^j$.
Here is a permutation proof. On each orbit use two copies of
every site, the swap $\tau$ of copies, and $\sigma$ acting
by $A$ on one copy and $B^{-1}$ on the other. The cycles of
$\sigma\tau$ correspond to those of $BA^{-1}$ up to reversal
and conjugation.

Join the cycles of $\sigma$ by the pairs of $\tau$. Select a
spanning tree. Splice the two cycle lists at the ends of each
tree edge and erase those ends, contracting the tree. The
resulting list is cyclic. At each contraction the new return
permutation is the first return of $\sigma\tau$ on the remaining
ends, by following successors across the deleted pair. No return
cycle disappears as long as there are ends left. Indeed the
two erased ends can form a whole return cycle only if both
endpoint lists are singletons. If the last pair disappears we
count one empty list.

Now interchange the roles of the current list permutation and
its return. This is reversible since $\tau^2=1$. Contract a
spanning tree again, this time joining the return cycles.
They are connected since the current list consists of one
cycle. The number of surviving pairs is the contribution of
this orbit to $j$, since we used one fewer pair than the
number of cycles in each of the two contractions. Specify the
pairing in the final cyclic list by choosing the partner of
each first unpaired end, costing at most $(2m)^j$ over all orbits.

Each contraction can be reversed in exponential cost. Give
a rooted ordered tree of the old lists with a stub at each
surviving position, using traversal parentheses and stub
symbols. At a nonroot vertex the parent edge specifies the
start of its cyclic list. The stubs in the spliced list occur
in traversal order, so an origin aligns them with the known
list. This reconstructs all pairs and rotations. Restore
the two copy labels with one bit per end. Ordering the orbits
and giving their sizes by a composition suffices. All list
sizes, traversal lengths and origin costs together take
$O(m)$ bits.

Suppose now $U^\alpha=A$, $V^\beta=B$ with fixed positive
$\alpha,\beta$ and $o(U,V)=1$. The cost for the whole system is
at most
$$
              C^m m^{j+(a-cU)+(b-cV)-(q-1)}.                     \tag{2}
$$
Indeed $U$ cyclically permutes bundles of equal-length $A$ cycles,
one bundle per $U$ cycle. Mark a start in each bundle and omit
the last arrow returning to that start, leaving directed paths.
Do the same for $V$. There are $a-cU+b-cV$ retained arrows.
Between the $q$ orbits these arrows still give a connected graph,
so reserve a spanning tree of $q-1$ arrows.

These reserved arrows require no arbitrary partner labels.
Order the orbits in rooted tree traversal order, with the
children ordered by the local slots for the incident arrows.
A slot is the incoming or outgoing end at a specified power
cycle, and there are at most $2(a+b)$ slots. Mark the slots
used by the tree, distinguishing the slot to a parent. With
the rooted ordered tree this recovers every reserved arrow.
The remaining arrows each cost one destination among at most
$m$ possibilities. Masks for occupied slots and bundle starts
also take $O(m)$ bits. Closing the paths now specifies the
action on power cycles.

Finally, one image within the prescribed destination cycle
fixes the entire bijection on a source cycle by commutation
with the power. Even paying the cycle length for every such
choice costs at most $2^{2m}$ by multiplying the lengths.
This proves (2), including the case that one power is one.

## First count

Apply (2) with $U=h,V=Z$ and $A=h^2,B=Z$. This is transitive
since $Y=h^3 Z^{-1}h^{-1}$. We have $c(BA^{-1})=cY$.
Write $p,t$ for the numbers of odd and even cycles of $h$.
Then $a=p+2t$, $cU=p+t$. Put $r=t-q+1\ge0$, the number
of arrows left after the tree. The identity for $j$ becomes
$$
                    d=p+2r+j.
$$
The exponent in (2) is therefore
$$
                         j+r=d-p-r\le d-1,                        \tag{3}
$$
using odd $m$. This bound uses no binary rank.

## Second count

Put $s=Zh$. Apply (2) to $U=h,V=s$ with $A=h^4,B=s^2$.
Again the action is transitive. We recover $Z=sh^{-1}$
and then $Y$. This time $BA^{-1}=D$. Write $u=c h$, $e=c s$
and let $u_4$ count the cycles of $h$ with length divisible
by four. Write $e_o,e_e$ for the odd and even cycle counts
of $s$. We claim
$$
                     q\le u_4+1+e_e .                            \tag{4}
$$
Indeed replacing $s^2$ by $s$ can join at most $e_e$ pairs
of orbits, so $w=o(h^4,s)\ge q-e_e$. Reindexing the original
binary rows by $hi$ gives the matrix
$$
             M=I+P_s+(I+P_h+P_{h^2}+P_{h^3}).
$$
On row vectors constant on the $w$ joint orbits, $I+P_s$
vanishes on the right. On each cycle of $h$ these vectors
have period dividing four. Summing four translates gives zero
in characteristic two unless the cycle length is divisible
by four, and then gives a constant on that cycle. Thus this
restriction has rank at most $u_4$. Left nullity one implies
$w\le u_4+1$, proving (4).

Substitution into (2) gives the exponent
$$
  m-d+q+1-u-e
       \le m-d+2-(u-u_4)-e_o\le m-d,                              \tag{5}
$$
since odd $m$ forces both subtractions to be at least one.
Together (3) and (5) prove (1) using $m^k\le \exp(m) k!$
for nonnegative $k$.

[Checks of the two counts and the restricted binary rank](verify_two_cube_orbit_counts.py)
