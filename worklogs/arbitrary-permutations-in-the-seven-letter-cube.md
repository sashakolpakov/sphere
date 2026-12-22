# The seven-letter comparison allows every cycle type

In the [full-cycle comparison](full-seven-cube.md), remove both
the assumption on the cycle type of $X$ and the assumption on $m$
modulo three. The same estimate holds. Here is the whole test
with rightmost-first products.

Fix $H,A,V$ transitive together on $m$ names such that
$$
               c(A)+c(HA^{-1})+c(V)+c(HV)=2m+2 .
$$
For an arbitrary permutation $X$ put $T=X^3H$ and require
$$
                       X^2 V X^{-2} A=A T .                     \tag{1}
$$
Put $r_i=x_i x_{X i}$ and require the presentation
$$
   \left\langle x_i\ \middle|\
       x_{X^{-1}i}x_i x_{X i}=r_{A T^{-1}i}^{-1}r_{A i}
                      \quad\text{for all }i\right\rangle
                 \simeq C_3 .                                 \tag{2}
$$
The number of passing $X$ for this one fixed triple of coefficients
is at most
$$
                    48(88m)^2(12672m) S_{528m}.                 \tag{3}
$$
In fact one reaches distinct solutions at **one numerical pair**
in the [positive cube](a-positive-cube-equation-in-the-klein-mother.md).
The group test itself implies $3\nmid m$ by the
[sum-zero lattice argument](cyclic-quotients-and-subnormal-stabilizers-in-the-positive-cube.md#why-the-regular-coordinate-is-cyclic)
on $11m$ names. Permutations with any number of cycles, including
cycles of length divisible by three, are allowed as inputs.

## Eleven blocks

Use sites $(i,t)$, $0\le t<11$. Set
$$
 W(i,t)=\begin{cases}
          (X^{-1}i,t+4)&t<7,\\
          (X^2 i,t-7)&t\ge7 .
        \end{cases}
$$
Then $W^3$ increments $t$, applying $X^3$ just on wraparound,
and $W^{11}(i,t)=(Xi,t)$. Call the sites at $t=0,2,8$
respectively $a_i,b_i,c_i$. Fix the other eight lists under $C$
and use
$$
         C a_i=a_{A i},\qquad C b_{A i}=c_{H i},\qquad C c_i=b_i .
$$
Take $D=W^2 C W$. The return paths to the three active lists
under $D$ are as follows. In the third line put $j=A^{-1}X^2 i$.
$$
\begin{array}{c|l|c}
 \text{start}&\text{intermediate sites in order}&\text{end}\\\hline
 a_i &(i,1)& b_i\\
 b_i &(i,3),(i,4),(X^{-3}i,10)&a_i\\
 c_i &(i,9),(XHj,5),(XHj,6),(XHj,7)&c_{V i}
\end{array}
$$
The last target uses $X^{-2} A X^3 H j=V i$.
The interior sites are all distinct and exhaust the inactive
lists. Therefore one can name each by its starting site and
its position along this path. In these names $C,D$ are fixed
independently of $X$, and $W^{11}$ on the $a$ list recovers $X$.


The return paths and $C$ connect the three active sites at each
$i$ and induce $A,H,V$ on the indices, so the pair is transitive.
The counts are
$$
 c(C)=8m+c(A)+c(HA^{-1}),\qquad c(D)=m+c(V),\qquad c(CD)=c(HV).
$$
Indeed on returning to the active sites apply $C$ to the target
of each path to obtain the returns of $CD$. Starting at $c_i$,
three such steps give $b_{Vi},a_{AVi},c_{HVi}$.
Thus the coefficient cycle equality holds.

## Cancellation on each list of eleven

Use cube letters $z_j$ at sites $j$, with word
$z_j z_{WCj} z_{W^2 Cj}$. Write
$z_{i,d}=z_{W^d a_i}$ for $0\le d\le10$, continuing at
$z_{Xi,0}$ on the next step. These lists partition the sites.
The active positions have
$$
              W^0a_i=a_i,\qquad W^2a_i=c_{X^{-2}i},
                \qquad W^6a_i=b_i .
$$
At every other position the product of three consecutive letters
is one. Two consecutive such equations identify letters three
steps apart by cyclic rotation and cancellation.

Put $u_i=z_{i,0}$, $v_i=z_{i,1}$, $s_i=z_{i,3}$ and
$p_i=v_i^{-1}u_i^{-1}$. The eight inactive equations are
equivalent to this list, with $k=Xi$,
$$
 \begin{array}{c|cccccc}
 d&0&1&2&3&4&5\\\hline
 z_{i,d}&u_i&v_i&v_i^{-1}s_i^{-1}&s_i&p_k&p_k^{-1}s_i^{-1}\\
 \end{array}
 \qquad
 \begin{array}{c|ccccc}
 d&6&7&8&9&10\\\hline
 z_{i,d}&s_i&p_k&u_k&v_k&p_k .
 \end{array}
$$

Indeed the window at 1 fixes position 2. The windows at 7
through 10 determine positions 7 through 10 from the next
0 and 1. The windows at 3 through 5 give
$z_{i,6}=z_{i,3}$ and $z_{i,4}=z_{i,7}$ and determine position 5.
Conversely the list satisfies every inactive equation.

The active equation at $c_{X^{-2} i}$ has second and third
letters at positions 7 and 8 on list $X^{-2}i$. Thus
$$
           v_i^{-1}s_i^{-1}v_{X^{-1} i}^{-1}=1 .
$$
Set $x_i=v_{X^{-1}i}^{-1}$. This gives $s_i=r_i$ and
$z_{i,2}=v_{X^{-1}i}$. At $a_i$ the equation becomes
$u_i v_{A i} v_{X^{-1}A i}=1$, so $u_i=r_{A i}$.

Finally at $b_{A i}$ the last two letters are at positions 3
and 4 on list $X^2 H i=X^{-1}T i$. Its word is
$$
       s_{A i}s_{X^{-1}T i}p_{T i}
        = r_{A i}\,x_{X^{-1}T i}x_{T i}x_{X T i}\,r_{A T i}^{-1}.
$$
These are precisely (2) at names $T i$. Every substitution was
reversible on arbitrary group elements, so the groups are
isomorphic. This proves (3).

[Checks with arbitrary permutations and free noncommuting words](verify_arbitrary_seven_cube.py).
