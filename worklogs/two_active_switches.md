# All changes at two active sites of the twisted square

Keep \(Y,Z\) fixed on \(n\) sites and let \(X=\operatorname{supp}Z\).
Call a solution of \(D^2=YDZ\) rigid if
\(x_i+x_{Di}=x_{Zi}\) has only the zero binary solution. Products
act rightmost first.

**Classification.** If distinct rigid solutions \(D,D'\) differ on
at most two sites of \(X\), they differ by exactly the
[eight-site switch](adaptive-eight.md#the-local-rule-and-its-group).
There is no restriction on their differences outside \(X\).
Consequently every connected component under arbitrary such
state-dependent changes has size at most \(3^{n/12}\), and this
is sharp even with trivial groups and a common prefix clock.

## The active arrows determine the whole permutation

Write \(E\) for the partial injection on \(X\) recording the
arrows of \(D\) between sites of \(X\), and \(R=\operatorname{im}E\).
Even over arbitrary groups the original presentation reduces to
letters on \(R\), with \(x_j=1\) on \(X\setminus R\), and
\[
                     x_i x_{Ei}=x_{Zi}\quad(i\in\operatorname{dom}E).
                                                               \tag{1}
\]
Indeed rows outside \(X\) kill all letters outside \(D X\).
For \(i\in X\) with \(Di\notin X\) solve for the remaining
letter at \(Di\). It occurs in no other remaining row.

For rigid solutions, \(E\) determines \(D\). On \(X\setminus R\)
we have \(Dj=Yj\), since the preimage of \(j\) is fixed by \(Z\).
The unknowns on \(X\) now lie at terminals
\(j\in R\setminus\operatorname{dom}E\). They satisfy
\[
                       Dj=Y D Z E^{-1}j .
\]
A cycle of the dependency \(j\mapsto ZE^{-1}j\) among terminals
would give a nonzero binary solution of (1) by putting ones on
the cycle alone. Indeed none of the marked sites is a row index,
and the rows with a marked second letter are exactly those with
a marked right side. So these dependencies determine all remaining
images in \(X\). Finally \(D=Y(DZD^{-1})\), where the conjugate is
known from \(D\) on \(X\).

## Two-site comparison

Write \(D'=Dp\), \(W=\operatorname{supp}p\),
\(S=W\cap X\), and \(U=S\cup Z^{-1}S\). We have
\[
       \alpha=D^{-1}pD=Z^{-1}pZp^{-1}=\sigma p\sigma^{-1}p^{-1},
                                                               \tag{2}
\]
where \(\sigma\) agrees with \(Z^{-1}\) on \(S\) and is completed
on \(U\), fixing the complement. This works since every other
site of \(W\) is fixed by \(Z\). In particular \(S\) is nonempty.

The active part of \(\operatorname{supp}\alpha\) is precisely \(U\).
The symmetric difference of \(S,Z^{-1}S\) is included, and no
other active sites outside their union occur. If \(i\in S\) and
\(Zi=j\in S\) but \(\alpha i=i\), then
\(p^{-1}j=Zp^{-1}i\). Hence \(p^{-1}i\) belongs to \(S\), so is
\(j\) since \(|S|\le2\). The displayed identity now gives
\(p^{-1}j=i\) and \(Zj=i\). On this pair \(p\) and \(Z\) are
the same transposition, and their remaining supports are disjoint,
contradicting (2). This proves the assertion, which applies also
to the reverse comparison with \(D',p^{-1}\).

Since \(D\) sends \(\operatorname{supp}\alpha\) onto \(W\), all
arrows of \(E\) starting in \(U\) land in \(S\), and all arrows
ending in \(S\) start in \(U\). The same holds for \(E'\) of
\(D'\). Arrows starting outside \(S\) are identical for the two
states. For each state restrict (1) over the binary field to
vectors supported on \(S\cap R\) (respectively \(S\cap R'\)).
Only rows indexed by \(U\) ending in \(S\) can contribute. The
resulting square system must be nonsingular.
\[
     x_j=x_i+x_{Zi}\qquad(i\to j\text{ among those arrows}).   \tag{3}
\]
All sites outside the selected variables have value zero.
For \(S=\{u\}\), an arrow to \(u\) from \(u\) or from
\(Z^{-1}u\) gives a zero row. So both states have no such arrows,
which would give \(E=E'\), impossible.

Let \(S=\{u,v\}\). Consider the three possibilities for its
preimages under \(Z\).

### Both preimages outside

Write \(P=Z^{-1}u, Q=Z^{-1}v\). In each state two incoming
arrows to \(S\) would permit both bits one in (3), since
\(x_i+x_{Zi}\) is a single bit. A single arrow must go from
\(u\) or \(P\) to \(v\), or from \(v\) or \(Q\) to \(u\).
Arrows at \(P,Q\) do not change. Since \(E\ne E'\), after
interchanging states or names suppose \(Du=v\). Both \(DP,DQ\)
are then fixed by \(Z\).

In (2) we have
\[
             \alpha=(P\ u)(Q\ v)(P\ pu)(Q\ pv).
\]
If \(pu=v\), then \(\alpha v=u\), so \(pDv=Du=v\) and
\(Dv=u\), excluded above. Likewise \(pv=u\) gives
\(\alpha u=v\) and \(Dv=u\). Hence both \(pu,pv\) are
fixed by \(Z\). Then \(\alpha=(u\ P\ pu)(v\ Q\ pv)\).
The two three-cycles of \(p\) must separate \(u,v\), since
otherwise one maps to the other. Write
\[
                  p=(u\ b\ d)(v\ c\ a).
\]
From \(D\alpha=pD\) and \(Du=v\) we get \(DP=c,Db=a\).
The cycle \((v\ Q\ c)\) must map onto \((u\ b\ d)\);
both \(Dv,DQ\) are outside \(X\). Thus \(Dc=u,Dv=b,DQ=d\).
The strings in \(D\) are
\[
                    P,c,u,v,b,a,Da\qquad Q,d,Dd .
\]
In \(Dp\) they are \(P,c,Da\) and \(Q,d,v,u,a,b,Dd\).
These are exactly the two lines of the eight-site rule after
renaming the four fixed sites and reversing the change.

### One preimage inside

Take \(Zv=u\), \(ZQ=v\) with \(Q\) outside. In this case
\[
                         \alpha=(u\ v\ Q)(pu\ Q\ pv).
\]
If \(p\) swaps \(u,v\), this is a three-cycle. If just one of
\(pu=v,pv=u\) holds, it is two transpositions. Neither case has
the cycle type of \(p\), which exchanges the two sites in the
first case and has a cycle of length at least three in the
second. Thus \(pu,pv\) are outside \(X\), and
\[
                       \alpha=(u\ v\ Q\ pv\ pu)
\]
and \(p\) are five-cycles.

In (3) an arrow \(u\to u\) or \(Q\to v\) gives a zero row.
An arrow \(v\to u\) or \(v\to v\) in the first state would
give \(DQ=pDv\notin X\). It cannot be accompanied by an
arrow \(u\to v\), since \(Dv=pDu\) would then be outside \(X\).
Hence it is alone and gives a zero row. The identical exclusion
works in the reverse comparison. We are left with \(u\to v\)
and \(Q\to u\), which cannot both occur since they would give
the same binary equation. As the latter is unchanged, we can
assume \(Du=v\) after exchanging states. Then
\(DQ=p^2v\) and \(Dpv=p^3v\). The distance from \(v\) to
\(u\) in the five-cycle of \(p\) is either two or three.
The former gives the excluded joint occurrence, the latter
gives the excluded \(D'v=u\).

### Both preimages inside

Here \(Z\) swaps \(u,v\) and \(\alpha=(u\ v)(pu\ pv)\).
A singleton incoming arrow to \(S\) gives a zero row in (3).
If both \(pu,pv\) lie outside \(S\), the two transpositions
of \(p\) each have one site in \(S\). As \(D\) carries the
\(\alpha\)-cycle \((u\ v)\) to one such transposition we get
exactly one incoming arrow, impossible. If \(p\) swaps
\(u,v\) then \(\alpha=1\). In the last possibility the two
permutations are three-cycles on the same three sites, and \(D\)
preserves that set. It must therefore send both sites of \(S\)
into \(S\) to avoid a singleton incoming arrow. But then \(Dp\)
sends just one there. This exhausts the possibilities.

[Local arithmetic check](verify_two_active_switches.py)
