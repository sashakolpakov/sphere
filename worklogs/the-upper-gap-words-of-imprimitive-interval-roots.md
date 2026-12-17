# Signed gap words for an imprimitive clock with several block cycles

Partition \(k\) numerically named blocks into cyclically ordered groups of size \(s\). Put \(L\) sites in each block and \(n=kL\). In each group, the clock \(P\) reads its \(s\) blocks at each of the \(L\) successive phases. The fixed clock \(D\) advances one phase within a block. Thus \(P^s=D\). At fixed \(s\ge2\) the number of possible block permutations is
\[
                 \frac{k!}{(k/s)!\,s^{k/s}}.
\]
The [width-three presentation](simultaneous-half-turn-returns-in-ordered-chunks.md) on \((1,D,P)\) permits omission of both copies of each \(D\) return. This leaves one additional product letter \(T_b\) per block. Normalize successive small-clock states and impose the noninitial small-clock comparisons. Its increment is \(T_b\) at the first site of block \(b\) and the identity at its other sites. We calculate the **actual upper return words** with these values. The phase comparisons in this statement are an algebraic substitution. Their simultaneous geometric realization with the upper returns requires a separate argument.

Assume the large-clock states read \(p_{b,t}=h_g^t u_b\) in group \(g\), with one \(u_b=1\) per group. For \(L=s+1\) there are \(s+1\) simultaneous upper curves in each group. Up to inversion and conjugacy their evaluated words are
\[
              h_g^s,\qquad T_bu_b^{-1}h_g u_b\quad(b\in g).
\]
Their total length is \(O(kL)\). One further \(h_g^L\) equation per group would therefore kill all the \(T_b,h_g\). This would allow both original small-clock cap sides to be open. The words above alone impose no relation on the \(u_b\).

## Alternating the two matchings on the upper gaps

Use \(6n\) alternating addresses \(E_i,O_i\) with \(0\le i<3n\). Write \(j=(x,r)\) for \(i=3x+r\). Let \(S\) be the numerical \(3n\)-cycle, \(C\) the \(6n\)-cycle, and \(p=U B^{-1}\) for the within-triple address shift \(U\) and block clock \(B=(1,D,P)\). The upper matching is \(\mu E_i=O_{pi}\). Between successive numerical addresses index each gap by its left end. Cutting the upper matching and contracting the bigons of its cap disks leaves one strip for each gap. The band at address \(a\) connects the gap after \(a\) to the gap after \(\mu a\) on one side of its strip and the gap before \(a\) to the gap before \(\mu a\) on the other. The spelling follows by reading the positive bank in reverse \(\mu\)-order and the negative bank in numerical order. At either gap-pair two parallel traversals differ by the upper bigon, whose word is one. The graph on gaps therefore has the two matchings \(\mu\) and \(C^{-1}\mu C\). The gap after the last address must finally be split into its two exterior pockets. This only opens the cycle containing that gap.

In the cyclic gap graph the alternating step on even addresses is \(\Theta=pSp\). Substituting \(p(x,0)=(x,1)\), \(p(x,1)=(D^{-1}x,2)\) and \(p(x,2)=(P^{-1}x,0)\) gives
\[
 \Theta|_0=P^{-1},\qquad \Theta|_1=C_nD^{-1},\qquad
 \Theta|_2=D^{-1}P^{-1}=P^{-(s+1)},
\]
where \(C_n\) is the numerical cycle on sites. The extreme gap at \(O_{(n-1,2)}\) lies on the orbit through \(E_{(D(n-1),1)}\). Thus opening the exterior pockets leaves every last-address orbit intact. The gap annuli of different such orbits have disjoint interiors. Each alternating step can use the two corresponding old edge strips with cap spokes at their sector endpoints, all at bounded cost.

A small-clock wrap at \(i=(bL,1)\) marks the \(\mu\)-edge at \(E_i\) and its shifted copy ending at \(E_{pi}\), where \(pi=(bL+L-1,2)\). Thus for one group of \(s\) blocks only the \(\gcd(s+1,L)\) last-address orbits can give independent binary counts of its wrap letters. For a single full \(P\) cycle take \(s=k\). Even if the two exterior pockets are identified, the one first-address orbit containing all beginning sites gives only the sum of the last-address rows. This bound includes upper paths of arbitrary length.

## The nonabelian spelling

Let \(X_i\) denote a positive generator increment at address \(i\). One choice of orientation reads \(X_i^{-1}X_{Spi}^{-1}\) on the alternating step. Indeed the first traversal uses the positive edge at \(\mu E_i\), inverse to \(X_i\). The second uses the positive edge at \(\mu E_{Spi}\) on its shifted side. On the last address put \(x'=D^{-1}P^{-1}x\), the next site in that orbit. The step reads
\[
                p_x^{-1}p_{Dx'}\,T_b^{-\epsilon}.
\]
Here \(\epsilon=1\) precisely when \(Dx'\) has phase zero, and \(b\) is its block. If \(\epsilon=0\) it is \(p_x^{-1}h_gp_{x'}\). At a wrap the ordinary \(h_g\) is replaced by \(h_g^{1-L}\) and the wrap letter is inserted.

For \(L=s+1\), each group contains \(s+1\) last-address orbits of exactly \(s\) steps. In \(P\)-order they are the positions modulo \(s+1\). The \(s\) successive last-phase sites in a group occupy different residues; they mark \(s\) of the orbits exactly once. The remaining orbit reads \(h_g^s\) up to a base-path conjugation. On an orbit with its one wrap at \(b\), the ordinary \(h_g\) exponents sum to \(s-L=-1\), and at the marked site \(p_{x'}=h_g^{L-1}u_b\). Cancelling consecutive potentials and starting the cyclic word there gives \(T_b^{-1}u_b^{-1}h_g^{-1}u_b\) up to rotation. This proves the formula in either orientation.

The [permutation verifier](verify_upper_gap_words_of_interval_roots.py) reconstructs the original upper cap disk sectors and reads their nonabelian words on the free symbols \(h_g,u_b,T_b\). It finds actual simultaneously disjoint upper paths giving all 219 specified conjugacy classes across 18 checked tables. An additional incidence test on six blocks in pairs of width three highlighted the joint constraint. Every checked short upper representative there coexists with the numerical-order cap and the noninitial upper comparisons. The chosen shifted lower comparison curves intersect each family of upper representatives. Thus this calculation does not establish the needed common filling or a sphere count.
