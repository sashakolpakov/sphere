# Independently periodic involution phases in the moving braid test

Take a set of \(M\) indices. Fix an involution \(s\), a commuting seam permutation \(B\), and successive comparator phases \(a_1,\ldots,a_t\), all involutions. Phase \(a_j\) occurs \(k_j\ge2\) times, with
\[
                       (s a_j)^{2^{k_j}-1}=1 .
\]
Use \(K=\sum_j k_j\) layers. The permutation \(y\) advances a layer keeping the index, with seam \(B\); the permutation \(x\) acts on each layer by its current involution. At each block start with \(s_0=s\) and set \(s_{u+1}=s_u a_j s_u\). Then \(s_u=(sa_j)^{2^u} a_j\) in ordinary rightmost-first notation, so \(s_{k_j}=s\). The comparator in the [moving braid test](two-permutations-and-the-moving-braid-relator.md) on layer \(u\) is \(s_u s_{u+1}s_u=a_j\); \(B\) commutes with the reset \(s\) at the seam. Thus independently chosen periodic preimages can use noncommuting comparator phases.

With any comparison components, these packets yield at most exponentially many unlabelled finite-residual registrations in their number \(KM\) of sheets. The all-even case has an explicit free quotient from the incidence graph of the phases and the seam. The odd case forces a tree of planar maps on the original indices.

## The triangular group on the reset edges

The planar connected case has the exact triangular relations of the braid test. Write \(E_i\) for the generator at site \(i\) in one layer. The next layer tuple is
\[
                    (D_{s_u}E)_i=E_i E_{s_ui}^{-1}.
\]
Start immediately after applying the reset \(D_s\). Its output is indexed by oriented \(s\)-pairs, with opposite entries inverse and fixed entries one. Over a whole circuit the resulting tuple must return to its \(B\)-transport. This gives an exact presentation on the reset pairs. Indeed all intervening layer tuples have their own explicit elimination from the triangular equations; when the final \(D_s\) is applied it commutes with transport by \(B\).

In each \(\langle s,a_j\rangle\)-component the two matchings form an alternating path or cycle. On a cycle of \(2n\) sites, orient its \(n\) reset edges in the direction of a circuit and write their successive letters as \(x_i\) (indices modulo \(n\)). Here \(n\mid 2^{k_j}-1\), including a common edge with \(n=1\). Choose two shores with \(a_j\) matching like indices across and \(s\) matching index \(i\) to \(i-1\) across. Then \(s_u\) matches index \(i\) to \(i-2^u\). At the first further difference the positive entries read \(x_i x_{i-1}\). At each further step the word joins the previous interval to the equally long interval immediately preceding it. At the block end the output is
\[
             x_i x_{i-1}\cdots x_{i-2^{k_j}+1}
               =(x_i x_{i-1}\cdots x_{i-n+1})^{(2^{k_j}-1)/n}x_i.
\]
On a path the folded version of the circular calculation gives the identity update. Explicitly use the regular alternating \(2n\)-cycle of the two involutions acting on that \(n\)-site path and project its vertices to their sites. Each reset arrow projects to its oriented letter or to one at a fixed site. The circuit product projects to the identity because a closed walk in a path retraces every edge, and the non-reset matching edges carry the identity. This argument covers isolated sites.

Let \(\ell\) be the number of reset pairs and \(f=M-2\ell\) its number of fixed sites. Let \(\rho\) be the induced permutation of the \(\ell\) pairs, with the additional signs describing their orientations, and \(\kappa\) the action on fixed sites. Write \(c_+\) and \(c_-\) for the counts of signed \(\rho\)-cycles with positive and negative total sign. Then
\[
                |B|=2|\rho|+c_-+|\kappa|,\qquad
                c_+=\ell-|\rho|-c_- .
\]
A cyclic phase component contributes one rank-one update in abelianization, since all its oriented entries acquire a multiple of the same circuit sum. Path components give the identity. Let \(C\) be the number of cyclic components summed over the blocks. The common kernel of these \(C\) signed sums inside the \(c_+\)-dimensional space fixed by the signed seam gives
\[
                  b_1(\text{triangular group})\ge c_+-C .
\]

## Counting the panel incidence

Make one vertex for every unordered reset orbit (a pair or singleton), one for each phase component and one for each orbit of \(B\) on unordered reset orbits. Join a phase or seam vertex to each reset orbit it contains. Transitivity makes this incidence graph connected. A cyclic phase component with \(n\) reset pairs costs \(n-1\) joins to connect them, and an odd path component with \(n\) reset pairs and one fixed site costs \(n\). Thus its excess in edges over a spanning tree is
\[
              E=t\ell-C+|\rho|+|\kappa|-(\ell+f-1).
\]
The construction preserves the two names and their original linear-degree transfer; the incidence calculation takes place on the indices.

Let \(W\) be the seam-free comparator transport across the \(K\) successive phases, a product of those \(a_j\) with odd \(k_j\). Their lengths in transpositions are all \(\ell\), as every phase is conjugate to the reset. The seam-corrected return has cycle count \(c(WB^{-1})\), after a choice of circuit orientation. Connected planar Euler characteristic gives
\[
                  |B|+|WB^{-1}|=2M-K\ell-2 .
\]
Using \(|B|-|WB^{-1}|\le |W|\le\ell\,\#\{j:k_j\text{ odd}\}\) in the excess formula yields
\[
              0\le E\le c_+-C+
                     \left(t-\sum_j\lfloor k_j/2\rfloor\right)\ell
                 \le b_1(\text{triangular group}).
\]
In particular a finite residual forces \(E=0\). If \(\ell>0\), each block then has length two or three.

When all blocks are even the original stabilizer group surjects onto \(F_E\), without any connected-comparison or genus assumption. In the actual layered Schreier graph send each site to its reset orbit. Send each horizontal \(x\)-arrow through its phase-component vertex to the destination orbit. Within one reset orbit its path cancels. Send ordinary layer advances to the constant path and seam advances through their \(B\)-orbit vertex. All \(x\) and \(y\) first returns close trivially in the incidence graph. The three \(x\)-arrows in a conjugated comparison turn project to a path inside one phase star, and so read its two-edge route for \(a_j\). At a seam the middle reset has zero path, and the two opposing seam steps cancel since \(B\) commutes with \(s\). On a full lap of the comparison each even block returns to its starting index inside its own star. Only the seam remains, and its complete first returns again close trivially. Conversely \(s\) and \(sas\) are available in each block and generate its two matching actions. They therefore lift all routes between reset orbits through the phase star, since a reset can adjust the chosen end in an unordered pair at zero voltage. The seam similarly generates its orbit routes. This proves the surjection for the full native relations.

If \(E=0\) the incidence is a tree. At each phase vertex specify an alternating path or cycle with its rooted incidences and orientations; at a seam vertex specify its cyclic order and orientation changes on pair orbits. At each reset vertex the phase slots are in their named chronological order, followed by the seam slot. Rooted ordered trees have exponential inventory in their number of incidences, and these additional local choices have total logarithm \(O(KM)\). Matching the one or two endpoints across an incidence takes at most one bit. The block lengths can be specified as a composition of \(K\). This reconstructs the named generators up to site conjugacy with at most \(\exp(O(KM))\) choices. In particular the available large unordered phase-pair counts cannot give a superexponential sphere subfamily under the stated hypotheses.

## Arbitrary comparison components and odd blocks

The same exponential inventory holds for every independently periodic packet above with finite native residual, allowing arbitrary components or genera in the comparison. Two further counts handle the odd blocks.

After filling the \(x\) and \(y\) returns in the original action, the rank is \(KM+1-c(x)-c(y)=K\ell+1-c(B)\). Each complete braid return gives at most one relation and there are \(c(WB^{-1})\) of them. Finite native residual therefore requires
\[
                         K\ell+1\le c(B)+c(WB^{-1}).
\]
For \(\ell>0\), remove from the seam cycles all sites fixed by \(s\) and by every \(a_j\). No entire \(B\)-cycle consists of these sites, by transitivity. Bypassing them preserves both cycle counts on the right since \(W\) fixes each removed site. The remaining \(s\)-fixed sites belong to nontrivial alternating path components in some phase. If \(p_j\) denotes the smallest prime divisor of \(2^{k_j}-1\), such a component has at least \((p_j-1)/2\) reset pairs and only one reset-fixed site. Thus the remaining number of sites is at most \(2\ell+\sum_j 2\ell/(p_j-1)\). The cycle counts are at most that number each, giving
\[
                            \sum_j\left(k_j-\frac4{p_j-1}\right)<4.
\]
Every term is nonnegative. A length-three block contributes \(7/3\). For any odd block, \(p_j\ge7\) since neither 3 nor 5 divides \(2^{k_j}-1\) at odd exponent. Therefore at most one odd block occurs, its length is three, and every other block has length two (an even block of length four or more contributes at least two). With \(\ell=0\), the phase data are trivial and transitivity leaves only one seam cycle.

Write \(K=3+2e\) in this remaining case and denote the odd phase by \(a\). Then \(W=a\). On the original \(M\) indices take the rotation pair \((a,B^{-1})\), with \(q\) orbit components and total genus \(g\). Its Euler identity gives \(c(B)+c(aB^{-1})=\ell+2q-2g\). The displayed rank bound implies \(q\ge(e+1)\ell+1+g\). On the other hand, the reset and the \(e\) even phases supply exactly \((e+1)\ell\) transpositions. Together with \(a,B\) they generate a transitive action: they include, up to conjugation inside a phase, all index moves of the original \(x,y\) action. Joining the \(q\) components therefore requires \(q-1\le(e+1)\ell\). Consequently all the rotation components are planar, and *every one* of the reset and even-phase transpositions is an edge of a tree connecting those components. A rooted planar map for each component, its local used transposition slots in chronological order at each site, and the ordered connecting tree recover the named generators up to sheet conjugacy in \(\exp(O(KM))\) choices.

The [checker](verify_periodic_braid_panels.py) tests the free interval words for every path or cycle length dividing \(2^k-1\) at \(k=2,3,4\), and checks the phase permutations and relevant rank bounds against the original first-return group on 154 transitive layered inputs.
