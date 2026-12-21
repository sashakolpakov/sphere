# One mask and one fixed cycle length in the universal positive square

Permutations compose rightmost first. In the
[two-rotation test](two-rotations-on-the-active-letters-of-the-positive-square.md)
in the flag mother $\Gamma=A_4*_{C_3}S_3$ one can require **every Q cycle to have length six and every r bit to
be one**. This is still universal. The same rows do not in general
satisfy the numerical test in the
[middle-letter deletion](deleting-middle-letters-in-the-five-turn-mother.md).

## Direct substitution

Take the [matching square](an-involution-and-short-cycles-in-the-universal-twisted-square.md),
with permutation D₀ and involution B₀. Every D₀ cycle hits a moved
site of B₀. Keep the 2s moved sites. Write B for their perfect
matching, R for first return of D₀ and H for the subset of arrivals
preceded by a nonempty gap of fixed sites. Write h=|H|.
The same construction applies to an arbitrary two-rotation input
on s letters. Use its two banks of active sites, with R the two
permutations together and B exchanging copies, inserting a fixed
site after each zero bit.

On the old names i and two further copies a_i,b_i define
```
 P i = R i,       P a_i = b_i,      P b_i = a_{B i},
 Q i = a_i,       Q a_i = b_i,      Q b_i = B i.
```
Use k=6s names. Put E={b_i for all i} ∪ H. Set l_j=[P j outside E],
and r_j=1 everywhere. Thus Q has s cycles of length six. Transitivity
of R,B gives transitivity of P,Q.

The presentation is unchanged. Denote the letters by x_i,y_i,z_i
on i,a_i,b_i and put X_i=x_i off H and X_i=1 on H. Its three rows are
```
       x_i X_{R i} y_i=1,     y_i z_i=1,     z_i y_{B i} x_{B i}=1.
```
Hence y_i=y_{B i}x_{B i} and y_{B i}=y_i x_i, giving
x_{B i}=x_i⁻¹. Substituting y_i=(x_i X_{R i})⁻¹ gives
X_{R B i}=x_i X_{R i}. These are exactly (4) of the
[positive triple substitution](positive-triples-with-fixed-letters-in-the-universal-twisted-square.md#the-group-before-changing-the-banks),
including the fixed-site convention. Conversely they give the
unique extension by the displayed y_i and z_i=y_i⁻¹.

For the numerical test put **all** D₀ cycles on the first bank.
Apply the [twelve-site replacement](positive-triples-with-fixed-letters-in-the-universal-twisted-square.md#replacing-a-pair-on-one-bank)
to every B pair. At a pair i,j=Bi its new first-bank active names
0,2,1,3 are a_i,b_i,a_j,b_j. Its second-bank cycle (4,6,9,5,7,8)
is paired in order to a_i,b_i,j,a_j,b_j,i. The only new gaps in
the first bank end at b_i,b_j. This gives exactly P,Q and the
chosen masks on compression. The replacement increments the
three coefficient counts by 7,1,4 per pair on twelve new sites,
so preserves the coefficient equality. By the two-rotation first
returns this is precisely c(PQ)+c(L_P L_Q)=k+2. The same argument
works with arbitrarily long gaps on the old cycles.

The inverse only needs constant marks. Keep the old i sites,
recover R=P on them and B=Q³ there, and use the l bits to restore
gaps. In the flag input each gap has length one. For a two-bank
input one also marks the old bank at each i.

## Flag profile and growth comparison

Let A★_{k,t} count passing classes with this one mask and six-cycle
restriction, t being the number of zeros. Put m=12N. For some
absolute L,
```
    A★_{k,t} ≤ 96(2k+t) S_{6(2k+t)},
    S_N ≤ L^N sum_{30m ≤ t < 35m} A★_{90m,t}.
```
Indeed the first inequality is the original two-rotation bound.
For the second, the [flag input using insertion I throughout](an-involution-and-short-cycles-in-the-universal-twisted-square.md#insertion-i-throughout) has s=15m, h<5m, and thus
k=90m, t=30m+h. The inverse just proved and the original flag
inverse cost only exponential marks. To see this also for named
prefix inputs, the pair of prefixes costs exponentially many
choices, and for fixed transitive coefficients at most their
common centralizer of size at most 30m+h is lost by renaming.

Here P has 15m four-cycles, m/2 twelve-cycles and 4m/3
eighteen-cycles by the [four old role circuits](positive-triples-with-fixed-letters-in-the-universal-twisted-square.md#applying-the-substitution-to-the-flag-action). The cycles of
γ=QP consist of s transpositions on b and one doubled cycle for
each BR cycle because γ i=a_{R i} and γ a_i=B i. Before the
all-I insertions BR is conjugate to the old node rotation, having
9m two-cycles and 4m three-cycles. Hence γ has 15m two-cycles,
9m four-cycles and 4m six-cycles. The double rotation count is
62m+2.

## The numerical difference in the five-turn mother

For the deletion test take π=Q, μ=P, σ=πμ⁻¹ and retain the
middle factor exactly off E. This gives the identical rows.
Write α=π²μ⁻¹, γ=πμ and use W and Q₅ for the three-bank
permutations W and Q of the deletion test. In particular
cW=cα+cγ. Directly
```
       α a_i=a_i,     α i=b_{R⁻¹i},     α b_i=B i.
```
Thus cα=2s+c(BR⁻¹)=2s+c(BR) and cW=3s+2c(BR).

Close the partial α paths after forgetting the arrows out of E,
as in the [exponential deletion bound](an-exponential-bound-for-all-middle-letter-deletions.md).
The closure α₀ consists exactly of (Ri,b_i) for Ri outside H
and fixed sites elsewhere. Put μ₀=α₀⁻¹π², γ₀=πμ₀.
Then cα₀=4s+h. The b slots still give s transpositions of γ₀.
On the other slots one has
```
   γ₀ i        = a_{R i}  if Ri is outside H, else B i,
   γ₀ a_{BRi}  = B i      if Ri is outside H, else a_{Ri}.
```
In particular γ₀ has no singleton and cγ₀≤3s. In fact (π³,γ₀)
is plane in every joint component. For a direct check, compress
the old and a names into their π³ pairs. Draw one edge from
the pair at i to the a pair at Ri whenever Ri is outside H.
The graph has degree at most two. Each edge gives the two
opposite γ₀ steps between these pairs in the displayed formula,
and each missing end gives the internal step across its π³
pair. Thus a path (including an isolated vertex) gives one
γ₀ cycle and a circular component gives two. If z is the number
of circular components there are h paths and
```
   cγ₀=s+h+2z,    o(π³,γ₀)=s+h+z,   c(π³)=3s.
```
Together with cα₀=4s+h these give the stated rotation equality.

Despite that equality the five-turn cycle requirement fails.
From the closure identity cQ₅=cα₀+cγ₀−2ν where ν counts
joins among the E splices from v_j to w_j. Each b pair gives
one γ₀ cycle, and the first splice for either of its two
members joins it to another cycle because π b_i=B i. The H
splices do not touch these cycles. Hence ν≥s and
```
           cQ₅ ≤ 5s+h,     cW+cQ₅ ≤ 8s+2c(BR)+h.
```
For the flag profile c(BR)=13m, and the latter upper bound is
strictly below 151m. The deletion test requires 2k+2=180m+2.
The deficit therefore persists at linear size even though all
rows and their full groups agree.

[Check the permutations, the inverse words and the cycle deficit](verify_quintic_one_mask.py).
