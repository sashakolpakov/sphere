# Cutting and rejoining fibres in the Nielsen mother

Use the [Nielsen form of the flag mother](a-single-permutation-and-a-nielsen-automorphism-in-the-flag-mother.md)
$\Gamma=A_4*_{C_3}S_3$. One can cut arbitrarily many lists at once.
The first-return test on every rejoining factors into two cycle
inequalities and a tree test. Each inequality must be sharp separately.
The group test adds only equalities of pairs of letters. The construction
below allows the lists to change their contents and their orders.

## Initial data and rejoining permutation

Take a permutation $\rho_0$ of $u_i,v_i$ on $m$ indices. Suppose
it has $r$ mixed cycles and $d$ pure $v$ cycles, with no pure $u$
cycles. Write $\tau,\nu$ for its first returns on the respective
rows. For a permutation on indices use subscripts $U,V$ to act
only on the indicated row. Define
$$
 A(u_i)=v_i,\quad A(v_i)=u_{\nu\tau i},\quad
 E=A\rho_0^{-1},\quad J=\prod_i (v_i\ u_{\nu\tau i}).
$$
Let $b$ count the orbits of $J,E$.

Choose any $\pi$ on the indices with $m-c(\pi)=d$ such that
$\rho=\pi_V\rho_0$ has just $r$ cycles, all mixed. In a shortest
transposition factorization each step must join two current cycles.
The mixed cycles stay separate and every step inserts a pure cycle
into another cycle. Thus the new first returns are $\tau,\pi\nu$.
The new counterpart of $E$ is $\pi_U E\pi_V^{-1}$, conjugate to
$PE$ for
$$
              P=\pi_U\pi_V^{-1}.
$$
Let $l$ count the orbits of $P,E$.

Write $G_0$ for the presentation $\rho_0(u_i)=u_i v_i$,
$\rho_0(v_i)=v_i$ for all $i$. Test
$$
                 G_0/\langle\!\langle v_i=v_{\pi i}\rangle\!\rangle=1 .
                                                               \tag{1}
$$
This is exactly the group of $\rho$. At one transposition the
two exchanged targets are $v$ letters and at least one of them
lies in a pure cycle. The old $v$ equations on that pure cycle,
excluding the arrow to the exchanged target, still identify every
letter there to that target. Its redirected arrow therefore
identifies the two targets. With this equality the other redirected
equation is the old one. Along a shortest factorization these
equalities generate precisely the identifications within each
$\pi$ cycle, since the transpositions in each such cycle form a tree.
This argument takes place in the full group.

Assume (1) and connectivity under $\rho$ and the pairs $u_i,v_i$.
Make a bipartite multigraph $T$ on the $b$ and $l$ orbits, one
edge for each cycle of $E$ joining its containing orbits. Then
the rejoining gives a sphere action if and only if
$$
 \begin{aligned}
              c(E)&=m+2b-r-2d,\\
         c(E)+c(PE)&=2d+2l,\\
                    T&\text{ is a tree}.                       \tag{2}
 \end{aligned}
$$
In particular the first equality can be imposed before choosing
$\pi$. Both orbits and the lengths of the $E$ cycles are unrestricted.
The same result applies when cutting a passing permutation at
any selection of internal gaps of its $v$ lists. Within each cut
list split off every segment except the last into a pure cycle.
The permutation on the initial letters of the segments in their
old order restores that list, using one transposition per cut.

## Proof by permutation orbits

Put $Q=\rho_0\tau_U^{-1}$. Each $u_j$ in $Q$ is followed by
the list of $v$ letters immediately preceding $u_j$ in $\rho_0$,
then back to $u_j$. Pure $v$ cycles are unchanged. Hence
$$
               JE=\nu_U Q^{-1},\qquad c(JE)=r+2d.
$$
Indeed $JA$ acts by $\nu\tau$ on the first row and fixes the
second. The first return of $JE$ to $u$ is $\nu$ with $r+d$
cycles, and there are $d$ more pure cycles.

We check that $T$ is connected. Apply the same definitions to
the final permutation, writing $J',E'$ for its two permutations.
Each orbit of $J,E,P$ is preserved by $J',E'$ since it is
preserved separately by $\pi_U$ and $\pi_V$ and
$J'=\pi_U J\pi_U^{-1}$. To see transitivity of $J',E'$, let
$z_i$ label the orbit of $u_i$. By the first-return calculation
$z_{\pi\nu i}=z_i$, and $v_i$ is in orbit $z_{\tau i}$ by $J'$.
For $v_i$ followed in $\rho$ by a run of $v$ letters and then
$u_j$, the reversed list in $J'E'$ shows $z_{\tau i}=z_j$.

Take a free letter for each orbit of $J',E'$, so
$z_i$ now denotes such a letter. Put $y_i=z_j$ using any $v_j$
on the $\rho$ cycle of $u_i$. Then
$$
                   u_i=y_i^{-1}z_i,\qquad
                   v_i=z_i^{-1}z_{\tau i}
$$
satisfy the relations. In fact, along a list preceding $u_h$
the values of the $v_j$ are all $y_h^{-1}z_h$, and the value of
$u_i v_i$ is $y_{\tau i}^{-1}z_{\tau i}$. By (1) all values
are one. Thus $z_i=z_{\tau i}=y_i$, and by connectivity every
$z_i$ is the same. This proves the desired transitivity.

For permutations $S,D$ on $n$ sites with $a$ joint orbits, put
$$
       g(S,D)=(n+2a-c(S)-c(D)-c(SD))/2.
$$
This is a nonnegative integer. In building $SD$ by transpositions
of a shortest expression for $D$ starting from $S$, at least
$c(S)-a$ steps must join previously distinct components, each
joining two cycles. The remaining steps can add at most one
cycle each. The same proof applies within each orbit.

Here $c(J)=m$, $c(P)=2(m-d)$ and $T$ has $c(E)$ edges. Thus
$$
 \frac{m+2-r-c(E')}{2}
  =g(J,E)+g(P,E)+\big(c(E)-b-l+1\big).
$$
The last term is nonnegative by connectivity of $T$. Each term
must vanish separately for the Nielsen equality. This proves (2).

## Counting at fixed cut data

If $b=1$, $T$ being a tree forces $l=c(E)$. Thus $P$ preserves
each $E$ cycle, and on it $P^{-1}$ is a prefix of that cycle
in transposition length by the second equality of (2).
There are at most $4^{2m}$ possibilities for $P$, hence also
for $\pi$, even allowing the new assignments to different
fibres. More generally on any fixed cut data choose $b-1$
transpositions in a shortest expression for $P$ which connect
the $E$ cycles in each $P,E$ orbit as a spanning tree. Such a
choice exists since $c(E)-l=b-1$. Move these factors to the
right in their original relative order, conjugating only
the factors they pass. Their product $D$ then satisfies
$c(DE)=l$. The remaining $2d-b+1$ steps must each increase
the cycle count by one. Hence $(PD^{-1})^{-1}$ is a prefix of
$DE$, giving at most
$$
                   (2m)^{2(b-1)}4^{2m}
$$
choices in total. A lower construction based on a fixed cut
permutation therefore needs $b$ growing faster than $m/\log m$
along the sequence giving unbounded rates.

[Verifier of the two cycle defects, tree term and added group relations](verify_cutting_nielsen_fibres.py)
