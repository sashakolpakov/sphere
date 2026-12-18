# A rank bound for sheet permutations in the fixed bijection test

Use the [single bijection criterion](one-negative-letter-and-a-bijection-between-the-two-sets-of-poles.md)
in $\Gamma=A_4*_{C_3}S_3$. Fix a passing bijection $P$ and call
its incoming vertices letters. Thus $M_i$ routes to $N_{P i}$,
and the sequence of visits is the word $W_i$. We only need the
nonsingularity over $\mathbb F_2$ of $I-(|W_i|_{x_j})_{ij}$.

Select $b$ disjoint packets of letters. Give them common coordinates,
so that the number of occurrences at any coordinate is the same in
all packets. Let $s$ be the total number of positive ports in each
packet. For a permutation $\pi$ of packets let $\widehat\pi$ transport
letters by coordinate and fix all outside letters. Change $P$ to
$P\widehat\pi$. A packet touches the rows that start at its letters
and every row visiting one of them.

**Theorem.** Suppose the touched row sets are pairwise disjoint.
If every packet transposition passes the endpoint equation, then
$$
                              b\le s\,4^s.                       \tag{1}
$$
Here passing the endpoint equation includes using all ports. No
group or even abelian test on the changed bijections is needed.
The bound also holds for all even permutations when $b\ge4$.
Thus even a diagonal symmetric or alternating action on many
coordinates at once gives only exponential stock by this method,
since $\log(b!)=O(bs)$, and the $bs$ ports are already present.

For arbitrary overlap, if every row has length at most $L$, the
same conclusion holds with
$$
               b\le (1+2s(L+1))\max(3,s\,4^s).                 \tag{2}
$$
In particular fixed $L$ still gives exponential stock. No bound
on the multiplicities of individual letters is assumed.

## A two-copy determinant

Retain only visits to the chosen packet in each of its touched rows.
A retained port is specified by a coordinate and an ordinal in its
column, hence has one of the same $s$ names in each packet. Within
packet $a$ let $L_a$ send each port to the next retained port of its
row, or to zero at the last one. Use columns as inputs. Write $d_a$
for the indicator vector of the last ports.

Multiply the mod-two relation matrix by the indicator vector of
the whole packet $a$. Some row $i_a$ gives a nonzero coordinate.
Thus the parity of its number of retained visits differs from
$\epsilon_a=1_{\{i_a\text{ belongs to }a\}}$. If this row has no
retained visit, it starts in the packet and a transposition with
any other disjoint packet cannot change its endpoint. That would
already contradict the hypothesis for $b>1$. Otherwise let $e_a$
select the first retained port on this row.

Consider packets $a,b'$ in two separate copies of their local data,
including the possibility $b'=a$. Switching them sends the walk at
each retained port into the opposite copy at the same ordinal,
then along that copy's old row until the next retained port or the
end. This uses disjointness of the touched rows. In columns the
transition matrix before crossing at the next port is
$$
                      T=\begin{pmatrix}0&L_a\\L_{b'}&0\end{pmatrix}.
$$
It is nilpotent for $a\ne b'$ by the requirement of no leftover
circuit. For $a=b'$ it is nilpotent because each step advances
along a fixed finite list.

Over $\mathbb F_2$ form the scalar
$$
 K(a,b')=\det\begin{pmatrix}
        I& L_a & e_a\\
        L_{b'}&I&0\\
        0&d_a^{\mathsf T}&1+\epsilon_a
        \end{pmatrix}.
$$
Since $\det(I-T)=1$, the Schur complement gives $1+\epsilon_a$
plus the indicator that the walk from $e_a$ exits on side $a$.
Indeed $(I-T)^{-1}=I+T+\cdots$ visits exactly the successive retained
ports, and the exit on side $a$ takes a last jump from side $b'$
at a port selected by $d_a$.

For $a\ne b'$ the endpoint equation requires departure on side $a$
exactly when the starting row does not belong to packet $a$.
Thus $K(a,b')=0$. For $a=b'$ the retained visits alternate between
the two copies without changing their list, so the chosen parity
discrepancy gives $K(a,a)=1$. Consequently the $b$ by $b$ matrix
$K$ has rank $b$.

Expand the determinant in the middle $s$ rows. Each term is a
product of a function of $b'$ alone and a function of $a$ alone,
indexed by a choice of $s$ out of $2s+1$ columns. Thus
$$
                        b\le {2s+1\choose s}\le 2\,4^s.
$$
This proves (1) since every nonempty packet has $s\ge2$. Under
the alternating hypothesis use a double transposition with two
spare packets. Disjointness makes the walk in the first two
packets independent of the second transposition.

## Allowing overlap

A packet touches at most $2s$ rows. Each row touches at most $L+1$
packets. The conflict graph therefore has an independent set of
at least $b/(1+2s(L+1))$ packets by greedy colouring. Restrict to
permutations supported there to obtain (2).
