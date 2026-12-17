# An exact count for mirrored station comparisons

Use the [four-comparison chart](visible-chords-in-the-doubled-positive-comparison.md) in the numerical order \(L_1^0,L_1^1,\ldots,L_h^0,L_h^1,R_h^1,R_h^0,\ldots,R_1^1,R_1^0\). Given \(\tau\in S_h\) and \(S\subseteq[h]\), the hidden involution \(u\) takes \(L_i^v\) to \(R_{\tau i}^{v+F_i}\), where \(F_i=0\) on \(S\) and \(1\) elsewhere, in binary arithmetic. The left doublet at \(i\) reads \(x_i\) and the right doublet at \(j\) reads \(x_{\tau^{-1}j}^{-1}\). A station consists of the four slots with the same index.

There exists a noncrossing \(B\) preserving each station and giving a trivial group if and only if

1. \(\tau\) is increasing on \(S\).
2. Each cycle of \(\tau\) contains at most one index outside \(S\).

Exactly \(\binom{2h}{h}\) named inputs \((\tau,S)\) therefore succeed, allowing a fresh comparison for every input. This count precedes the cost of forgetting markings.

A crossing among visible chords is precisely an inversion of the bijection \(S\to\tau S\). Thus the first condition is necessary even for unrestricted \(B\). When it holds, \(W(Ku)\) kills exactly the visible generators.

Write \(w_C=\prod_{i\in C}x_i\) in forward order along each \(\tau\)-cycle. In the quotient by all \(w_C\), substituting \(x_i=z_i^{-1}z_{\tau i}\) gives free potentials, with one \(z_i=1\) per cycle. Partial products along the cycle give the inverse substitution. Moving along a hidden track records the difference of the potentials at its departure and arrival stations in either direction. Each station-preserving \(B\)-step leaves the potential unchanged. Thus all \(Bu\)-cycle words vanish in this quotient. After setting visible letters to one, a cycle containing \(k>0\) omitted indices leaves a free group of rank \(k-1\). This proves necessity.

Conversely transpose \(L_j^0\) with \(R_j^{F_{\tau^{-1}j}}\) at every station and fix the other slots. These transpositions are nested. The \(Bu\)-cycles on the selected left slots read precisely the words \(w_C\). Thus the above quotient is the exact group for this selector. Under the two conditions each remaining letter has a unit relation and the four-comparison transfer gives a sphere.

Prescribe equal-sized subsets \(S,T\). The increasing partial bijection \(S\to T\) is unique. Its components are cycles and paths, including isolated vertices as paths of length zero. Each path has exactly one missing outgoing arrow and one missing incoming arrow. The second condition forces each path to close to itself. Summing \(\binom hs^2\) over \(s\) gives the count.

## Allowing the comparison to join stations

Join stations whenever a \(B\)-step runs between them. Let \(t=h-b\), where \(b\) counts components including isolated stations. Let \(c\) count the \(\tau\)-cycles and \(a\) count components after also joining every \(i\) to \(\tau i\). With \(d=h-|S|\), every successful input satisfies
\[
 d-\#\{C:C\text{ is a cycle of }\tau,\ C\not\subseteq S\}\ \le\ t-c+a .
\]
Binary assignments \(x_i=z_i+z_{\tau i}\) form a space of dimension \(h-c\). Requiring \(z\) constant on the station joins restricts this space to dimension \(b-a\), since the kernel of this difference map on the restricted potentials has dimension \(a\). Every remaining assignment solves all \(Bu\)-rows. On also imposing \(x_i=0\) for \(i\in S\), the loss of dimension in passing from the first space to the restricted one is at most \(t-c+a\). The first intersection has dimension exactly the left side of the displayed inequality. The second consists of binary characters of the full group, which proves the claim.

After recording \(S,T\), the \(d\) paths can be closed by an arbitrary permutation of their endpoints. Its transposition length is exactly the left side above. Therefore at most
\[
 \binom{2h}{h}\,(1+\tbinom h2)^t
\]
named inputs can succeed with at most \(t\) independent station joins. Encode the endpoint permutation by \(t\) transpositions padded with identities. Choosing \(B\) adds at most a Catalan factor on \(4h\) slots. The range \(t=O(h/\log h)\) is exponentially bounded, and for \(t=0\) the bound on named inputs is attained exactly.

The [verifier](verify_mirror_station_permutation_criterion.py) forms the actual cycle words and checks the selector through six stations. At two stations, the transposition \(\tau=(1\,2)\) with both flips set fails the second condition. The nonlocal page \((0\,2)(3\,4\,5\,6\,7)\), using zero-based numerical slot indices, directly kills both heights. This is the smallest example in which joining stations changes the answer.
