# Simple adjacent pairs are plentiful on full-growth reduced hosts

Use rooted sphere atoms with named face colours and size \(m\) in black/white pairs. Reduce by the ordinary one-chamber donor \(Q_4\), the dual of the boundary of the four-dimensional cross-polytope with its four coordinate colours. Such a reduction deletes a puncture away from the black root and costs seven pairs. Suppose the atom series has positive radius. If \(V\) is the radius of the reduced-host series, then \(V\le(16/\pi-4)^2/16<0.075\), since the non-Hamiltonian donor is absent from all Hamiltonian hosts. We show that outside a subfamily of strictly smaller upper exponential rate, at least one reference colour has **more than \(0.30m\) usable simple adjacent pairs, even after protecting the root** for large \(m\). These are actual pairs in the unmodified reduced sphere. This gives a positional comparison at the full-growth scale. [Ordinary chamber reduction and Hamiltonian hosts](odd-four-edge-cuts-and-recursive-chamber-replacements.md)

## Collapsing physical double edges

At size greater than one, two chambers of an atom cannot share three edges, since together they would define a two-edge cut. Form a graph \(L\) on the physical chambers with one undirected bond for each doubled edge. Its components are isolated vertices, paths, or cycles. Any cycle uses every face of its chambers, so in that case it is the whole connected table. Such tables have only a bounded number of rooted colour types at each size, since the two complementary colour pairs alternate along the entire cycle.

Consider a path with at least two internal chambers \(u,v\) joined by one of its doubled bonds. Let \(p,q\) be their path neighbours on the outside of this pair, with \(p,u,v,q\) distinct. If the middle bond has colours \(U\), the two outer bonds have colours \(U^c\). Remove \(u,v\) and join \(p,q\) in colours \(U^c\). This is a proper two-dipole cancellation. In the two complementary colours the components at \(u,v\) are the separate doubled bonds \(pu,vq\), respectively. The sphere is preserved. Any new two-edge cut would lift unchanged to the old table, since a two-edge cut in a coloured bipartite atom candidate has only one colour and cannot split the new doubled bond. The reverse insertion has the same cut property, since the subdivided three-bond path cannot be split by any two-edge cut. Thus both directions preserve atoms. Neither direction affects an occurrence of the ordinary punctured \(Q_4\). Each vertex of such an occurrence must have four distinct neighbours even in the ambient graph. An internal double edge would already occur in the puncture, and an external double edge would give two boundary ports at the same chamber, impossible for this simple cap.

Shorten the interior of each path to zero or one chamber according to its parity, retaining the endpoints. A newly shortened path introduces no extra double bond at its ends beyond the restored path bond. A parallel pre-existing single edge there would give a triple edge in the shortened atom, impossible since both path endpoints survive on a noncycle component. The resulting reduced path graph and all outside incidences are fixed by the endpoint roles and the parities. A reduced double path can be expanded by any number of two-chamber insertions, with a unique coloured result at a given final length. Distinct paths may be expanded independently.

For an exact positive rooted enumeration, temporarily require the black root to have degree less than two in \(L\). It then survives every path reduction. Named colours and this root rigidify the entire connected core. There is a black chamber of degree less than two in every noncycle table, because every simple bond has such chambers at both ends. If an ordinary-donor-reduced table is rooted at a degree-two chamber, the table contains no ordinary donor anywhere, since none can contain that root. A change to a stable black root keeps it reduced. Thus for every size and every length statistic used below, the stable-root enumeration and the original enumeration agree up to a factor of at most \(m+1\), apart from the pure cycles already accounted for.

## A tilted count of the lost pairs

Let \(j\) be the number of pairs after shortening all double paths, \(h\) the number of its nontrivial path components and \(b=m-j\) the total number of inserted excess pairs. The \(2h\) endpoints are distinct so \(h\le j\). A stable-root core contributes exactly
\[
                          t^j(1-u t)^{-h}
\]
to the noncycle series with \(u\) marking \(b\). For \(u>1\) close to 1 take \(q<V\) and put \(t=q/(1+(u-1)q)\). Because \(t/q=(1-ut)/(1-q)\) and \(h\le j\), the displayed contribution is at most \(q^j(1-q)^{-h}\). Sum over cores and take \(q\uparrow V\). The count with \(b\ge\alpha m\) has upper exponential rate at most
\[
                     \frac{1+(u-1)V}{V u^\alpha}.
\]
For every \(\alpha>V\) this is strictly less than \(1/V\) at some \(u>1\), by differentiating at 1. In particular the class with \(b\ge0.08m\) is exponentially smaller.

Write \(w\) for the number of isolated vertices of \(L\), and \(t_0\le h\) for the number of its internal vertices after shortening. Thus \(2j=2h+w+t_0\). The number of physical simple bonds summed over the four possible references is \(2h+2w\): each of the \(2h\) endpoints has two simple faces and each isolated chamber has four. It is at least \(4j/3\) since \(t_0\le h\). One reference therefore supplies at least \((m-b)/3\) simple pairs. Outside the small family just estimated, this is more than \(0.92m/3\) before the possible exclusion of the root pair.

The same good hosts suffice before ordinary donor erasure. For the one ordinary size-eight donor the slot series is \(D=1+t^7 D^{15}\), with host argument \(v=tD^2\) and \(t=v(1-v^7)^2\). This parameter is strictly increasing through \(V<0.075\). A host subseries of radius strictly greater than \(V\) therefore yields, after all nesting, an input subseries of radius strictly greater than \(V(1-V^7)^2\). This also removes bounded host sizes from consideration. The argument uses the same positive branch as for the [single seven-tetrahedron donor](marked-seven-tetrahedron-replacements.md) with the cost and slot count changed.

## Positional comparison

For an ordinary-reduced host of \(m\) pairs with a reference as above, write \(k\) for its number of eligible simple sheets excluding the root pair. The ordinary chamber scheme has \(2m-1\) initial positions, costs seven pairs per occurrence and leaves fifteen child positions. The paired scheme with the same cube has at least \(k\) possible initial positions, costs six pairs per occurrence and leaves seven child positions. All seven new reference bonds are simple, because the six reconnecting faces go outside the punctured cube and the other moving arcs have different endpoint sheets. The two methods insert actual balls. At the level of formal positional records, \(\ell\) ordinary grafts give \(F(2m-1,15,\ell)\) forests compared with \(F(k,7,\ell)\) paired forests, where
\[
             F(h,d,\ell)=\frac h{h+d\ell}\binom{h+d\ell}{\ell}.
\]
For large good hosts \((2m-1)/k\le6.6\). For \(1\le i<\ell\),
\[
 \frac{2m-1+15\ell-i}{k+7\ell-i}
      \le \max\!\left(\frac{2m-1}{k},\frac{15\ell-i}{7\ell-i}\right)
      \le 6.6 .
\]
The prefactor and these \(\ell-1\) factors give a raw ratio at most \(6.6^\ell\). Consequently even an additional factor of \(2^\ell\) in recovering the intended paired records, up to subexponential marks, would cost less than \(13.2^\ell\) before harmless integer rounding. The independently certified rooted atom rate \(\lambda_B\) satisfies \(\lambda_B^3>2861\), so this fits the inverse budget for saving one pair per occurrence. The usual size-saving contradiction would apply on a full-rate family if the smaller outputs avoided the ordinary donor and this inverse bound held across all hosts and records. [Rate and integer-budget proof](one-shore-traces-for-odd-cut-replacements.md#the-unlabelled-sphere-rate)

Only the count of formal positions in the preceding paragraph has been established universally on full-rate inputs. An inverse must distinguish pre-existing paired punctures in the host from newly written ones and recover nested positions from the unmarked output. A binary choice between two currently visible punctures does not prove a global \(2^\ell\) inverse bound. The exact positional inverse on the more restricted three-vertex-strong hosts is given separately. [Six-edge inverse on common reduced cores](paired-bond-splices-and-the-six-cut-inverse.md)

## Existing paired copies on the same erasure

The small density of the ordinary donor makes one layer sufficient for the positional comparison. Marking all ordinary deletions as in the [marked-radius proof](marked-seven-tetrahedron-replacements.md) gives
\[
 \frac{\ell}{m}\longrightarrow\frac{2V^7}{1-15V^7}
\]
at full upper rate, where \(m\) now denotes the reduced host size and the original size is \(m+7\ell\). Indeed the radius in the original size variable is \(V(1-uV^7)^2\) near \(u=1\), giving deletion density \(2V^7/(1-V^7)\) in original size. Both tails outside any fixed tolerance lose exponential rate. In particular \(\ell/m<3\cdot10^{-8}\) suffices at full rate. For \(k\ge0.306m\) the denominator can be replaced by \(\binom{k}{\ell}\), which restricts all paired grafts to distinct original sites. The ratio is at most \([(2m+15\ell)/(k-\ell)]^\ell<6.6^\ell\).

For one such layer the paired cube preserves ordinary-donor avoidance on *every* sphere atom. In an output any two overlapping visible paired cubes form a single pair of rivals, and an occurrence disjoint from all new ones already belonged to the host. The output clusters avoiding all planted clusters yield mutually disjoint old copies in the host by retaining one representative of each. Consequently if the maximum disjoint packing of old eligible paired occurrences in each host has size at most \(p_{\max}\), at a given size the map from a host and a chosen \(\ell\)-subset has inverse multiplicity at most \(2^\ell\binom{p_{\max}+\ell}{\ell}\). This includes recovery of the host itself. [Mixed-cube proof and one-layer inverse](cube-bonds-preserve-the-ordinary-donor-exclusion.md#a-bounded-inverse-for-one-simultaneous-layer)

This estimate also **forces old copies to occur** under the finite-rate assumption. Fix a reference colour and \(\kappa>0\). For reduced hosts of size \(m\) with at least \(\kappa m\) available simple sites let \(p(H)\) be the largest number of pairwise-disjoint old visible paired cubes outside the root sheet. For every \(\delta<\kappa V^6/2\), the subclass with \(p(H)\le\delta m\) has upper rate strictly below \(1/V\). Choose \(\epsilon>0\) so small that
\[
                        \frac{\kappa-\epsilon}{2(\delta+\epsilon)}>V^{-6}.
\]
Put \(l=\lfloor\epsilon m\rfloor\) and insert one layer at \(l\) distinct sites. Per input the ratio of available choices to maximum inverse multiplicity is at least
\[
              \frac{\binom{\lceil\kappa m\rceil}{l}}
                        {2^l\binom{\lfloor\delta m\rfloor+l}{l}}
                \ \ge\ \left(\frac{\kappa-\epsilon}{2(\delta+\epsilon)}\right)^l .
\]
All outputs are still ordinary-reduced and have size \(m+6l\). Their upper rate is at most \(1/V\), proving the strict rate loss for the proposed input subclass. This is a one-layer counting argument and makes no assumption about independence of existing paired occurrences. There are only four colours, so the loss holds simultaneously for all rich references.

Take \(\kappa=0.306\), using \((1-0.08)/3>0.306\) with room to protect the root for large hosts. On any full-rate sequence, outside an exponentially smaller class, every reference with at least this many positions has at least \(1.01\ell\) pairwise-disjoint old visible paired cubes for the \(\ell\) ordinary deletions on that input. Indeed the limiting lower ratio can be approached from below by
\[
                \frac{\kappa(1-15V^7)}{4V}>1.0199
                  \qquad(0<V<0.075).
\]
Use fixed small tolerances in both estimates and transfer the bad reduced hosts back through the ordinary restoration. There is at least one such reference on the same full-rate family.

Thus the lower-bound search has both a place to write and an unavoidable existing population at the same places in the counting model. The one-layer construction preserves the ordinary exclusion and can encode the positional forests with a raw factor below \(6.6^\ell\). To exploit the saved pairs it still needs a joint decoding of old and newly used occurrences. Treating the old count as negligible fails precisely in the finite-growth case that a proof by contradiction must address.

In fact multiplying the two separate worst-case estimates cannot by itself certify the size saving at any finite rate. Pass to a full-rate subsequence with \(k/m\to\alpha\ge0.306\), using a fixed reference and arbitrarily small tolerances in the preceding argument. Then the count \(p\) of disjoint old copies has limiting lower ratio to \(\ell\) at least \(\alpha(1-15V^7)/(4V)\). The positional numerator is at least \(\binom{2m-1}{\ell}\), by taking just flat ordinary grafts. Therefore the product of the raw positional ratio and the generic inverse allowance \(2^\ell\binom{p+\ell}{\ell}\) has limiting lower bound on its \(\ell\)-th root of
\[
 \frac4\alpha\left(1+\frac{\alpha(1-15V^7)}{4V}\right)
      =\frac4\alpha+\frac{1-15V^7}{V}
      >\frac1{V(1-V^7)^2}=\lambda_B .
\]
Here the two binomial ratios are bounded below termwise by \(((2m-1)/k)^\ell\) and \((1+p/\ell)^\ell\), respectively. The strict inequality uses \(0<V<0.075\), \(\alpha\le1\), and \((1-x)^{-2}\le1+3x\) for \(0\le x\le0.01\). The left side prices an **upper estimate** on ambiguity. The actual inverse need not attain it. To close the gap, it would suffice to recover information that the independent choice of a planted cluster and its representative discards.
