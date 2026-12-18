# The unrestricted sphere count inside consecutive-pair clock actions

On 2n sites use the numerical cycle z=(r₀ s₀ r₁ s₁ … rₙ₋₁ sₙ₋₁) and the consecutive matching R=∏(rᵢ sᵢ). Write L(i)=i+1 modulo n. For even n fix a noncrossing perfect matching η in the L-order and a permutation u with u⁻¹≤L in transposition order. For arbitrary v define

    T(rᵢ)=s_{ηi},     T(sᵢ)=r_{Li},
    q(rᵢ)=s_{ui},     q(sᵢ)=r_{v⁻¹i}.

Let F(n,η,u) count the v for which the three positive cycle systems W(q), W(Rq), W(Tq) kill all the site generators. The unrestricted sphere count has unbounded normalized logarithm if and only if log F(n,η,u)/n is unbounded over these choices with F positive. The statement still holds if F counts only inputs with ⟨R,q⟩ transitive. In particular the connected coefficients L₂(n) for one fixed consecutive-pair profile [retain the unrestricted question](connected-counts-for-consecutive-blocks-on-a-mother-group-clock.md). This specializes both the second clock prefix and one packet of the moving row.

Use the [square-bouquet transfer](square-relators-in-a-bouquet-model-for-the-mother-group.md). It takes a paired sphere registration (u,v,η) with connected ⟨u,η⟩ on n sites to the native matchings 1,t=ab,a,y=aw on 2n sites. Here b=R, while a acts by L on the r-bank and η on the s-bank, and w acts by u on the r-bank and v⁻¹ on the s-bank. The circle construction ensures η≤L and u⁻¹≤L after a simultaneous relabelling to numerical order. Connected paired registrations of this kind retain the unrestricted inventory by the connected-residue and transversal-matching steps in that transfer.

Identify the shores by t instead. Left multiplication by t⁻¹ and reordering the matchings now give exactly 1,R⁻¹,T⁻¹,q with R=b, T=t and q=bw. Indeed t⁻¹a=b. The comparison D=R⁻¹T=bab acts by η on the r-bank and L on the s-bank. Thus ⟨R,T⟩ contains D and is transitive. The new anchor is plane by rebasing, also by c(R)+c(T)+c(D)=n+c(Lη)+1+c(η)=2n+2. Both R and T are prefixes of z. In fact let U fix r-sites and act by L on s-sites. Then z=RU, U≤D, |U|=n−1, and the incidence graph of R,U is a tree. Apply the [clock factorization](spanning-trees-count-the-common-clocks-in-two-packet-actions.md). Also ⟨R,q⟩=⟨b,w⟩ is transitive for the transferred inputs: b identifies the corresponding banks, and the resulting steps on indices are u and v⁻¹ from the connected original (u,v) anchor. These are actual connected summands of the consecutive-pair count.

The collapsed-anchor presentation is exactly W(q), W(Rq), W(Tq). For fixed η and u different v give different moving rows on a connected fixed anchor. Consequently S₄ₙ≥F(n,η,u)/(96n), using the 2n-site transitive centralizer and 48 colour and shore choices. Conversely the numerical rows recover η,u,v directly by their bank restrictions. There are at most Cat(n/2) choices for η and Cat(n) for u. Each original paired input has at least one permitted numerical reading, and no reading can give two nonisomorphic paired inputs. Thus a uniform exponential estimate for these F transfers back through the square construction even with the extra ⟨R,q⟩ transitivity requirement.

There is a direct calculation of F using just n letters. On the r-bank the Rq and Tq cycles are u and Lu. Their cycle incidence graph is connected because ⟨u,Lu⟩ contains L. It is a tree because u⁻¹≤L gives c(u)+c(Lu)=n+1. Leaf elimination kills all r letters. The same two rows on the s-bank are v⁻¹ and ηv⁻¹. Starting at s and following q twice reads uv⁻¹ after the intervening r letter dies. Thus the remaining family is W(uv⁻¹), and the exact undoubled presentation is

    ⟨Y₀,…,Yₙ₋₁ | W(v⁻¹), W(ηv⁻¹), W(uv⁻¹)⟩.

This holds before testing the group, for every proposed v. The extra ⟨R,q⟩ condition on these variables is precisely transitivity of ⟨u,v⟩.

The [native verification](verify_consecutive_pair_clock_transfer.py) compares the rebased tuple with the square tuple up to isomorphism, checks both transitivity tests and reads the old inputs back from the numerical clock.
