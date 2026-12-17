# A bounded facial-potential quotient on factorially many shifted rim registrations

Take even \\(k\\ge4\\). The active addresses \\(0,\\ldots,2k-1\\) form one cycle of \\(\\rho\\). There are also \\(k\\) fixed addresses \\(l_i=2k+i\\). For a permutation \\(\\pi\\) of \\(0,\\ldots,k-1\\), set \\(j_i=k+\\pi(i)\\) and take \\(\\tau\\) to be the product of the cycles \\((i,j_i,l_i)\\). Use the [four-slot rim construction](central-returns-for-two-cyclic-rims-and-an-order-three-permutation.md), with one phase shift. In its registration
\\[
 p(T_{s,t})=B_{\\sigma s,\\phi_s-t},\\qquad
 Q(T_{s,t})=B_{\\sigma s,\\phi_s-t-1},
\\]
the second coordinates are read modulo three. Set \\(\\phi_{A_i}=1\\) for \\(0\\le i<k\\) and set all other phases to zero. The upper and lower ends above the \\(A,C,D\\) slots belong to one main rim whenever \\(\\delta=\\rho\\tau\\) is full.

Consider the following quotient of the first return group. For every ordinary face \\(F\\), assign one group potential \\(g_F\\). For every corner edge \\(x\\to Q(x)\\) carrying \\(w\\), require \\(w=g_{F(x)}^{-1}g_{F(Q(x))}\\). Equivalently, add the words around all cycles of the graph of ordinary faces joined by corner edges. This last formulation adds relations on the original letters alone. It permits the same face port to occur in several cycles. Actual additional corner returns require a single noncrossing partial matching per face.

**Proposition.** On every such registration with \\(\\delta\\) full, the facial-potential quotient after deleting the component-root letters is a quotient of \\(C_3\\times C_3\\). For \\(3\\nmid k\\) it is a quotient of \\(C_3\\). At least \\(2(k-2)!\\) bijections satisfy the full-cycle condition.

### Face equations

Choose \\(b_0=1\\) and \\(b_{l_i}=1\\) as the root gauge. Each of these letters crosses from a distinct \\(B\\)-rim component to the main component, so this is a genuine component spanning tree. Denote the main upper-face potential by 1 and its lower-face potential by \\(T\\). Write \\(E\\) for the upper face of the long \\(B\\)-rim. All the potentials used below belong to the component of the face graph containing the upper main face. In particular each shifted \\(A_i\\) corner joins an end of this face to a square of the long \\(B\\)-rim's otherwise separate potential system.

For an ordinary square \\(s\\) let \\(g_s\\) be its potential. The unchanged corner edges of the \\(B,C,D\\) slots give
\\[
 g_{A_s}=E b_s\ (s\\text{ active}),\\quad
 g_{B_s}=c_s,\\quad g_{D_{\\tau s}}=d_s,\\quad
 T=c_{\\rho^{-1}s}b_s,\\quad d_{\\tau^{-1}s}=c_sb_s .
\\]
The middle edge of \\(D_s\\) gives \\(g_{C_{\\tau^{-1}s}}=d_{\\tau^{-1}s}d_s\\). Its remaining end edge gives \\(T=g_{C_{\\tau s}}d_s\\). Consequently \\(g_{C_s}=d_s d_{\\tau s}\\), and all cyclic rotations of the triple product of the three \\(d\\)'s are \\(T\\). In particular \\(T\\) commutes with every \\(d_s\\).

Because \\(\\rho l_i=l_i\\) and \\(b_{l_i}=1\\), we obtain \\(c_{l_i}=d_{j_i}=T\\). Set \\(z_i=d_{l_i}\\). The triple product gives \\(d_i=z_i^{-1}\\). Put \\(e_s=E b_s\\) on the active rim. Eliminating \\(c_s\\) gives
\\[
              e_{\\rho s}=e_s d_{\\tau^{-1}s}^{-1}T .
\\]
The three shifted \\(A_i\\) corner edges have the exact equations
\\[
 g_{C_i}=d_{l_i}a_i,\\qquad T=e_i a_i,\\qquad e_{\\rho i}=a_i.
\\]
Since \\(g_{C_i}=Tz_i^{-1}\\), these imply \\(a_i=Tz_i^{-2}\\) and \\(e_i=z_i^2\\). Substituting into the previous recurrence at \\(s=i\\) gives \\(z_i^3=1\\), so
\\[
     e_i=z_i^{-1},\\qquad e_{\\rho i}=z_iT,\\qquad
     e_{\\rho j_i}=e_{j_i} z_i T .
\\]
The consecutive openings give \\(z_{i+1}=T^{-1}z_i^{-1}\\). Cubing two adjacent equations gives \\(T^3=1\\). Every \\(z_i\\) is now an alternating word in two commuting elements \\(z_0,T\\) of exponent three. Also \\(E=e_0=z_0^{-1}\\). The formulas recover every \\(b,c,d\\), and all the unshifted \\(a_s=g_{C_s}\\) come from their end edges. This proves the upper bound on the quotient without discarding any additional equations from the first returns. For even \\(k\\), the opening half ends at \\(e_k=e_0\\). Summing the commuting increments \\(z_iT\\) over the closing half gives \\(T^{k/2}=1\\), so \\(3\\nmid k\\) forces \(T=1\\).

### The order count

On the active addresses let \\(C=(0,\\ldots,k-1)\\), \\(D=(k,\\ldots,2k-1)\\) and \\(\\mu=\\prod_i(i,j_i)\\). Suppressing the dummy in every cycle of \\(\\delta\\) gives the cycles of \\(\\rho\\mu=(0\\ k)CD\\mu\\). The permutation \\(CD\\mu\\) exchanges the two halves. Its square on the first half is \\(C\\pi^{-1}D\\pi\\), identifying a bijection with its map between halves.

Exactly \\(2(k-2)!\\) distinct \\(k\\)-cycles \\(W\\) give \\(CW\\) of type \\((k-1,1)\\). Indeed there are \\(k!/(k-1)\\) permutations of that type, and the proportion for which multiplication by \\(C^{-1}\\) is a full cycle is \\(2/k\\), by the full-cycle indicator integral in the two-rim calculation. Its factor for the odd cycle of length \\(k-1\\) is \\((1-t)^{k-1}+t^{k-1}\\). For each of these \\(W\\), there are \\(k\\) rotations of \\(\\pi\\) inducing it. These keep the two first-half orbits fixed and rotate their partners through the second half. Some rotation places 0 and \\(k\\) in different cycles of \\(CD\\mu\\), which the transposition then joins. Marking the start of the long rim handles its at most \\(2k\\) rotations, and each dummy is determined by its triple. This gives factorially many simultaneous-conjugacy classes up to polynomial loss.

The proposition controls a quotient with repeatable ordinary face ports. Establishing enough noncrossing corner returns on this stock to force a finite native group of bounded order is a further condition.
