# Exponentially many interval registrations with identical marked returns

For each \(s\ge1\), two fixed cuts on \(45s\) sites and one fixed noncrossing return permutation admit at least \(2^s\) distinct normally generating registrations. The numerical order, the interval widths, the two cuts, and the full first-return permutation on the marks are identical for all choices. They give sphere tables with the [interval-exchange flag-mother construction](normal-generation-on-the-marked-orbits-of-an-interval-exchange.md). The two choices generating the multiplicity already differ as cyclic orders in a single nine-column block.

## Two interval types with a carry

Use \(n\) numerical columns of five sites, with column successor \(e=(0\,1\,\ldots\,n-1)\). The source intervals in column \(i\) are a domino \(0_i,1_i\) and a trimer \(2_i,3_i,4_i\). The target domino is \(1_i,2_i\), and the target trimer is \(3_i,4_i,0_{e i}\). Send the domino of \(i\) to that of \(p i\) and its trimer to that of \(q i\) by translations. Products of permutations act from right to left. The sites on every orbit encounter a marked target start.

Write \(X_i=1_i,\ Y_i=3_i\). The marked first return \(\mu\) sends \(X_i\) to \(Y_{ui}\) and \(Y_i\) to \(X_{vi}\), where
\[
                         u=qp,\qquad v=p e q^2.
\]
Indeed the marked arcs read \(a_i b_{pi}\) and \(b_i b_{qi}a_{e q^2i}\) in the source domino and trimer letters. Eliminating the domino letters gives the exact presentation
\[
                  \langle b_i\mid b_{vi}=b_i b_{qi}\ (0\le i<n)\rangle .
\]
If \(\mu\) is noncrossing in reverse numerical order and these relations kill the generators, the full stabilizer quotient is trivial. With \(|w|=n-c(w)\), the noncrossing test is precisely
\[
                 |vu|+|ue|+|v|=n-1.
\]
In fact the cycles of \(\mu\) are those of \(vu\) after every other visit is removed. For \(z\) the numerical cycle on \(2n\) marks, \(\mu^{-1}z^{-1}\) restricts to \(u^{-1}e^{-1}\) and \(v^{-1}\) on the two sorts. The displayed formula follows from the prefix equality.

## A common return with two distinct fillings

On nine columns use one-line notation and take
\[
\begin{split}
 v&=(0,7,6,3,4,5,2,1,8),\qquad u=v^{-1},\\
 q_0&=(3,4,5,2,8,6,1,0,7),\\
 q_1&=(1,6,5,2,3,7,8,0,4).
\end{split}
\]
Both have \(q_t v q_t^{-2}=v^{-1} e\). Thus \(p_t=q_t^{-1}u\) gives exactly the stated \(u,v\) for either choice. Here \(|v|=2\) and \(|v^{-1}e|=6\), so the return is noncrossing. No rotation conjugates \(q_0\) to \(q_1\); the same holds for a reflection preserving \(v\), even allowing inversion of \(q_1\).

The following lists give the relator index followed by the generator it kills, in order. Read row \(i\) as \(b_i b_{q_t i} b_{vi}^{-1}\), erase generators already killed, and cyclically reduce.

|Choice|Successive (row, generator) pairs|
|---|---|
|\(q_0\)|\((0,3),(3,2),(4,8),(5,6),(6,1),(8,7),(1,4),(2,5),(7,0)\)|
|\(q_1\)|\((0,1),(3,2),(4,3),(5,7),(7,0),(8,4),(1,6),(2,5),(6,8)\)|

## Independent choices on one numerical cycle

Concatenate \(s\) nine-column blocks. Let \(E\) advance cyclically within each block and \(e\) advance around all \(9s\) columns. Keep \(v\) blockwise and choose \(q_0\) or \(q_1\) independently in each block. Put
\[
                     D=v^{-1}E,\qquad u=D e^{-1},\qquad p=q^{-1}u .
\]
Since \(D=q v q^{-2}\), these choices retain both prescribed transfers. The permutation \(vu=E e^{-1}\) cycles the \(s\) initial columns of the blocks and fixes all others. Thus \(|vu|=s-1\), while \(|v|+|ue|=8s\). The return on all \(18s\) marks passes its noncrossing test. The relators after domino elimination stay inside their original blocks and their displayed elimination certificates still apply. The \(2^s\) distinct trimer rows give distinct named registrations. Forgetting both origins costs at most the number of interval origins for the normalized orders, in addition to the bounded colour and shore choices of the wheel.

## The size of the fibre in this template

At fixed \(u,v\) there are at most \(4^n\) registrations with this noncrossing return, even before applying the group test. Write \(D=ue\); the defining equation is \(D=qv q^{-2}\). Since \(e=u^{-1}D=(vu)^{-1}vD\) and \(|vu|+|v|+|D|=n-1\), shortest transposition factorizations of these three factors together give a tree. In particular the \(v,D\) factors form a forest. Their number of transpositions on a union \(O\) of their components is \(|O|\) minus the number of those components in \(O\).

Take an orbit \(O\) of \(\langle q,v\rangle\), which is also invariant under \(D\). On \(O\), the permutations \(q^{-1}Dq\) and \(v\) generate that transitive group since \(q=(q^{-1}Dq)^{-1}v\). Thus shortest factorizations of these two permutations must use at least \(|O|-1\) transpositions on \(O\). Their total length is \(|D|_O+|v|_O\); the forest formula forces \(O\) to be one connected component of the \(v,D\) forest. Their factors connect the orbit in exactly \(|O|-1\) steps. Their product in the expression for \(q\) is consequently a full cycle on \(O\).

On this orbit \(Dq=qv q^{-1}\) and \(q^{-1}v=q^{-2}Dq^2\). Hence \(D^{-1}\) and \(v\) are both prefixes of \(q\). They act transitively together and have total length \(|O|-1\), so \(Dv\) is a full cycle there. Every candidate \(q\) is on a geodesic from \(D^{-1}\) to \(v\), since their distances through \(q\) sum to \(|O|-1\). Thus \(Dq\) is a prefix of \(Dv\); at most \(\mathrm{Cat}_{|O|}\) choices occur. Multiplying over the predetermined orbits gives \(4^n\). This proves that the hidden multiplicity in this five-site template can grow exponentially and gives a uniform exponential ceiling for it.

The [checker](verify_split_interval_registrations.py) compares the prescribed returns and actual marked words with the interval translations and tests the generator eliminations for independently chosen blocks.
