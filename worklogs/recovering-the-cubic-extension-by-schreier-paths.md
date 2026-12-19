# Recovering the cubic extension by Schreier paths

Use the [index-six chart in the cubic mother](universal-extensions-of-one-symmetric-action-in-the-cubic-mother.md). Fix the two permutations $Y,Z$ on $[n]$ and count extensions $K$ satisfying
$$
                   K^2=YKZ.
$$
Use column permutation matrices acting on the left, identified with the permutations. The native abelian row at $t$, written as a column, is
$$
                 A e_t=e_t+e_{Kt}-e_{Zt},\qquad A=I+K-Z.
$$
The counting argument works even without transitivity, the cycle sum or the final group test. In the universal chart it bounds the number of possible images of the missing generator $t$ over one fixed image of $P$.

## An adaptive row bound

Allow $s$ arbitrary initial values of $K$. A certificate orders the remaining names $i$ in such a way that, with $D$ the set of earlier names including the seeds, one has
$$
          Aa=\lambda e_i+h,\qquad
          \lambda\ne0,\quad \operatorname{supp}h\subseteq D .
$$
The field and the vector $a$ may be chosen afresh each time. Charge $r_i$ for the number of distinct rows used at this step. Rows supported entirely on $D$ can be omitted by changing $h$. If $\sum r_i\le R$, the number of possible extensions is at most
$$
                          s!\exp(O(n+R)).                               \tag{1}
$$
In particular an arbitrary mixture of long and short cancellations with bounded **average** row cost gives an exponential bound when $s=O(n/\log(2n))$. An expression killing the next letter in the quotient by earlier letters gives such a certificate by abelianization. Repeated uses of a selected relator, conjugating words and coefficient sizes cost nothing.

The support conclusion is a specialization of the [adaptive peripheral support count](../adaptive-peripheral-support-count.md). Here is a direct proof in the Schreier graph of the fixed permutations, with a further version charging shared path instructions.

Indeed
$$
              (K-I)Aa=(Y-I)KZa+(Z-I)a .                                \tag{2}
$$
Before cancellation each column is the circuit with steps $K,K,Y^{-1},K^{-1},Z^{-1}$, in traversal order. Give an arrow of weight $u$ boundary $u(e_{\rm head}-e_{\rm tail})$. On the right of (2) take the $Y$ and $Z$ arrows with weights $KZa$ and $a$. Subtract the $K$ arrows of weights $h$. The boundary is now $\lambda(e_{Ki}-e_i)$. There are at most $2r_i+3r_i$ arrows of nonzero weight, since $h$ is supported on earlier names occurring in the selected rows. All their arrows are available from $Y,Z$ and the earlier part of $K$.

If $Ki\ne i$, the two endpoints must be in the same undirected component, since total boundary on each component vanishes. When $Ki=i$ use the empty path. Thus $Ki$ can be read from $i$ by a word of length at most $5r_i$ in the six steps $Y^{\pm1},Z^{\pm1},K^{\pm1}$ using only earlier $K$ arrows in either direction. No coefficients need be recovered.

Mark the domains and images of the seeds by two subsets and give their bijection in $s!$ choices. Give the words in ordinary name order, with separators. The decoder starts with the partial bijection on the seeds. It tries the word at each outstanding name, suspending a read at an unavailable $K$ or $K^{-1}$ step. Any complete read is correct by induction, as extensions of a partial bijection preserve every defined forward and reverse step. The earliest outstanding name in the witness order always has a complete read. This proves (1) without recording the witness order.

## Direct triangular cancellations

For the pure one-row process there is a sharper shortcut. Mark the two subsets
$$
           U=\{i:Ki=Zi\},\qquad V=\{Ki:Zi=i\}.
$$
The equation gives $Kj=Yj$ on $V$. In the native presentation $x_i x_{Ki}=x_{Zi}$, the letters at all marked names are pinned to one. If two of $i,Ki,Zi$ are known, the third assignment is forced. When $i$ and $Ki$ are known, use $K(Zi)=Y^{-1}K(Ki)$. When $i$ and $Zi$ are known, $Ki$ itself is known as a name and $K(Ki)=Y K(Zi)$. Finally, when $Ki$ and $Zi$ are known but $i$ is missing, calculate $j=K^{-1}(Y K(Zi))$ in the partial table and put $Ki=j$. For this last instruction the row index $i$ is tried over all names. Whenever the lookup succeeds it is correct by injectivity.

Consequently all extensions obtained by these initial pins and iterated two-out-of-three closure number at most $4^n$ for fixed $Y,Z$. The same proof allows extra seed assignments. Pins supplied only by more complicated products must be accounted for separately.

## Sharing long instructions

The decoder needs only executable words. They need not be shortest paths or belong to any particular support. Let $m=n-s>0$ and suppose a choice of words has distinct-word dictionary $\mathcal W$, with multiplicities $m_w$ and frequencies $p_w=m_w/m$. Put
$$
                  L=\sum_{w\in\mathcal W}(1+|w|),\qquad
                  H=-\sum_w p_w\log p_w .
$$
For all extensions admitting such words with $L+mH\le T$ the bound is
$$
                            s!\exp(O(n+T)).                             \tag{3}
$$
List the dictionary in lexicographic order with separators and give the multiplicities in unary. Assigning the dictionary indices in name order takes at most $m!/\prod m_w!\le\exp(mH)$ choices, by the multinomial theorem. The same partial-bijection decoder works. Thus even if a positive fraction of all steps use long paths, it suffices that their distinct words have linear total length and their empirical entropy is bounded. The dictionary may also give a word by concatenating runs, each recorded by its letter and a positive length in a self-delimiting binary code. Then each run of length $b$ costs $O(\log(1+b))$ in $L$.

No linear bound for either cost on all passing extensions follows from (2). Full rank ensures existence of the vectors, without controlling their supports or the path dictionary.
