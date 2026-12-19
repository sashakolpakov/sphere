# Doubling the long return without a parity assumption

In the [seven-block action of the flag mother](seven-block-lifts-of-the-twisted-square.md), take $P$ a perfect matching on $2m$ names, $K=hP$ a full cycle, $|h|+|P|=2m-1$, and $w=k=K$. Count **every** solution $H$ to
$$
        H K H^{-1} h H^2=P H K
$$
with finite return group
$$
 G=\left\langle x_i\ \middle|\ x_i x_{Hi} x_{Ji}^{-1}x_{KJi}=x_{Ki},
                  \quad J=H^{-1}hH^2\right\rangle .
$$

**Theorem.** Finiteness forces $L=hH$ to exchange the two parity classes of $K$. There are at most $\operatorname{Cat}_m$ simultaneous classes $(P,h,H)$, and at most $2m\operatorname{Cat}_m$ named solutions at any fixed $P,h$. No pairing assumption on $L$ is needed.

The equation gives $CLC^{-1}=P$ for $C=HKH^{-1}$, so $L$ is a perfect matching. Put $\epsilon(i)$ equal to parity in the full $K$ order, with an arbitrary origin. The matching $P$ is a prefix of $K$ by $|K P^{-1}|+|P|=|K|$. Each of its pairs cuts off an even number of intervening names by noncrossing. Hence $P$ exchanges the parity classes and $h$ preserves them. If $L$ also exchanges them, the [two periodic quotients](two-periodic-quotients-force-a-single-commutator-cycle.md) already give this bound.

## The parity character

Lift each name $i$ to $(i,e)$, $e\in\mathbb F_2$. Keep $P,h,K$ unchanged on the second coordinate, and at each $H$ arrow out of $i$ add
$$
                      \eta_i=1+\epsilon(i)+\epsilon(Hi).
$$
In the adjusted coordinate $e+\epsilon(i)$, each of $P,K,H$ simply toggles the bit and $h$ preserves it. The lifted permutation equation holds since both sides toggle the adjusted bit equally. Reading it as a sum of arrow changes in the original coordinate gives exactly the relations of $G$ for $x_i\mapsto\eta_i$. Whenever $L$ has a pair of equal parity, this character is onto $C_2$. In particular every odd-order $G$ has already been covered by the two-bank bound.

Suppose now $\eta$ is onto. The presentation $\widehat G$ with the doubled permutation table is
$$
                       \widehat G\simeq \ker\eta*\mathbb Z .
$$
Indeed take the Schreier graph of the character with two vertices $e$ and arrows $x_{i,e}$ to $e+\eta_i$. Each relator starting at either vertex reads precisely the doubled word, because the $H$ moves are the labelled arrows, with an inverse using the inverse arrow at its preimage. Explicitly, starting at $e$ the successive positive-source sheet names in $x_i x_{Hi} x_{Ji}^{-1}x_{KJi} x_{Ki}^{-1}$ are
$$
          e,\quad e+\eta_i,\quad f,\quad f,\quad e,\qquad
          f=e+\eta_i+\eta_{Hi}+\eta_{Ji}.
$$
The Reidemeister–Schreier presentation of $\ker\eta$ sets one connecting arrow to one. Retaining all arrows adds one free generator: use the connecting arrow as root path to the second vertex, changing each other arrow to its based loop. The doubled relators then become conjugates of the based words, since the root paths telescope.

## Two extra dimensions suffice

Name the adjusted banks $E_i=(i,0)$ and $O_i=(Pi,1)$ so the doubled $P$ pairs equal indices. The doubled $L$ also exchanges banks. With $n=2m$ indices per bank, the data for the [matching equations](an-arbitrary-parity-exchanging-matching-over-the-long-return.md) are
$$
 a=h,\qquad b=PhP,\qquad g=PL,\qquad s=ga,\qquad c=s^{-1}b,\qquad U=c^{-1}ac.
$$
Here $ab=K^2$ has two cycles and $\kappa(b)+\kappa(U)=n+2$. The permutation and word eliminations use only the two matching laws and the numerical equation, so still give $Q=c^3=bUb^{-1}U^{-1}$ and both periodic quotients of $\widehat G$.

As in the [two-quotient argument](two-periodic-quotients-force-a-single-commutator-cycle.md), put $A=\operatorname{Orb}(b,Q)$ and $B=\operatorname{Orb}(U,Q)$. If $t$ counts the cycles of $c$ with length divisible by three, then the two permutation Euler inequalities now give
$$
                      |A|+|B|\ge\kappa(c)+2t+2.
$$
The rational rank of $\widehat G$ is one since $G$ is finite. Consequently each of $|A|,|B|$ is at most $\kappa(c)+1$.

For either partition the affine test gives a space of assignments of dimension at least the number of classes minus $t$. Its dimension is at most **two**. Indeed the linear part of each group element is fixed across the assignments, since each class generator maps to a transformation of linear part $\omega$. The finite factor $\ker\eta$ fixes a point of the affine line over $\mathbb Q(\omega)$, by averaging any orbit. Once this point is given its whole action is determined. The free generator requires just one further translation parameter.
Every class letter has a fixed preimage in the free product. Evaluating that preimage gives its translation as a linear function of the two parameters by the affine multiplication law.

Thus $|A|,|B|\le t+2$. Using this twice gives $\kappa(c)\le2$, and combining it on one side with the rational bound on the other gives
$$
                \kappa(c)+2t+2\le (t+2)+(\kappa(c)+1),
$$
so $t\le1$.

## Returning to the original parity

The doubled table has a further identity:
$$
              c=(PLh)^{-1}(PhP)=h^{-1}LhP .
$$
It is a product of two perfect matchings. Following their alternating circuits shows that its cycles occur in pairs of equal length, including the singleton pair on a common edge. Thus $t$ is even. It must vanish, and $c$ has exactly two cycles. Its cube $Q$ has the very same cycles as sets.

Now $b,U$ have at least two joint orbits since their cycle incidence graph has $n$ edges and $n+2$ vertices. They have at most two because they generate $Q$. Thus both preserve each of the two $c$ cycles. So do $a=cUc^{-1}$, $s=bc^{-1}$ and $g=sa^{-1}$. But $ab=K^2$ has the two original parity classes as its cycles. These are therefore the two $c$ cycles, and $PL=g$ preserves them. This forces $L$ to exchange parity, contradicting the nonzero character.

Hence **every finite case exchanges parity**, with no restriction on the order of $G$. The two-bank Catalan bound applies. For fixed named coefficients the simultaneous centralizer is contained in that of $K$, of order $2m$, proving the named bound.

[Checks of the lifted words, paired cycles and parity recovery](verify_doubled_long_return.py)
