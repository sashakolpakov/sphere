# Two interval orders and a return-word presentation in the mother group

Fix a circularly ordered set of \(N\) integer sites. Cut it into consecutive intervals \(I_i\), \(0\le i<k\), of positive lengths \(n_i\). Make a second circular partition into intervals \(J_j\) in their numerical order, with \(|J_{\pi i}|=n_i\); its origin may be anywhere. Define \(K\) by translating \(I_i\) in order onto \(J_{\pi i}\), without an internal cyclic shift. The input permutation \(\pi\) describes how the interval names match. Normalize \(\pi(0)=0\) by rotating the target names.

Suppose \(K\) is one full cycle. Let \(b_j\) be the starting site of \(J_j\) and suppose its first return under \(K\) to the set of all such sites is \(b_{j-1}\), with subscripts modulo \(k\). Starting at \(b_j\), read the names of the source intervals under successive \(K\)-steps up to, and excluding, the next marked site. Denote the resulting positive word by \(r_j\). On \(2N\) sites of the [eight-word wheel](eight-wheel-words-for-the-mother-group-sphere-count.md), the full quotient of the point stabilizer by the native returns is exactly
\[
                     \langle t_0,\ldots,t_{k-1}\mid r_0,\ldots,r_{k-1}\rangle.
\]
Each passing order gives an unmarked sphere with \(16N\) tetrahedra. A counted sphere has at most \(48k\) readings as distinct normalized orders in this construction. In particular, if \(H(k,M)\) different normalized orders have a passing witness of width at most \(M\), some \(k\le N\le M\) satisfies
\[
                        S_{16N}\ge \frac{H(k,M)}{48kM}.
\]
Thus factorially many orders at width \(o(k\log k)\) would suffice without suppressing any sites.

## Wheel rows and exact quotient

Take one root copy of the \(N\) sites. For each target interval take a separate private packet \(P_j\) of its length. Let \(f\) advance the root by one and rotate each private packet backwards by one. The involution \(s_A\) pairs the root interval \(J_j\) with \(P_j\) in their respective linear orders; \(s\) pairs \(I_i\) with \(P_{\pi i}\) in their linear orders. Let \(g\) move each marked root site \(b_j\) to \(b_{j-1}\), fixing all other sites. Put \(A=s_Ag, C=fA, B=A^{-1}s\).

The pair \(A,C\) is transitive. The cycles of \(A\) consist of one cycle through the two banks at all target starts and \(N-k\) digons. Every \(C\)-cycle is a digon: two consecutive steps return a nonstart root site to itself, while a target start first moves to the preceding target start and the second step compensates. Together with the \(k+1\) cycles of \(f\) this gives \(c(A)+c(C)+c(f)=2N+2\). Fix any [common full clock](spanning-trees-count-the-common-clocks-in-two-packet-actions.md) above this planar pair and use it as the wheel generator \(L\).

The first two positive systems \(W(AB),W(CB)\) are \(W(s),W(fs)\). As in the [three-site repair](three-site-repair-for-overlapping-cyclic-channel-returns.md#the-stabilizer-before-the-repair), their group is free on the private packet potentials. Specifically, \((fs)^2\) cycles through the source starts on the root and fixes every other root site, yielding \(c(s)+c(fs)+c(f)=N+(N-k+1)+(k+1)=2N+2\). The pair connects every packet. The root letter in \(I_i\) is \(t_i\); all private letters in \(P_{\pi i}\) are \(t_i^{-1}\).

On the root, \(B=g^{-1}K\). Its cycles are precisely the \(k\) arcs specified by the first-return hypothesis and their words are the \(r_j\). On private sites the unmodified comparison \(s_A\) transfers \(B\) to \(K^{-1}\) on the root. A private site corresponding to \(y\) in \(J_{\pi i}\) emits \(t_i^{-1}\), the inverse of the source name at \(K^{-1}y\). Thus the one private cycle reads the cyclic inverse of the concatenation of all \(r_j\) in return order. It adds no relation. This proves the presentation formula.

## Recovering the order

The wheel rows give \(s=AB\) and \(f=CA^{-1}\). For \(k\ge2\) the root is the unique \(f\)-cycle of length \(N\). Label each root site \(x\) by the private \(f\)-cycle containing \(s(x)\). Its maximal constant runs around the root are the \(I_i\) in circular order. Label \(x\) a second way by the private cycle containing \(A(fx)\). The constant runs for this labelling are the \(J_j\): the exceptional move of a target start to the previous start transfers the boundary label back one site. Both lists therefore have the same identifiable private packet names. Choosing which source interval is numbered 0 fixes the target origin by \(\pi(0)=0\). This gives at most \(k\) normalized orders per simultaneous-conjugacy class. The fixed wheel recovers a passing class from its unmarked sphere with at most 48 coloured-shore readings, independently of the permutation image.

## The cut permutation

For the full root rotation \(Z\) and the numerical packet shift \(e:i\mapsto i+1\), the permutation \(K^{-1}ZKZ^{-1}\) fixes all sites outside the source starts. On those starts it is
\[
                             \pi^{-1}e\pi e^{-1}.
\]
Indeed both \(K\) and \(ZKZ^{-1}\) transport an interior site to the same target. At the start of \(I_i\), the latter first uses the end of \(I_{i-1}\), crosses to the end of \(J_{\pi(i-1)}\), and advances to the next target start. This identity does not use the return-order hypothesis. For instance the usual genus of the square permutation pair \(Z,K\) is \(1+(k-c(\pi^{-1}e\pi e^{-1}))/2\), with the same value for any positive witnessing lengths. This statistic alone does not check normal generation of the wheel.

The [exact regression](verify_two_interval_orders_in_the_wheel.py) finds a passing witness for every one of the 120 normalized orders on six packets using lengths at most three and total width at most fourteen. It checks the positive arc-word presentation and the independently traced eight native Schreier words and verifies the packet decoder. In the search with each length at most three the first successful widths, in order of increasing total width, have counts \(1,6,21,38,35,12,6,1\) at widths \(6,7,8,9,10,11,12,14\), respectively. There is no uniform width bound for arbitrary orders in this argument.
