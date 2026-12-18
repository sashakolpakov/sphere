# Coupling cyclic rail packets by terminal matchings

Work in the [quartet rail presentation](cyclic-return-groups-on-the-two-rails-of-the-quartet-path.md). Use its equivalent numerical coordinates $x_i=c_{\pi i}$, with $x_n=1$, $x_{\pi i}=x_i^{-1}$ and equal increments $x_i^{-1}x_{Ti}=x_{Pi}^{-1}x_{TPi}$ on each pair of $P=\pi\delta\pi$. Set $Q=TPT^{-1}$, so $\delta=\pi P\pi$ and $\phi=\pi Q\pi$ must both be noncrossing.

## A free substitution with a two-letter square

Take an odd number $k$ of packets. Each has six ordinary indices $a=0,\ldots,5$ followed by a terminal $a=6$. The full numerical cycle $T$ advances through each packet, then enters the next packet in the long order $S$. Write $n=(k-1,6)$ for its last site. On ordinary sites use

\[
 D=(0\ 3)(1\ 4)(2\ 5),\qquad
 \pi_0=(0\ 5)(1\ 2)(3\ 4),\qquad
 \pi(j,a)=(\rho j,\pi_0 a)
\]

where $\rho$ is any involution of the packets. On terminals use $\pi(j,6)=(\kappa j,6)$, where $\kappa$ pairs all but $k-1$, which it fixes. Let $\delta$ consist of the consecutive ordinary pairs in each packet and a noncrossing matching $\alpha$ on the terminals fixing $k-1$. Then $P$ restricts to $D$ in every ordinary packet and to $P_*=\kappa\alpha\kappa$ on the terminals.

Before imposing the terminal increments, terminal inverse identifications, and $x_n=1$, the group is **free on the terminal values $X_j=x_{j,6}$**. The value at the other end of each packet is

\[
              U_j=x_{j,0}=(X_j X_{\rho j})^{-2} X_j .              \tag{1}
\]

For the proof write $u_a=x_{j,a}$ for ordinary values, $U=u_0$. The three interior increment equations say $u_{a+3}=Z u_a$ for $a=0,1,2,3$, interpreting $u_6=X_j$. Thus $X_j=Z^2 U$. Use $v_a,V,W$ in the partner packet $\rho j$. Its ordinary values satisfy $v_{\pi_0a}=u_a^{-1}$. In particular $W u_1^{-1}=v_5=U^{-1}$ and $W u_2^{-1}=v_4=U^{-1}Z^{-1}$. The equations at $v_0=u_5^{-1}$ and $v_3=u_4^{-1}$ then give $U^{-1}ZU=W$ and $V=U^{-1}Z^{-3}$. Consequently $X_j X_{\rho j}=Z$. All ordinary values have now been expressed back in the two terminal values. Conversely these formulas give $u_1=UW$, $u_2^{-1}=W^{-1}U^{-1}Z^{-1}$ and their left $Z$-translates; the displayed identities verify all partner equations. If $\rho j=j$, they give $Z=X_j^2,\ U=X_j^{-3}$ and the same inverse substitutions.

The path test on the whole set reduces to $\langle\kappa,S\kappa S^{-1}\rangle$ being transitive. In the local path of $\pi_0$ and its shifted matching, the two missing endpoints are the start and the terminal. Each of its six steps exchanges packet index by $\rho$, so following that segment carries a start to the terminal of the same packet. Only the matchings of the ends remain. On terminals they are $\kappa$ and on starts $S\kappa S^{-1}$.

Subject to that path test and both noncrossings, the remaining group has exactly the terminal equations

\[
       X_{k-1}=1,\qquad X_{\kappa j}=X_j^{-1},\qquad
       X_j^{-1}U_{Sj}=X_{P_*j}^{-1}U_{SP_*j}.
\]

## Which terminal data can be registered

Inside each packet $\phi$ has a port for an ordinary-to-terminal pair, a second port for a pair between two ordinary sites in different packets, then its terminal, in that order. In the six-site example these are positions $\pi_0(3)=4,\ \pi_0(0)=5,\ 6$. Call the ports $a_j,b_j$ and the terminal $t_j$. The remaining ordinary pairs inside the packet can be suppressed when testing the following necessary conditions. The $a,t$ pairs connect $t_j$ to $a_{\gamma j}$ for $\gamma=\rho\kappa$. On the $b$ ports the matching is

\[
                         \beta=\rho S P_* S^{-1}\rho .
\]

The noncrossing $a,t$ pairs partition the circle disk into regions. The region incident to the interval $a_j,b_j,t_j$ has exactly the $b$ ports in the $\gamma$-cycle of $j$. Indeed following its boundary alternates a forward interval from $a_i$ to $t_i$ and a matching edge to $a_{\gamma i}$. Thus $\beta$ preserves each such cycle and is noncrossing in its cyclic order. The cycles of $\gamma$ themselves follow the numerical circular order or its reverse, as their successive pairs are drawn by disjoint chords joined at the short intervals. In particular the $a,t$ matching has at most a Catalan number of possibilities.

Conjugation by $\rho$ permutes the cycles of $\gamma$ and reverses their cyclic orders. Thus $\rho\beta\rho$ still has at most an exponential number of possibilities on each cycle, uniformly over the possible permutation of cycles. This bounds the choices of $P_*$ by $C^k$. With $P$ recorded, the [four-matching transporter](two-eulerian-graphs-for-the-quartet-rail-stabilizer.md) determines $\pi$ from the two noncrossing matchings on a pass, up to at most exponentially many choices (in fact the transporter is unique after fixing $n$). Thus (1) does not free a factorial terminal matching in this assembly.

## Different interior matchings and the parity of a registration

More generally give each packet $b$ ordinary sites, $b$ even, followed by a terminal. Allow arbitrary ordinary matchings $P_j$ internal to each packet and let the ordinary part of $\pi$ register partner packets by any bijection $h$ whose partner registration is $h^{-1}$. The terminal matching $P_*$ and the permutation $\rho$ of packets are as above. In a pair of packets the two ports in the destination of $h$ occur at

\[
                   a=h(1+P_j(b-1)),\qquad b'=h(0).
\]

The ordinary $\delta$ pairs in that destination are $h(i),h(P_j i)$. Its internal $\phi$ pairs connect $h(i+1),h(P_j i+1)$ except for the pair involving the last site. The ports $a,b'$ are precisely the unused ordinary sites in the latter partial matching.

The port $a$ is externally exposed, since it is paired to a terminal. All $b'$ ports except the unique fixed one are also externally exposed, since each is paired to a $b'$ in another packet. Therefore, apart from the pair of packets containing the fixed port, the two unmatched ports are outside all the internal arcs. The smaller of them has even numerical index and the larger odd. All ordinary $\delta$ pairs and all internal $\phi$ pairs then join opposite parities.

On a passing pair the registration $h$ must interchange numerical parities at every site. Here is a binary character proving it. In the source packet assign

\[
                         x_i=f(i\bmod2,h(i)\bmod2)
\]

for an affine function $f$ on $\mathbb F_2^2$. Assign its $h(i)$ partner the same value. Both coordinate functions satisfy every interior increment condition at ordinary steps: the first has constant increment on its own packet; the second flips across both paired starts and paired ends because the corresponding $\delta$ and $\phi$ pairs join opposite parities. At the source terminal extend the parity pair by $(0,h(0)\bmod2)$, also the value of the parity pair at the start. This extension satisfies the final interior increment because the other port has opposite parity to $h(0)$. At the destination both end values analogously use $(h^{-1}(0)\bmod2,0)$ in the same source coordinate convention.

If $h$ mixes parities, all four coordinate pairs occur. Some nonzero affine $f$ vanishes at those two prescribed pairs. It gives a nonzero character, zero at both ends of both packets and zero elsewhere, so all terminal relations also vanish. For a self-partner take $f$ symmetric with this vanishing property, which exists since the two prescribed pairs are interchanged. If $h$ preserves parity, the first coordinate gives a nonzero character with the same vanishing. This proves the assertion. Distinct offending packet pairs give independent characters.

It follows that $h(0)$ is odd, so $a<b'$ in every packet except possibly the two exceptional ones. The preceding region count applies again after omitting their $b'$ ports and their partners, with only a polynomial additional cost to record those pairs. In particular for a fixed even packet width the entire stock of passing registrations remains exponential, even when the two sides use different local matchings. The same count applies after recording the internal $P_j$ at variable widths. This argument assumes that ordinary matchings stay internal. Extra matching edges between ordinary sites of different packets change the parity equations.

[Verification of the nonlinear substitution and port characters](verify_coupled_rail_packets.py)
