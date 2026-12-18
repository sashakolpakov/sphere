# Dihedral transports from one changed quartic coefficient arrow

A single change to one coefficient arrow permits a noncyclic passing group on arbitrarily many copies of a fixed four-site quartic base. At each index $k\ge3$, all $k$ reflections of the copy clock give different passing registrations with permutation image the dihedral group of order $2k$. The calculation below uses the full native words. It also identifies the extra peripheral word for an arbitrary change in either coefficient.

## Cutting a second row

Use the [right-coset conventions for repeated coefficients](one-normal-generator-for-a-repeated-quartic-block.md). Fix the base data $R,p,a,b$, $K=a^{-1}p^2$, $L=pK$, $s=L^{-1}(d-1)$, $w_i=x_ix_{pi}x_{Ki}x_{RLi}$ and $y=x_0x_sx_{ps}x_{Ks}$. Select $j\ne s$. At base position $j$ of $b$, or at base position $Kj$ of $a$, permit an arbitrary transport between the $k$ copies. All other coefficient arrows preserve the copy. Set
$$
  G_2=\langle x_0,\ldots,x_{d-1}\mid w_i,\ i\ne s,j\rangle,\qquad
  c=\begin{cases}
        w_j,&\text{changed } b,\\
        x_{Kj}x_{RLj}x_jx_{pj},&\text{changed } a .
     \end{cases}
$$
The permutation induced by $c$ on the right cosets is exactly the forward transport on the changed coefficient arrow. In the second case the path traverses the inverse coefficient arrow after its first two letters. Start instead just after that step, so the inverse coefficient arrow closes the path and its forward transport equals the displayed rotation. The two full-clock tests remain the ones for $y,z$ of the repeated-coefficient criterion. In addition check noncrossing and exposure on the actual fine coefficients.

Let $H\backslash G_2$ be the copy action, with $y$ full. Write $Hy^a c=Hy^{\rho(a)}$ for $a\bmod k$. Let $q_a=y^{\bar a}$ with $1-k\le\bar a\le0$ representing $a$. These are the tree paths from the base coset using all $y$ arrows except its outgoing one. The native group is $H$ modulo the normal closure in $H$ of
$$
      m=y^t x_0^{-1},\qquad
      r_a=q_a c q_{\rho(a)}^{-1}\quad(a\bmod k),\qquad
      Hx_0=Hy^t,\quad 1\le t\le k.                                    \tag{1}
$$
Indeed the unchanged nonseam rows give the Schreier presentation before tree choice. The fine seam rows choose the $y$ tree and give $m$ as in the repeated-coefficient calculation. Each changed row gives a $c$ path with trivial label registered between its two actual endpoints. Reading it on the chosen tree gives exactly $r_a$.

For a pass, $H_{\rm ab}$ is free of rank $k+1$, with the displayed classes as a basis. The degree-$k$ presentation cover for $G_2$ has $k(d-1)+1$ generators after tree choice and only $k(d-2)$ relators. Thus its rational first Betti number is at least $k+1$. Normal generation by (1) bounds it by $k+1$, and a surjection from $\mathbb Z^{k+1}$ of equal rank gives the integral claim. The lifted relator boundaries are linearly independent over $\mathbb Q$. Hence the $d-2$ base boundaries are also independent, since summing all lifts of each cell gives an injective map on cellular chains commuting with boundaries. In particular $G_{2,\rm ab}$ has rank two. The transfer of $[c]$ is exactly $\sum_a[r_a]$ because all the tree paths cancel in the sum. This is a primitive vector. It follows that $[c]$ is primitive in the free part of $G_{2,\rm ab}$.

## The second pair of rotation words

Start with the [based seam rotation map](the-based-commutator-at-the-exposed-quartic-seam.md). Cutting and capping the $d-2$ unchanged rows gives a connected orientable rotation map of Euler characteristic $-2$. The same proof applies because their exponent vectors are independent. The seam curve $y$ and the one-strip curve $x_0$ meet once after separating their shared segment. To see the side, index a wedge at a pole by its first colour in rotation order. The closing arc for $x_0$ uses wedge 3 at the incoming white pole and wedge 2 at the outgoing black pole. White wedge $u$ matches black wedge $u$ across the strip since the orders are opposite and the port shift is $+1$. Hence the closing arc joins opposite sides of the seam at that passage. There are no other crossings.

The $c$ circuit is disjoint from both curves. It is disjoint from the seam by construction and the closing arc for $x_0$ lies in a single open face. Remove the one-crossing pair by cutting out its one-vertex, two-loop ribbon neighbourhood. Its boundary is a commutator in $x_0,y$ and its complement is a connected orientable map of genus one with one boundary. The $c$ circuit in that complement is nonseparating. A separating circuit there would be zero in the abelianization of the closed genus-two edge group, hence also in $G_{2,\rm ab}$, contrary to the transfer calculation. Cut along $c$ and join its two sides by an arc, giving a second circuit crossing it once. Cutting along this second pair reads the common boundary as their commutator, up to orientation, conjugacy and the path to the common basepoint. Consequently, in any passing permutation action the commutator of the images $X_0,Y$ is conjugate to a commutator of $C$ with another permutation or its inverse. With transposition length this gives
$$
                             |[X_0,Y]|\le2|C|.
$$
For fixed full $Y$, a given commutator determines $X_0$ up to the $k$ elements centralizing $Y$. Specifying at most $2|C|$ transpositions therefore costs at most $k^{4|C|+1}$ readings of $X_0$.

## A fixed four-site base that passes at every index

Use zero-based one-line arrays and generator names $A,B,C,D$ for $x_0,x_1,x_2,x_3$. The base is
$$
 p=(0,3,1,2),\qquad a=(1,0,2,3),\qquad b=I .
$$
Here $Q=Rp^2=(0\,1\,3\,2)$ in cycle notation. The rows in site order are
$$
              AABA,\quad BDCC,\quad CBDD,\quad DCAB.
$$
The seam is the first row. Change the $a$ arrow at its fixed site 2, which occurs in the second row. The remaining two rows eliminate $C=D^{-2}B^{-1}$ and $A=BDB^{-1}$. Thus $G_2$ is freely generated by $D$ and $y=BD^3$. Direct substitution gives
$$
         x_0=yDy^{-1},\qquad c=C^2BD=Dy^{-1}D^{-1},\qquad
         z=A^2D^{-2}y^{-1}.                                          \tag{2}
$$
The last formula uses the ordered $Q$-return $A^2 BD\,DC\,CB$ before its final $y^{-1}$.

Name right cosets by exponents of $y$, so $Y(i)=i+1\bmod k$. Choose any $q\bmod k$ and set $D(i)=q-i$. Then $c$ acts by $Y$ and $z$ acts by $Y^{-1}$. Both clocks are full. Numerical copy order is the reverse of the $y$-order. Thus the changed coefficient pairs the even endpoint at base position 2 in each numerical copy with the odd endpoint at position 2 in the preceding copy. In the cyclic sequence of just these endpoints this is the adjacent matching across successive copies. The other coefficient pairs lie inside individual copies and do not enclose either changed endpoint. Hence the first coefficient remains noncrossing. The second coefficient is the identity and every potential special pair is exposed.

For the full native group collapse the $y$ tree, retaining the letter $h$ on its arrow from exponent 0, and write $d_i$ on the $D$ arrow from $i$. The path $c=Dy^{-1}D^{-1}$ goes from $i$ via $q-i$ and $q-i-1$ to $i+1$. Its $r_i$ relation reads
$$
                    d_{i+1}=d_i h^{-[i=q-1]}.
$$
The other $k-1$ equalities identify every $d_i$. The last equality kills $h$. Then $m=y^t(yDy^{-1})^{-1}$ reads the inverse of the common letter and kills it. Thus the native group is trivial for all $q$. The generator $D$ is a based transport and the $y$-clock names the copies from the distinguished coset, so all $k$ values are distinguishable. For $k\ge3$ the transport group is dihedral of order $2k$.

## What survives with several changed arrows

For $r$ changed nonseam rows, one changed coefficient arrow in each, omit those $r$ rows and the seam row when forming $G_{r+1}$. Use the same $c_j$ rotations. Formula (1) now has $rk$ changed-row generators and one $m$. Exactly the same presentation count gives $H_{\rm ab}=\mathbb Z^{rk+1}$ with these classes as a basis. The transfers of $[c_1],\ldots,[c_r]$ are sums of disjoint parts of this basis. The original $[c_j]$ therefore span a primitive rank-$r$ sublattice of the free part of $G_{r+1,\rm ab}$: take one coordinate from each part after transfer to obtain a left inverse. In particular, a successful lift cannot use two changed words conjugate to the same element.

There is a separate restriction on using one unknown to conjugate many known cycle actions. Suppose the base group after row deletions is free on $y,D$ and other controls. Suppose $D$ enters the changed words only through expressions $c_j=P_j D U_j D^{-1} Q_j$, once each, with $P_j,U_j,Q_j$ in the controls and $y$; other changed words are independent of $D$. Fix the numerical controls and targets. The unknown $D$ simultaneously transports each $U_j$ to a prescribed permutation. In the based Schreier presentation put zero additive labels on the controls and the $y$ arrows. An assignment of $D$-labels constant on every orbit of the permutations $D U_j D^{-1}$ satisfies all the changed rows. Each such row compares precisely the labels on the $D$ arrows at the two ends of a $D U_j D^{-1}$ step. These assignments are independent characters before imposing $m$, since the $y$ tree is already grounded. A pass therefore forces one common orbit, as $m$ can kill at most one dimension. A transporter for a transitive permutation system is determined by one site image, so at most $k$ values of $D$ can pass. The dihedral construction attains this count for its single unknown.

[Direct tests of both coefficient rotations and the dihedral native free words](verify_changed_quartic_arrow.py)
