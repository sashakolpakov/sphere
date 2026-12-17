# A factorial count with separate exterior involutions

Let \(m\ge2\) be even and \(k=4m+1\). Write \(u_i=2i\) and \(v_i=2i+1\) for \(0\le i<2m\), with one spare index. For a bijection \(\pi\in S_m\) let \(\sigma\) exchange \(v_i\) and \(v_{m+\pi(i)}\) for \(i<m\), fixing the rest. Let \(\theta\) exchange \(v_i\) and \(u_{i+1}\) for \(i<m\). Put the private block names in numerical order
\[
                    A_{\theta j},\quad Q_j,\quad R_{\sigma^{-1}j}.
\]
Use the three within-block phases and the cycle of private roles \(A_i,Q_i,R_i\) from the [private height table](the-height-ribbon-and-private-three-cycle-returns.md). Precisely \(2m!/(m+2)\) inputs have \(m\) separate exterior three-cycles and a single remaining exterior cycle of length \(9m+3\). Their raw square root is taken independently on each odd cycle. The private three-step products are unchanged. The singleton pairs of \(A_j,Q_j\) ends on the numerical disk stay disjoint: within each switched pair of adjacent packets they are nested, and distinct pairs of packets are disjoint. The intervening packet lengths are bounded.

Use right-to-left composition for the following block maps, with \(C:j\mapsto j+1\) cyclically. If \(S\) is the numerical block successor and \(P\) the role cycle, the exterior return is \(X=SP\). Starting at \(A_j\), the successive types are
\[
        A_j,\quad R_{\sigma^{-1}j},\quad
        Q_{\theta^{-1}\sigma^{-1}j},\quad
        A_{g(j)},\qquad g=\theta C\sigma\theta^{-1}\sigma^{-1}.
\]
The permutation \(\theta C\) fixes the \(m\) odd left sites \(v_i\) and is one cycle in numerical order on the other \(3m+1\) sites. The final involution in \(g\) pairs \(U_i=u_{i+1}\) with \(V_{\pi(i)}=v_{m+\pi(i)}\); it fixes those \(m\) private sites. Suppress the spacers outside these two banks on the long cycle. The resulting face return is \(C_1 t\), where \(C_1\) lists the \(U\) bank and then the \(V\) bank in increasing order, and \(t\) is the cross matching.

To count all residual orbits, insert one dummy start on each bank and pair the two dummy sites. Give each augmented bank its own cyclic successor. The product of these two bank rotations with the augmented cross matching suppresses to \(C_1t\): reaching one dummy jumps to the start of the other bank. Its square on a single bank is \(s\pi'^{-1}s\pi'\), where \(s\) cycles \(m+1\) labels and \(\pi'\) fixes the dummy. The conjugate of \(s\) takes every full-cycle value exactly once, since the centralizer of \(s\) acts regularly. Thus the number of \(\pi\) giving \(b\) residual cycles is
\[
    \frac{1+(-1)^{m+1-b}}{(m+1)(m+2)}
                 {m+2\brack b},
\]
using unsigned Stirling numbers of the first kind. This applies for odd \(m\) as well; the single-residual-cycle term vanishes then. The distribution used here is [Zagier's cyclic product formula, Application 3](https://people.mpim-bonn.mpg.de/zagier/files/tex/CyclesOfElemsSymmGroups/fulltext.pdf#page=2). The [block verifier](verify_split_exterior_orbit_count.py) constructs the full numerical order and checks the entire distribution through \(m=8\).

## The residual group

Take the odd-cycle root on each component, and impose the two internal private products and the numerical singleton as in the original table. Write the remaining independent heights as \(h_{Q_j}=x_j, h_{R_j}=x_j^{-1}, h_{A_j}=1\), with subscripts in the private naming system. Consider an odd cycle of \(D\), label its consecutive sites \(0,\ldots,2d\), and abbreviate their heights and states by \(h_l,z_l\). The native equations are \(z_l h_{l+1}z_{l+1}=1\), with cyclic subscripts. Two-step substitution gives
\[
 z_{2d}=A^{-1}z_0 h_1h_3\cdots h_{2d-1},\qquad
 A=h_2h_4\cdots h_{2d},\qquad B=h_1h_3\cdots h_{2d-1}h_0.
\]
The closing equation becomes \((z_0B)^2=AB\). Every other state was eliminated reversibly. The right side \(W=AB\) reads heights in \(D^2\) order starting at site 2. A change of start changes its conjugacy class by a cyclic rotation, which can be absorbed by conjugating the new state. All \(2k\) internal cycles and the \(m\) isolated exterior triples have \(W=1\). Each supplies an independent cyclic group of order two.

On the unique remaining exterior cycle the triple at \(A_j\) contributes \(x_{\sigma^{-1}j}^{-1}x_{\theta^{-1}\sigma^{-1}j}\). For \(j=V_{\pi(i)}\) this is \(q_i=x_{v_i}^{-1}x_{u_{i+1}}\), and at \(j=U_i\) it is \(q_i^{-1}\). All other contributions are trivial. The \(q_i\) extend to a free basis by replacing \(x_{u_{i+1}}\) in each disjoint pair. Thus \(W\) runs once around the single cycle of \(C_1t\), using the two opposite occurrences of each \(q_i\).

Here is an algebraic identification of the word using the usual polygon presentation. Give the signed occurrences cyclic order \(F=C_1t\). Pair opposite signs by \(t\). The polygon has one vertex since the corner return \(Ft=C_1\) is a full cycle (switching to the opposite convention conjugates this return). There are \(m\) edges and one polygon, with opposite orientations on paired edges. Consequently \(W\), up to free change of basis and inversion, is the product of \(m/2\) ordinary commutators on \(m\) distinct generators. Adjoining the last state \(s\) with \(s^2=W\) gives the standard group of the closed nonorientable surface of genus \(m+1\). In particular the exact group of the square table after the specified rows is
\[
       F_{k-m} * \left(\mathop{*}_{2k+m} C_2\right) * \pi_1(N_{m+1}).
\]
This statement counts permutations of numbered banks. The group displayed here is the same for every one of the \(2m!/(m+2)\) surviving orders. A count of distinct sphere triangulations from those orders requires a way to read them after further relations are imposed.
