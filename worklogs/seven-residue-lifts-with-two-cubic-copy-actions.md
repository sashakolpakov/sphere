# Seven-residue lifts with two cubic copy actions

The [seven-copy example](triples-in-the-opposite-conjugation-equation.md) can itself serve as a block quotient. Its lifts in the family below are controlled by two permutations of order dividing three and one noncrossing permutation on $m$ copies. All $7m$ letter equations reduce to $m$ equations of paired products **with a single factor omitted**. The lift changes the form of the exception in the group test.

Use right actions throughout. Fix $L=(0,\ldots,m-1)$, $e=m-1$. Take
$$
               A^3=C^3=1,\qquad C A^{-1}=L,\qquad eC=e .
$$
Take $J$ and $A^{-1}J^{-1}A$ both prefixes of $L$. Require the word
$$
             A C A^{-1} J^{-1} A^{-1} J A C^{-1} A J A C A^{-1} J^{-1} A       \tag{1}
$$
to be a full cycle. For $j$ ranging over the copies impose
$$
         x_{j A C} x_{j A C^2} = x_{j J^{-1} A^2} x_{j J^{-1}}.               \tag{2}
$$
Omit the **first factor on the left only** when $jA=e$.

If $W_m$ triples $(A,C,J)$ satisfy the numerical tests and present the trivial group in (2), then the unmarked sphere count satisfies
$$
                            S_{72(112m+1)}\ \ge\ W_m/1728.
$$
All variables in (1),(2) are on the smaller set of copies. Since the coefficients have exponential inventory, the unresolved multiplicity in this family is in registering the triples of $A,C$.

## Numerical inverse

Use sites $7j+i$, $0\le i<7$ and the usual full clock $T$. In the cubic test take $Q$ with base array $[0,2,5,6,3,1,4]$, acting on copies by $A$ at residue zero and $C$ elsewhere. Let $P=QT$. Its base is $[1,3,6,0,4,2,5]$, with the same copy actions except that at residue 3 the action is $CL=C^{-1} A^{-1}$. Both permutations cube to the identity, by multiplying around the base triples and fixed points.

Use $K=(4\,5\,6)$ within each copy with the additional action $J$ on the residue-zero copies. Then $H=Q^{-1}K^{-1}Q$ acts as $(1\,3\,4)$ within each copy with the action $A^{-1}J^{-1}A$ at zero. Thus the prefixes are exactly the two specified ones, since the within-copy triples occupy disjoint intervals between residue-zero sites. The last site $(6,e)$ goes under $Q$ to $(4,e)$ in the same $K$-cycle, so exposure holds. The omitted row starts at $(5,e)$.

For $U=T^{-1}H$, $V=T^{-1}K$ and $D=P^{-1} U P$, the return test $U D V D^{-1}$ has residue cycle $(0\,4\,2\,6\,3\,5\,1)$. Its transports in **numerical residue order** are
$$
   A C^{-1},\quad A^{-1}J^{-1}A,\quad
   C^{-1} A^{-1} J^{-1} A^{-1} J A C^{-1},\quad
   1,\quad 1,\quad 1,\quad A J A C .
$$
Multiplying in return order and cancelling gives (1). Conversely $Q,K$ recover the three input permutations, so the cubic count applies without further loss.

## Free elimination

Write $z_{i,j}$ for the cubic letter at residue $i$ and copy $j$. The pin is $z_{6,e}=1$. Rows 6 and 4 give $z_{5,j}=z_{1,j}$ and $z_{4,j}=z_{3,j}$ by cancelling an end factor. Row 2 now gives $z_{6,j}=z_{1,j}$. Row 5 gives $z_{2,j}=z_{3,j}$ except at $j=e$, since its source copy first advances by $C$, which fixes $e$. Write
$$
        a_j=z_{1,j}=z_{5,j}=z_{6,j},\qquad
        b_j=z_{3,j}=z_{4,j},\quad b'_j=z_{2,j},\quad c_j=z_{0,j}.
$$
Thus $a_e=1$ and $b'_j=b_j$ off $e$. Rows 1 and 3 read respectively
$$
 b_{jC} c_{jC^2L}=b'_{jC} a_{jC^2},\qquad
 c_{jCL} a_{jC^2}=a_{jC} b_{jC^2}.
$$
Off $e$ these give $c_{jL}=a_j=b_j$. At $e$ they give $c_{eL}=b_e$ and $b'_e=b_e c_{eL}$. Hence with $w_j=c_{jL}$ the $b_j$ all equal $w_j$ and the $a_j$ equal $w_j$ except for $a_e=1$. All substitutions are reversible, with no commutation.

The only unused rows have residue zero. They say
$$
             a_{jA} b_{jAC}=c_{j J^{-1} A} c_{j J^{-1} A^2}.
$$
Putting $x_i=w_{i C^{-1}}$ and using $L^{-1}=A C^{-1}$ gives precisely (2).


## A passing lift whose two copy permutations have an incidence graph of cycle rank two

At $m=7$ take
$$
     A=[6,1,3,5,0,2,4],\qquad C=[1,3,5,0,2,4,6],\qquad J=(0\,2\,5).
$$
The bipartite graph of cycles of $A,C$ is connected with seven edges and six vertices. The triple of $J$ and its transported inverse meet the prefix tests in the specified orders, and (1) is full. For readability number the letters from 1 to 7 in the following check only. The seven equations read
$$
 x_7=x_4 x_6,\quad x_4 x_1=x_2^2,\quad x_1 x_2=x_5 x_1,\quad
 x_5 x_3=x_3 x_4,\quad x_2 x_4=x_7 x_5,\quad
 x_6 x_5=x_6 x_3,\quad x_3 x_6=x_1 x_7 .
$$
The sixth and fourth give $x_5=x_3=x_4$. The first and seventh then give $x_1=1$. The third gives $x_2=x_5$, so the second kills $x_2$. The fifth and first kill $x_7,x_6$. Thus the nonabelian test passes.

[Permutation and direct free-word checks](verify_seven_residue_cubes.py)
