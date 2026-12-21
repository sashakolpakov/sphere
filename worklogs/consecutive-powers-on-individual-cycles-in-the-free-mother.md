# Consecutive powers on individual cycles in the free mother

Use $F(t,p,q)$ with first returns of $t,p,q,pt,qt,qp^{-1}$. Both sides of our equations move along the **same** permutation. Thus in the [two-run construction](variable-powers-in-two-signed-runs-of-the-free-mother.md) one would have $fg=1$ in place of its full numerical cycle. We give a different cyclic order of occurrences and a simultaneous substitution on both sides.

## A counting theorem for rotations of cycles

On $n$ sites take permutations $W,Z$. Choose an integer $d_C\ge1$ per cycle $C$ of $W$, and put $d_i=d_C$ for $i\in C$. Set $Xi=W^{d_i}i$ and define $F$ by
$$
                         WX=FXZ.                                  \tag{1}
$$
Require $\langle F,Z\rangle$ transitive and
$$
                  c(F)+c(Z)+c(F^{-1}Z)=n+2 .                     \tag{2}
$$
Give the $W$ arrows letters $x_i$ at their sources. Write $[i,r]=x_i x_{Wi}\cdots x_{W^{r-1}i}$. Require the presentation
$$
                [i,d_i+1]=[Zi,d_{Zi}]\quad\text{for all }i        \tag{3}
$$
to be trivial. These are (1) on labelled arrows with $F,Z$ bare. They include the pure square and the [pure cube](a-twisted-cube-from-two-involutions-in-the-flag-mother.md) at constant exponents one and two.

Let $T(n,h)$ count passing $(W,Z,(d_C))$ up to simultaneous renaming, with $h=\sum_C d_C$ **counted once per cycle**. For an absolute $K$,
$$
               T(n,h)\le K^{n+h}\sum_{j\le 10n+2h} S_{4j}.      \tag{4}
$$
All rotations on every cycle are available at $h\le n$ by using representatives $1,\ldots,|C|$. An unbounded log count per site in this range suffices for the superexponential sphere lower bound. For fixed numerical $F,Z$ a simultaneous conjugacy class contains at most $n$ solutions in those coordinates, since a centralizing permutation is determined by one image. Replacing the representatives by larger congruent integers can change (3).

## Opposite cyclic orders

Use the [one-vertex word construction](a-single-walk-group-in-the-three-layer-action.md#arbitrary-words-and-triangles).
Read each row as left side times inverse right side. At letter $j$, label its positive occurrences $P_0,\ldots,P_d$ by position from zero on the left and its negative ones $N_0,\ldots,N_{d-1}$ by position from zero in the **positive reading** of the right side. Here $d=d_j$. Each indicated occurrence exists once, since starts on either side run through the whole set. At the target $R_j$ use the cyclic order
$$
          P_d,\ N_{d-1},P_{d-1},\ N_{d-2},P_{d-2},\ \ldots,\ N_0,P_0
$$
and at the source $V_j$ the opposite order.

The internal turns from $R_j$ to $V_{Wj}$ match $P_s$ to $P_{s+1}$ for $0\le s<d$, and $N_s$ to $N_{s+1}$ for $0\le s<d-1$. They are consecutive at both ends in opposite linear orders. Keep one of these parallel edges and contract it. Before contraction the exceptional slots followed by the retained edge are ordered $P_d,N_{d-1}$ then the edge at the target, and $P_0,N_0$ then the edge at the source. After contraction the four slots retain that order, two target slots then two source slots.

Name the contracted vertex by $j$. The turn joining the two last letters leads from $j=Xi$ to $W^{-1}XZi$. This is $A=W^{-1}F^{-1}W$ by (1). The turn joining the two first letters goes from the $P_0$ slot at $W^{-1}i$ to the $N_0$ slot at $W^{-1}Zi$, giving $B=W^{-1}ZW$. In both cases it joins a $P$ slot to an $N$ slot. Following the turn and taking the next slot gives $c(A)+c(B)$ circuits on the two kinds of $N$ slots. On the $P$ slots the two-step return gives $c(BA)$ further circuits. Thus connectedness and the permutation Euler equality are precisely transitivity and (2). Restoring the contracted edges and consecutive parallel copies preserves both.

## Compressing both sides together

Use the [ordered substitution](charging-the-two-signed-runs-once-per-cycle.md#a-substitution-on-the-ordered-occurrences) $z=xy$ on distinct letters whenever the chosen turns are consecutive in opposite orders. This replaces their occurrences by $z$ and installs one defining triple. A negative reading can be reversed for the substitution. The order on the new letter is the order of the uses followed by the defining occurrence, up to cyclic shift. All such changes preserve the entire group, connectedness and the Euler equality.

Consider a cycle of length $l$ and exponent $d$. Cut one period into blocks of length $d$ with a possibly shorter final block. Repeat these cuts periodically, including when $l<d$. Each window of length $d$ or $d+1$ meets successive blocks in a proper suffix, whole blocks or a prefix. Count whole blocks as prefixes. Each visit to a repeated block is separate.

Number the letters in one block by $0,\ldots,b-1$. For $k=1,\ldots,b-1$ append letter $k$ to the prefix ending at $k-1$. Use **both** kinds of occurrences in the same substitution. At letter $k$ the selected occurrences are exactly
$$
                 P_d,\ N_{d-1},P_{d-1},\ldots,N_k,P_k .
$$
At the previous prefix take the corresponding list with indices one smaller. It starts at $P_{d-1}$, omitting $P_d,N_{d-1}$ of the previous list and any defining occurrence. Thus both lists are consecutive and agree in the directed readings. This also proves the prefix order inductively.

The remaining uses at original letter $k$ are $N_{k-1},P_{k-1},\ldots,N_0,P_0$. For $k=b-2,\ldots,1$ prepend this letter to the suffix starting at $k+1$. Use its entire remaining list. On the next suffix use the corresponding indices increased by one, omitting just $N_0,P_0$ and any defining occurrence. The lists agree again. There are fewer than $2l$ definitions for this cycle.

There are $\lceil l/d\rceil$ cuts. Each one occurs strictly inside $d$ of the longer windows and $d-1$ of the shorter, counting multiplicity. Therefore either family leaves at most $l+d\lceil l/d\rceil\le 2l+d$ pieces. The defining words use at most $6l$ further letters. Summing gives at most $10n+2h$ occurrences.

## The inverse and a shorter group test

Mark the orientations, the starts and the two sides of each surviving original word, and the defined letter in each definition. This costs only exponentially many readings in the compressed size. Expand the acyclic definitions. Even when $d_i=1$ the left side begins $x_i,x_{Wi}$, recovering every successor. Its length recovers $d_i$ and the other side begins at $Zi$. The one-vertex transfer uses four tetrahedra per compressed occurrence with at most 48 readings before marks, proving (4).

For a group test without expanding all windows give the $X$ arrows their own labels $u_i$. Impose
$$
             x_i u_{Wi}=u_{Zi}=u_i x_{Xi}.
$$
At one site $i$ per $W$-cycle impose $u_i=[i,d_i]$. The first and last expressions propagate this condition by $u_{Wi}=x_i^{-1}u_i x_{Xi}$. This proves exact equivalence to (3). One may eliminate all $x_i=u_{Zi}u_{Wi}^{-1}$, leaving just the square words
$$
                    u_i^{-1}u_{Zi}=u_{ZXi}u_{WXi}^{-1}
$$
and the one power equation on each cycle after substitution. For instance if the square words alone force the $u_i$ constant globally, every $x_i$ is trivial. This is a sufficient test over arbitrary groups.

## Eliminating all numerical powers before the group test

For fixed $F,Z$ take a single unknown $X$ and set $Y=FXZ$. The precise numerical test allowing all $1\le d_C\le |C|$ is
$$
        [X,Y]=1,\qquad
        c(YX^{-1})=\#\operatorname{Orb}\langle X,Y\rangle .        \tag{5}
$$
Indeed put $W=YX^{-1}$. The second equality says that on each joint orbit $W$ is full. Any commuting $X$ must then be the unique rotation determined by one image there. Conversely (1) has $Y=WX$ and $X$ a rotation on each $W$-cycle, proving both conditions. This gives a bijection at the indicated representatives, preserving all simultaneous conjugacies.

Build a group $G_X$ on the $u$ letters by the square words alone. These are precisely the equations for commuting **labelled** $X,Y$ with labels $u_i,u_{Zi}$, since $YX^{-1}=W$ has labels $x_i=u_{Zi}u_{Wi}^{-1}$ as above. For each joint orbit choose $i$ and write
$$
          p_C=[i,|C|],\qquad r_C=u_i[i,d_C]^{-1}.
$$
These are the labels of two closed steps $W^{|C|}$ and $W^{-d_C}X$ at $i$. They commute in $G_X$ by the labelled commutation. All changes $d_C\mapsto d_C+s_C|C|$ with $s_C\ge0$ therefore have the same numerical test. Their exact presentation is
$$
           G_X/\langle\!\langle r_C p_C^{-s_C}\ :\ C\rangle\!\rangle .
$$
This follows by using $[i,d_C+s_C|C|]=p_C^{s_C}[i,d_C]$ in the single remaining equation. Even independent choices $s_C\in\{0,1\}$ keep $h\le2n$.

In the abelianization the $p_C$ sum to zero because both $Z$ and $W$ permute the letters in the formula for $x_i$. Over every field the abelian dimension of $G_X$ is at least $c(W)$, since the sums of the commuting equations over the separate joint orbits vanish identically. Thus a pass requires equality and the $c(W)$ vectors $r_C-s_C p_C$ to form a basis. In the one-orbit case changing the representative cannot repair any abelian rank deficit.

[Checks of the two rotations, simultaneous substitutions, length and inverse](verify_consecutive_window_powers.py)
