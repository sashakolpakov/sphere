# Transposing binary deductions in the cubic mother

In the [index-six free subgroup](universal-extensions-of-one-symmetric-action-in-the-cubic-mother.md) $D=\langle k,z\rangle$ of $\Lambda=S_3*_{C_2}S_3$, prescribe the subgroup $L=\langle z,k^{-1}z^{-1}k^2\rangle$ by $Z,Y$. Work with $K^2=YKZ$ on $n$ names, composing permutations rightmost first. Require $\langle Y,Z\rangle$ transitive and
$$
                       c(Y)+c(Z)+c(Y^{-1}Z)=n+2 .
$$

**Theorem.** Over every fixed such $Y,Z$ there are at most $C^n$ numerical extensions admitting a complete [binary deduction](long-binary-identifications-in-the-cubic-extension.md). The same bound holds up to simultaneous conjugacy allowing $Y,Z$ to vary. Arbitrary lengths, overlap and interlacement of the cancellation paths are permitted.

It suffices that the following unsigned process works, which is weaker than requiring a deduction of group triviality. Begin with singleton classes of letters and the triples $(i,Ki,Zi)$. In a triple delete occurrences of dead letters and take the parity of the remaining occurrences in each current class.

* If exactly one class is odd, declare it dead.
* If exactly two classes are odd, merge them.

Use any triple at each step. A complete process kills all classes. Cancellation within one class, even on a long chain of previous identifications, is automatic here. Any signed deduction induces such a process by ignoring signs, propagating death of an entire class immediately and skipping redundant steps. Every pair already identified in the signed calculation is either together or both dead in the unsigned one. A new identification with just one live side kills that side. A signed kill with live target has one odd class after the cancellations. This proves the invariant by induction.

## Inverting both free generators

The automorphism of $D$ sending $k,z$ to $k^{-1},z^{-1}$ respectively gives
$$
             K'=K^{-1},\qquad Z'=Z^{-1},\qquad Y'=K^{-2} Z K.
$$
Then $K'^2=Y'K'Z'$. This transformation is involutory. It generally changes the prescribed action. The cycle counts are unchanged because
$$
   Y'=K^{-3}Y^{-1}K^3,\qquad
   Y'^{-1}Z'=K^{-1}Z^{-1}Y K .
$$
For the matrix $M_K$ with $(M_K x)_i=x_i+x_{Ki}-x_{Zi}$ one has
$$
                         M_{K'}=M_K^\top
$$
with the primed coefficients on the left. This equality keeps the three individual occurrences even when they cancel.

A complete unsigned process uses $n$ different triples, since every step reduces the live class count by one and a used triple stays even forever. Moreover $M_K$ is binary invertible. Every binary solution is constant on a merged class and zero on a dead one, by induction over these steps. Hence $M_{K'}$ is binary invertible too.

The primed coefficients still act transitively. For any binary function $f$ constant on their joint orbits, $u_i=f(i)+f(K'i)$ satisfies $M_{K'}u=0$ modulo two by the primed square. Thus $f$ is also invariant under $K'$. Since $\langle K',Z'\rangle=\langle K,Z\rangle$ is transitive, $f$ is constant. This proves the assertion and restores the original coefficient cycle equality on a single orbit.

## Reading the dual rows

Work with any one representative of the primed coefficients. Take two sites $O_j,I_j$ per name. Give the decoder just the fixed links
$$
             O_j O_{Z'j},\qquad I_j I_{Y'j},\qquad O_j I_j.
$$
Treat directed arrows as distinct links, with incoming and outgoing ports even at loops. The unknown matching joins $O_j$ to $I_{K'j}$. For column $i$ the alternating circuit is
$$
 O_i\ \longrightarrow I_{K'i}\ \longrightarrow O_{K'i}\
 \longrightarrow I_{K'^2i}\ \longrightarrow I_{K'Z'i}\
 \longrightarrow O_{Z'i}\ \longrightarrow O_i .
$$
The first step and alternate steps are crossings of the matching. Every fixed link occurs once. The three slots at $O_j$ in order outgoing $Z'$, vertical, incoming $Z'$ correspond at $I_{K'j}$ to vertical, incoming $Y'$, outgoing $Y'$ respectively.

In the convention that **rows** are matched pairs and **columns** are circuits, the resulting occurrence matrix is $M_{K'}^\top=M_K$. Thus its row $j$ meets the three columns $j,Kj,Zj$ of the original deduction. The decoder need not know these column names.

Now interpret a class of the original letters as the union of the corresponding columns. Every merge is a row with two active occurrences in distinct classes. Every death has one odd class. In the latter case the two other occurrences, when still live, are in a common class. They may even lie in the class being removed. These are exactly the row operations of the [linear decoder for cubic parity pruning](linear-decoder-for-cubic-parity-pruning.md). The two equal-class occurrences are locally joined at each site until their mate is installed. A class is allowed to carry multiple circuits. The decoder gives at most $\exp(O(n))$ possibilities for this matching, hence for $K'$.

There are at most exponentially many choices for the transitive primed coefficient action up to conjugacy by the [coefficient count](counting-cubic-extensions-with-several-coefficient-orbits.md#the-cost-of-forgetting-labels). Inversion of the free generators recovers the original action up to conjugacy. When $Y,Z$ are fixed numerically, the possible numberings of any such triple differ by elements of their common centralizer, of order at most $n$ by transitivity. This proves both bounds.

## Consequence for the unrestricted count

The universal symmetric action satisfies the hypotheses on the coefficients. Thus a superexponential family there must have a superexponential subfamily on which the unsigned process stalls. On a stalled nonempty matrix all remaining rows have three distinct live classes or are even. On a full-rank input the even rows among the unused rows are impossible, since the remaining square is invertible after each pivot. Full rank by itself is compatible with three distinct live classes in every remaining row. The proof gives no bound on the size of that remainder for arbitrary normally generated stabilizers.

[Checks on permutation triples and their dual port systems](verify_transposed_binary_deductions.py)
