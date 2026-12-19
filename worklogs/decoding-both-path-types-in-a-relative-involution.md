# Decoding both path types and the eight-site circuits of a relative involution

Use the [cubic mother](universal-extensions-of-one-symmetric-action-in-the-cubic-mother.md) $\Lambda=S_3*_{C_2}S_3$. Fix $Y,Z$ on $n$ names with $Y^2=1$ and **any** numerical extension $Q^2=YQZ$. Count extensions
$$
             K=Q\pi,\qquad K^2=YKZ,\qquad \pi^2=1
$$
for which the stabilizer quotient $G_K=\langle x_i\mid x_i x_{Ki}=x_{Zi}\rangle$ has no nonzero character to $\mathbb F_2$. This is necessary for normal generation. We make no rank assumption on the reference $Q$.

Use [the two matchings and their path types](relative-involutions-over-a-passing-cubic-extension.md). Namely $A=Z^{-1}Q$, $C=Z^{-1}\pi Z$, both involutions, and
$$
      \pi=(AC)^2,\qquad A'=A\pi=CAC,\qquad K=ZA'.
$$
On the support of $\pi$, the alternating diagram of $A,C$ consists of $h$ paths on four sites with $C$-fixed ends, $a$ paths on four sites with $A$-fixed ends, and $t$ circuits on eight sites. The letters $h,a,t$ count components. All other sites are fixed by $\pi$.

**Theorem.** At these counts the number of extensions is at most
$$
    \exp(O(n))\,d!,\qquad
    d=\min\left\{2t+a,\ t+h,\ t+\left\lfloor (a+h)/2\right\rfloor\right\}
       \ \le\ \lfloor n/8\rfloor .                                  \tag{1}
$$
The same factorial bound with $\lfloor n/8\rfloor$ holds on summing over the counts. In particular a superexponential family within this comparison must have $t+\min(a,h)=\omega(n/\log n)$ along any sequence on which its normalized logarithm tends to infinity.

Indeed $C$ moves two fewer sites than $\pi$ on each path of the first type, and the same number on every other active component. Since they are conjugate, exactly $2h$ sites outside the support of $\pi$ are moved by $C$. Thus
$$
                         n\ge 4a+6h+8t .
$$
In particular $8t+4(a+h)\le n$.

## One missing character

Mark site types including inner and outer sites of paths, at constant bit cost per site. The names of the components are **not** sent. A supplied list of $r$ disjoint pairs costs at most $2^{O(n)}r!$ choices by giving the ends as two subsets and then a bijection. A bounded number of lists of total size $d$ therefore costs at most $2^{O(n)}d!$ choices.

Keep partial involutions $\pi,C$, installing both directions at once. Initially install every fixed site of $\pi$. Use all the following implications in a fixed order until they stop.

* A $C$-edge is exactly a $\pi$-edge transported back by $Z$. Install either from the other. Include fixed sites in this rule.
* Translate installed $\pi$-edges by $A$, since $A\pi=\pi A$. Use $CA=A\pi C$ and $CAC=A\pi$ in both directions, installing any one missing step when the other steps and endpoints are known. For example $Ci=j$ and $\pi j$ known give $C(Ai)=A\pi j$. Two successive $C$ steps separated by $A$ give a $\pi$ value.
* On a path with $C$-fixed ends install those fixed sites. On its inner sites $\pi=C$, so either entry gives the other.
* On a path with $A$-fixed ends install $\pi=A$ on its inner pair. The two outer sites form a $\pi$-pair. If $i,Ai$ are the inner sites, then $\pi(Ci)=C(Ai)$, by commutation of $C$ and $\pi$. Any two of the three edges $i\leftrightarrow Ci$, $Ai\leftrightarrow C(Ai)$ and $Ci\leftrightarrow C(Ai)$ supply the third when incident as indicated.

Every implication is true in the given extension. At any closure write
$$
          u_i=\mathbf1_{\pi i\ {\rm unknown}},\qquad
          v_i=\mathbf1_{Ci\ {\rm unknown}}=u_{Zi}.
$$
Since installation works in both directions, $u$ is constant on $\pi$-pairs and $v$ on $C$-pairs. We seek
$$
                        u_i=v_i+v_{A'i}\pmod 2.                    \tag{2}
$$
This is the character equation $u_i+u_{Ki}=u_{Zi}$ for the **target** extension. If (2) holds everywhere then every value is installed.

On any component with all $\pi$ known, $CA=A\pi C$ and $CAC=A\pi$ show that $v_i=v_{Ai}=v_{A'i}$ there. For the second equality, if $Ci$ is known, $C(A'i)=ACi$ is known. On a path with $C$-fixed ends, $u$ is constant on the whole path since $A,\pi$ together act transitively. The inner sites have $v=u$ and the ends have $v=0$. As $A'$ exchanges inner and outer sites, (2) holds.

On a path with $A$-fixed ends, assume the outer $\pi$-pair is unknown. At least one $C$-edge is unknown. When exactly one is unknown, (2) holds since $A'$ fixes the inner sites and exchanges the two outer sites. The only exception here is when **both** $C$-edges and the outer pair are unknown. One supplied $C$-edge removes this exception permanently.

## Paying for the smaller set of paths

First send $\pi$ on the eight-site circuits. Each circuit needs only two pairs because $A$ gives the other two. Close the implications. Suppose there are $b$ exceptional paths with $A$-fixed ends. There are at most $a$ of them. To see $b\le h$, sum $u-v$ over all sites as integers. This sum is zero because $v_i=u_{Zi}$. A component where all $\pi$ are known contributes at most zero. A path with $C$-fixed ends contributes at most two. An exceptional path contributes $2-4=-2$, and all remaining paths contribute at most zero. This proves the bound.

Send one $C$-edge per exception and close again. No exception can be created by adding information. Now (2) holds everywhere. This proves the first estimate in (1), with $2t+\min(a,h)$ pairs.

## One pair per eight-site circuit

Here is the local rule for the other estimate. At an eight-site circuit, $\pi$ exchanges opposite sites. Its four pairs come in two sets of two under translation by $A$. Supplying one pair installs one such set. If at least one set is installed and at least one $C$-edge is known, then (2) holds at closure.

To verify this, number the sites $0,\ldots,7$ around the true circuit, with $A$ pairing $01,23,45,67$ and $C$ pairing $12,34,56,70$. Assume the installed $\pi$-pairs are $04,15$. If one more is known, all are known. Otherwise knowing $12$ forces $34$ by $C A C(1)=A\pi(1)=4$, and conversely. Likewise $56,70$ are known together. They cannot all be known, since $CAC$ would then supply all of $\pi$. Rotating by four if necessary, exactly $12,34$ are known. Now $v$ vanishes on $1,2,3,4$ and is one on $5,6,7,0$. The pairs of $A'$ are $05,14,27,36$, so $v_i+v_{A'i}$ is one exactly on $2,3,6,7$, the unknown $\pi$ sites.

For this second encoding send just one arbitrary $\pi$-pair on each eight-site circuit. Close the implications, and let $e$ count circuits where only one set of $\pi$-pairs is known and **no** $C$-edge is known. There are four unknown $\pi$ sites and eight unknown $C$ sites there, contributing $-4$ to the integer sum of $u-v$. A circuit with just one set of $\pi$-pairs known and some $C$-edge known contributes zero by the local calculation. A fully installed $\pi$ contributes at most zero.

If $b$ paths with $A$-fixed ends are exceptional at this closure, summing as before gives
$$
                     b+2e\le h,\qquad b\le a .
$$
Send one $C$-edge on each of these $b+e$ components and close again. The local calculation applies on every eight-site circuit, and no path exception remains. The character (2) now proves full recovery. The extra cost satisfies
$$
                b+e\le h,\qquad 2(b+e)\le a+h .
$$
Together the two encodings prove (1). No labelling of any circuit or path by its component number is needed.

This counts comparisons with one fixed numerical root. The [universal symmetric action](universal-extensions-of-one-symmetric-action-in-the-cubic-mother.md) allows $Y$ involutive, but does not impose $\pi^2=1$ relative to one reference.

[Recovery and character checks](verify_both_relative_path_types.py)
