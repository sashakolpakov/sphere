# Central returns for two cyclic rims and an order-three permutation

Let \\(m=3q\\). There are \\(\\exp((2m/3)\\log m-O(m))\\) simultaneous-conjugacy classes of pairs \\((\\rho,\\tau)\\) for which \\(\\rho\\) and \\(\\rho\\tau\\) are full cycles and \\(\\tau\\) is a product of \\(q\\) disjoint triples. All these pairs have a linear-size imprimitive registration with exactly two ordinary components. The literal first return family admits a common central presentation. Adding the units \\(a_j=1\\) to that presentation would give native group \\(C_2\\). The units still need to be furnished by actual corner returns.

### The four three-letter returns

More generally allow any \\(\\rho\\) and \\(\\tau^3=1\\). For every address \\(j\\), use the four slots \\(A_j,B_j,C_j,D_j\\). The registration permutes \\(A_j\\to C_j\\to B_j\\to A_j\\) and \\(D_j\\to D_{\\tau j}\\). Define the ordinary perimeter by
\\[
 R(A_j)=C_{\\rho^{-1}j},\\quad R(B_j)=B_{\\rho j},\\quad
 R(C_j)=D_{\\tau^{-1}j},\\quad R(D_j)=A_j .
\\]
Write \\(\\sigma\\) for the registration permutation and \\(U=\\sigma R\\). Its cycles exchange \\(A_j\\) with \\(B_{\\rho^{-1}j}\\), and \\(C_j\\) with \\(D_j\\). In the zero-phase prism the first return reads \\(L_t=x_t x_{\\sigma t}x_{\\sigma^{-1}U^{-1}t}^{-1}\\) at every fixed point of \\(U^{-2}\\). This gives four equations for every address.
\\[
 a_j c_j=c_{\\rho^{-1}j},\\qquad b_j a_j=b_{\\rho j},\\qquad
 c_jb_j=d_{\\tau^{-1}j},\\qquad d_jd_{\\tau j}=a_j .
\\]
Each occurs in both orientations in the dart traversal. The ordinary components before any exterior caps are counted by \\(c(\\rho)+c(\\rho\\tau)\\), where \\(c\\) counts cycles. Indeed \\(R^3|_A=\\tau^{-1}\\rho^{-1}\\). With \\(\\rho\\) full, the complete action is transitive. From the four marked slot types, the permutations recover the shared addresses through \\(\\sigma(B_j)=A_j\\), \\(\\sigma(A_j)=C_j\\), and \\(R(D_j)=A_j\\). Restoring the types, local frames and projection costs at most exponentially many choices in the degree, as in the other fixed-parent registrations.

### Eliminating the individual transport letters

Assume \\(\\rho\\) is full. The first two equations imply \\(K=b_{\\rho j}c_j\\) is independent of \\(j\\). The last two become
\\[
 b_{\\rho j}=b_j d_jd_{\\tau j},\\qquad
 K=b_jd_jd_{\\tau j}d_{\\tau^2 j}b_j^{-1}.
\\]
Introduce \\(p_j=b_j d_j b_{\\tau j}^{-1}\\) and \\(\\delta=\\rho\\tau\\). Then
\\[
 p_jp_{\\tau j}p_{\\tau^2 j}=K,\\qquad b_{\\delta j}=p_j^{-1}K b_j .
\\]
Comparing the first equation at \\(j\\) and \\(\\tau j\\) yields \\([p_j,K]=1\\). Along every \\(\\delta\\)-cycle \\(C=(j_1,\\ldots,j_s)\\), eliminate all the \\(b\\)'s except one root. This gives
\\[
 p_{j_1}\\cdots p_{j_s}=K^s .
\\]
The roots form \\(c(\\delta)\\) independent free factors, exactly the ordinary-component root potentials in the uncapped chart. This presentation was obtained by reversible word substitutions.

When \\(\\tau\\) has no fixed sites, each \\(p_j\\) now occurs once in a triangular word and once in a \\(\\delta\\)-word. Reading the two families in opposite orientations gives a connected orientable polygon word system with one vertex, since \\(\\delta\\tau^{-1}=\\rho\\) is full. Gluing the faces along a dual spanning tree and applying the usual commutator normal form gives generators \\(u_1,v_1,\\ldots,u_g,v_g\\), central \\(K\\), and the one remaining relation
\\[
 \\prod_{s=1}^{g}[u_s,v_s]=K^{m-q},
 \\qquad 2g=m+1-q-c(\\delta).
\\]
Reversing the convention for the final boundary replaces \\(K\\) by its inverse. The exponent follows by adding \\(s\\) over the \\(\\delta\\)-cycles and subtracting 1 for each triangular word. With both rims full this gives \\(g=q\\).

For the conditional finite quotient, impose \\(a_j=1\\) for all \\(j\\) in the first presentation. Then all \\(b_j=b\\), all \\(c_j=c\\), every \\(d_j=cb\\), and the only remaining row is \\((cb)^2=1\\). The signed group is \\(F_1*C_2\\). When both rims are full, one free generator accounts for the relative root, and the quotient at a fixed root is \\(C_2\\). Establishing native corner equations that give these units, or an alternative finite quotient of bounded index cost, is the counting issue.

### Number of inputs

For fixed \\(\\tau\\) with \\(q\\) triples and any number of fixed points, a uniform full cycle \\(\\rho\\) satisfies
\\[
 \\Pr(\\rho\\tau\\text{ full})
 =\\int_0^1 ((1-t)^3+t^3)^q\\,dt
 \\ge \\frac{1}{3q+1}.
\\]
Indeed the full-cycle indicator of a permutation \\(s\\) is \\(m^{-1}\\det(1-s|V)\\) on the standard \\((m-1)\\)-dimensional representation. Its exterior powers are the irreducible hook representations. The uniform class average of \\(\\bigwedge^k\\rho\\) is the scalar \\((-1)^k/\\binom{m-1}{k}\\), by the full cycle's characteristic polynomial. Expanding the determinant of \\(1-\\rho\\tau\\) and substituting the beta integral for \\(1/(m\\binom{m-1}{k})\\) gives the displayed integral. Each fixed point contributes a factor \\((1-t)+t=1\\), and each triple contributes the cubic factor. Keeping only \\((1-t)^{3q}\\) proves the bound.

Fix \\(\\rho=(1\\,2\\,\\cdots\\,m)\\) and \\(m=3q\\). Class symmetry gives the same fraction of the \\(m!/(3^q q!)\\) possible triple permutations. The centralizer of \\(\\rho\\) has order \\(m\\). Dividing by it gives the claimed lower bound on the simultaneous-conjugacy classes of inputs.

The [verifier](verify_two_rim_triangle_returns.py) compares every literal return in 96 charts with the four raw words, checks the conditional quotient and central abelian invariants, and enumerates four of the full-rim proportions exactly.
