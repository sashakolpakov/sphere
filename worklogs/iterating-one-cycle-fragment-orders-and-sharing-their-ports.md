# Iterating the one-cycle sphere construction with unequal fragments

Let \(\widehat t_m(\sigma)\) be the size of a prepared ball with \(m\) disjoint strands realizing the permutation in its ordered end disks. At width \(j=2p\) place the sites \(x_i^0,x_i^1,y_i^0,y_i^1\) around the equator, in that order for \(i\in\mathbb Z/p\). The adjacent like-shore pairs are the initial length-two packets. The other equatorial edges are the matching. In the increasing order \(0,1,\ldots,2p-1\) on each shore its numerical action is the shift by minus one. A possible extra bank adjacency, or ear, joins the end of packet \(i\) to the start of packet \(i+1\). Draw any selected source ears north of the equator and any selected target ears south of it. The disk on each side has an outerplane drawing of linear size and capping costs \(O(j)\) tetrahedra. [Initial sphere and its inverse](restoring-contact-matchings-from-unordered-path-fragments.md#one-alternating-cycle-with-two-independent-banks-of-additional-adjacencies)

## Exact stock when both shores can choose their fragment lengths

Select \(d<p\) ears on one shore, leaving \(u=p-d\) fragments. The lengths are free to differ on the two shores. In the contracted circular order the other ears join the ends of consecutive fragments. Concatenate the fragments in an arbitrary order with either orientation. Call an assembly good when its interfragment joins use none of those other ears. The number of good assemblies for any fixed set of \(d\) ears is exactly
\[
 L_u=2^u u!\sum_{r=0}^{u-1}\frac{(-1/2)^r}{r!}.
\]
Indeed specifying \(r<u\) additional consecutive ears contracts them to independent oriented paths and gives \(2^{u-r}(u-r)!\) linear assemblies. Specifying all \(u\) is impossible on a line. Inclusion-exclusion gives the formula, including \(L_1=2\).

For any numerical permutation, the candidate source ears can be read by asking if the two targets of a numerical interpacket adjacency are an original target pair. Use the inverse permutation to apply the same test on the other shore. For a good assembly these tests find exactly the chosen ears. All initial pair edges and matching edges are known from the numerical input. When their union is one cycle, fixing the image of \(x_0^0\) at any one of its \(2p\) source vertices fixes the whole equatorial labelling: first follow its unique source-pair edge and then continue round the cycle. Thus every single-cycle input with exactly \(d_X,d_Y\) positive tests has exactly \(2p\) presentations across the selected ear sets and good assemblies. In particular the exact count is
\[
 \frac1{2p}\binom p{d_X} L_{p-d_X}\binom p{d_Y} L_{p-d_Y}.
\]
The total single-cycle stock is \((2^p p!)^2/(2p)\), by taking all possible shore orders and orientations on the initial pairs and dividing by the same framing count. Consequently the two test counts on a uniformly selected single-cycle input are **independent**. Their common mass function is
\[
 \Pr(D=d)=\frac{1}{2^d d!}\sum_{r=0}^{p-d-1}\frac{(-1/2)^r}{r!},
 \qquad 0\le d<p.
\]
In particular, for fixed \(d\) it tends to the Poisson mass of mean \(1/2\). At \(d\asymp j\log^*j/\log j\) each mass is \(\exp[-d\log d+O(d)]\). The population here counts numerical inputs. The chart with the two unregistered fragment lists alone can serve many such inputs.

## A uniform factor for prescribed smaller permutation stocks

For \(u\ge3\), consider a *fixed* order of the \(u\) fragments. Cut this list at each join between non-neighbours of the fragment cycle. Its resulting run lengths are \(l_1,\ldots,l_s\). Within each run the order follows one direction around the cycle, since an immediate change of direction would repeat the preceding fragment. Give each fragment its positive cyclic direction. On a forward run a forbidden ear occurs exactly at a pair of successive positive signs. On a backward run it occurs exactly at two negative signs. The number of good orientations for the prescribed order is therefore
\[
              \prod_{i=1}^s F_{l_i+2}\ \ge\ F_{u+2},
              \qquad F_0=0,\quad F_1=1 .
\]
For the inequality, in each run rename its prohibited sign as positive. All binary words avoiding two adjacent positives across the full length still qualify on its individual runs. A cyclically consecutive fragment order realizes equality.

Write \(u_X=p-d_X\) and \(u_Y=p-d_Y\). Choose arbitrary nonempty stocks of numerical permutations \(\mathcal A,\mathcal B\) of these respective widths, all with prepared port costs at most \(n_A,n_B\). Identify each fragment list with its cyclic order using a deterministic break at a missing ear, for instance the one of least index. Every pair of prescribed orders then yields the displayed number of good orientations on each shore. For \(u_X,u_Y\ge3\) this gives at least
\[
 \frac{\binom p{d_X}\binom p{d_Y} F_{u_X+2}F_{u_Y+2}}{2p}
               |\mathcal A|\,|\mathcal B|
                                                        \tag{1}
\]
distinct parent permutations admitting prepared ports at cost
\(n_A+n_B+Cj\). The factor \(2p\) bounds presentation multiplicity even on restricted order stocks. For the fixed rigid equal-ear template in the earlier construction, drop the two binomials and the denominator instead.

To see the physical cost directly, first put the two fragment orders into their canonical positions using their prepared ports cabled to the actual packet widths. On either end a half-turn in a packet disk reverses its sites when required. The canonical fragment order visits the actual site circle, up to a single cyclic shift fixing the chosen break. Join canonical source to canonical target by the old shift through a linear-size port and use the target registration backwards. The total number of terminal sites on each shore is \(j\). Cabling and mating cost \(O(j)\) and keep each old prepared interior once. [Coefficient-one cabling and composition](prepared-strands-for-composition-and-cabling.md)

## Binary orientations with fixed bounded leaves

Use the rigid run of ears on each shore. For even \(m\ge10\), let \(u\) be the largest even integer at most \(m/2-1\). Then \(u\ge4\), and each shore uses one or two ears. Stop at width below ten and put the identity permutation at every leaf. The resulting numerical matchings include at least
\[
       \exp\big((\log_2\varphi)j\log j-O(j)\big),
       \qquad \varphi=(1+\sqrt5)/2,
\]
at every even width \(j\). Their prepared ports have size \(O(j\log j)\).

Indeed, set \(m_0=j\) and use the displayed rule for \(m_{i+1}\) until the first stopped level \(D\). The loss at each halving is one or two, so \(j/2^i-4\le m_i\le j/2^i\) and \(D=\log_2 j+O(1)\). By rigidity the choices at all nodes can be recovered recursively. Each of the \(2^{s}\) child orders at level \(s\) admits at least \(F_{m_s+2}\ge\varphi^{m_s}\) good orientations in its parent. Their total logarithmic contribution is at least
\[
       (\log\varphi)\sum_{s=1}^D2^s m_s
        \ \ge\ (\log\varphi)(jD-O(2^D)).
\]
All internal meshes together cost \(O(jD)\) and the identity leaves together cost \(O(j)\).

Some members of this stock contain linearly many ordinary consecutive-value adjacencies. Take the same child order on both shores. Orient the source fragments alternately forward and backward, and give every target fragment the opposite orientation. These two words are always good. In a forward-to-backward join between two single-pair fragments \(i,k\), the successive source sites are \(x_i^1,x_k^1\). Their mates \(y_i^0,y_k^0\) are successive on the target because its two orientations are backward and forward. Of the \(\lfloor u/2\rfloor\) disjoint forward-to-backward joins at most one uses the unique longer fragment. This gives at least \(\lfloor u/2\rfloor-1\) successive source pairs with successive target values, for *every* common child order. A stock-wide registration can control the mean number of such adjacencies at the next step and recover the full leading factorial coefficient. [Affine registration and the factorial bound](factorial-contact-orders-from-binary-orientations-alone.md)

## How many levels can already be realized together?

For large even \(j\), let \(h=\log^*j\), \(\eta=h/\log j\) and \(D=\lfloor a/\eta\rfloor\) for a fixed \(a>0\). Define an even width \(m_0=j\) and take \(m_{i+1}\) to be the largest even integer at most \((1-\eta)m_i/2\). At each of the \(2^i\) nodes of width \(m_i\), use the rigid template with \(d_i=m_i/2-m_{i+1}\) ears on each bank and two independent children of width \(m_{i+1}\). For \(0\le i<D\) these parameters have \(1\le d_i<m_i/2\).

Inductively the numerical permutation at each node determines both child orders. One may use one good orientation per order, or take the Fibonacci factors above. Put arbitrary independent permutations on the \(2^D\) leaves. Up to an additive absolute error, \(m_i=j[(1-\eta)/2]^i\), since rounding down costs less than two and earlier errors contract by at least a factor of two. Thus \(2^D m_D=(e^{-a}+o(1))j\) and \(\log m_D=(1-o(1))\log j\), as \(2^D=j^{o(1)}\). Stirling's formula now yields
\[
  \log\big[(m_D!)^{2^D}\big]=(e^{-a}+o(1))j\log j .
\]
These are distinct numerical matchings enjoying **all \(D\) reductions simultaneously**. Their fully closed ports satisfy the definite estimate
\[
 \widehat t_j(\pi)\le \sum_{v\ {\rm leaf}}\widehat t_{m_D}(\pi_v)
             + C\sum_{i<D}2^i m_i
 \le \sum_{v\ {\rm leaf}}\widehat t_{m_D}(\pi_v)+Cj/\eta .
\]
Every gluing above the leaves therefore fits the iterated-log volume budget. The unrestricted leaf permutations in this population are still independent, and their existing binary routing bound adds \(O(j\log j)\). Exact counting of these outer levels does not establish the required estimate on the sum of the leaf volumes.

## Using a shared portion of the two child ports

There is also a geometric option for correlated orders. Suppose the two child permutations \(\alpha,\beta\), read numerical-to-canonical on both shores, contain the same pattern of size \(k\). Choose its two occurrences. Identify the \(k\) paired points and extend the two numerical orders to one common linear order on the \(u_X+u_Y-k\) points, preserving each child order. Interleave the two unshared subsequences arbitrarily in the gaps between shared points. Do the same independently for the two canonical orders. Agreement of the induced patterns makes this identification consistent. The result is a permutation \(\rho\) of width \(u_X+u_Y-k\) restricting to both orders. For any such amalgamation the prepared parent costs at most
\[
                              \widehat t(\rho)+O(j).
\]
Use one port for \(\rho\) with each strand cabled to the sum of the fragment lengths it carries. On a shared strand give the two shores consecutive, distinct subpackets at both ends. Stable binary separation puts each shore in its own interval at either end, preserving its actual relative order. Local packet half-turns implement the chosen orientations. On the canonical end, cap the two intervals with proper arcs effecting the canonical shift, in a ball of linear size. This can be made by treating the canonical shift port's two numerical end disks as subdisks of its boundary, putting them on one window with a lateral strip, and mating along that one disk. On the numerical end, present the two intervals on separate standard disks. A strand now goes in on the source and out on the target through different lanes of the one shared port. Bounded interface normalisation costs \(O(j)\). [Two-lane cap and rim charts](reversing-equal-cycles-in-prepared-permutation-ports.md#turning-both-lanes-of-a-matched-pair-back-to-the-same-numerical-bank)

Alternatively put the shared sites into a separate packet of each child by stable binary splits on the numerical and canonical ends. Route the common pattern \(\gamma\) using a single port with both shores cabled, and the two unshared restrictions \(\alpha',\beta'\) in separate ports. Inserting their original ordered intervals by stable interleavings and using the same cap gives
\[
                   \widehat t(\gamma)+\widehat t(\alpha')
                             +\widehat t(\beta')+O(j).
\]
In particular both independent unshared parts can be prescribed from further smaller stocks. For two unrestricted orders of equal width \(u\), requiring that their first \(k\) numerical sites have the same relative pattern on the canonical side gives exactly \((u!)^2/k!\) order pairs. This follows by choosing their common pattern, both canonical \(k\)-sets, and independently ordering the remaining sites. Thus the width savings and the cost in admitted input multiplicity can both be evaluated before any leaf estimate.

The [inventory verifier](verify_iterated_one_cycle_fragment_orders.py) checks the entire two-shore distribution on 18,834 single-cycle inputs through eight sites. It verifies the exact run-dependent orientation count on all 5,910 fragment orders of sizes three through seven and the guaranteed ordinary adjacencies in 11,820 alternating-sign branches.
