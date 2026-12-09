"""Rebuild exact census tables, OLS diagnostics and plots, including published n=10."""
import csv, json, math, pathlib, hashlib
from fractions import Fraction
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
ROOT = pathlib.Path(__file__).resolve().parent
# Burton, arXiv:1011.4169v2, Table 1 (PDF p.6).
LIT_ONE = [1,3,20,128,1297,13660,169077,2142197,28691150]
LIT_ALL = [2,6,32,198,1903,19935,247644,3185275,43461431]
# Burton--He, arXiv:2303.06321v2, section 1.2, gives cumulative n <= 10.
assert sum(LIT_ONE) == 31017533
LIT_ONE.append(422533279 - sum(LIT_ONE))
assert LIT_ONE[-1] == 391515746
# Denominators below include nonorientable manifolds; no n=10 denominator assumed.
LIT_M_ONE = [3,12,63,433,3961,43584,538409,7148483,99450500]
LIT_M_ALL = [4,17,81,577,5184,57753,722765,9787509,139103032]
ambient = {int(l.split()[0]):int(l.split()[2]) for l in (ROOT/'sphere_census_ambient_oriented.txt').read_text().splitlines()[1:]}
reg = {r['tetrahedra']:r for r in json.load(open(ROOT/'schreier-regina-results.json'))}
mass, connected_mass, rooted_ambient = [Fraction(1)], [Fraction(0)], {}
for n in range(1,11):
    mass.append(Fraction(math.prod(range(1,4*n,2))*3**(2*n),12**n*math.factorial(n)))
    connected_mass.append(mass[n]-sum(Fraction(k,n)*connected_mass[k]*mass[n-k] for k in range(1,n)))
    roots = 12*n*connected_mass[n]
    assert roots.denominator == 1
    rooted_ambient[n] = int(roots)
# Independent subgroup recurrence checks the weighted connected-series denominator.
f = {1:27}
for n in range(1,10):
    f[n+1] = 12*(n+1)*f[n] + sum(f[j]*f[n-j] for j in range(1,n))
assert f == rooted_ambient
rows = []
for n in range(1,11):
    local = ROOT/f'sphere_census_n{n}_summary.json'
    summary = json.load(open(local)) if local.exists() else {}
    c = summary.get('counts',{}) if summary.get('complete') else {}
    for scope,ss,mm in [('one',LIT_ONE,LIT_M_ONE),('all',LIT_ALL,LIT_M_ALL)]:
        if n > len(ss):
            continue
        if c:
            assert c['sphere_'+scope] == ss[n-1]
        provenance = 'local Regina isSphere exhaustive; matches Burton Table 1' if c else 'Burton Table 1; not rerun locally'
        if n == 10:
            provenance = 'Burton-He cumulative through 10 minus Burton cumulative through 9; not rerun locally'
        r = dict(n=n,scope=scope,spheres_unoriented=ss[n-1],provenance=provenance,
                 spheres_oriented=c.get('oriented_'+scope,''),spheres_rooted=c.get('rooted_'+scope,''),
                 ambient_oriented_classes=ambient.get(n,''),ambient_rooted_classes=rooted_ambient[n],
                 recognition_unresolved=0 if c else 'not locally assessed')
        if n <= len(mm):
            r['manifolds_unoriented_including_nonorientable'] = mm[n-1]
            r['fraction_among_all_manifolds'] = ss[n-1]/mm[n-1]
        if c:
            r['manifolds_unoriented_orientable'] = c['manifold_'+scope]
            r['fraction_among_orientable_manifolds'] = ss[n-1]/c['manifold_'+scope]
            # Ambient denominator has all vertex counts, also when scope == 'one'.
            r['fraction_among_ambient_oriented_classes'] = c['oriented_'+scope]/ambient[n]
            r['fraction_among_ambient_rooted_classes'] = c['rooted_'+scope]/rooted_ambient[n]
            r['labelled_coherently_oriented_spheres'] = c['rooted_'+scope]*(12**n*math.factorial(n))//(12*n)
        if n in reg and c:
            den = reg[n]['by_vertices']['1'] if scope=='one' else reg[n]['totals']
            assert den['unoriented'] == c['manifold_'+scope]
            r['fraction_rooted_among_orientable_manifolds'] = c['rooted_'+scope]/den['rooted']
        y = math.log(ss[n-1])
        r['logS_per_n'] = y/n
        r['successive_ratio'] = ss[n-1]/ss[n-2] if n>1 else ''
        r['effective_slope_delta_logS'] = y-math.log(ss[n-2]) if n>1 else ''
        r['effective_power_delta_logS_over_delta_logn'] = (y-math.log(ss[n-2]))/math.log(n/(n-1)) if n>1 else ''
        rows.append(r)
keys = list(dict.fromkeys(k for r in rows for k in r))
with open(ROOT/'sphere_census_counts.csv','w') as fp:
    w = csv.DictWriter(fp,keys)
    w.writeheader(); w.writerows(rows)

def matrix(x,model):
    cols = [np.ones(len(x)),x]
    if model=='logn': cols.append(np.log(x))
    if model=='nlogn': cols.append(x*np.log(x))
    if model=='nloglogn': cols.append(x*np.log(np.log(x)))
    return np.array(cols).T

fits = []
for scope,ss in [('one',LIT_ONE),('all',LIT_ALL)]:
    ranges = [(1,9),(2,9),(3,9),(4,9),(2,7)]
    if scope=='one': ranges += [(1,10),(2,10),(3,10),(4,10),(5,10)]
    for lo,hi in ranges:
        for model in ['linear','logn','nlogn','nloglogn']:
            if lo==1 and model=='nloglogn': continue
            x = np.arange(lo,hi+1,dtype=float)
            y = np.log(ss[lo-1:hi]); X = matrix(x,model)
            b = np.linalg.lstsq(X,y,rcond=None)[0]; residual = y-X@b
            bt = np.linalg.lstsq(X[:-1],y[:-1],rcond=None)[0]
            predicted_log = float(X[-1]@bt); hold = predicted_log-y[-1]
            fits.append(dict(scope=scope,lo=lo,hi=hi,model=model,coefficients=b.tolist(),
                residual_observed_minus_fitted=residual.tolist(),rmse=float(np.sqrt(np.mean(residual**2))),
                max_abs_residual=float(max(abs(residual))),heldout_last_log_prediction_error=float(hold),
                heldout_last_prediction=math.exp(predicted_log),
                heldout_last_relative_prediction_error=math.expm1(hold),condition_number=float(np.linalg.cond(X))))
json.dump(fits,open(ROOT/'sphere_census_fits.json','w'),indent=2)
fig,ax = plt.subplots(2,2,figsize=(12,8),layout='constrained')
x = np.arange(1,11); y = np.log(LIT_ONE)
ax[0,0].plot(x,y,'ko',label='Exact one-vertex sphere classes')
labels = {'linear':'a + bn','logn':'a + bn + c log n','nlogn':'a + bn + c n log n','nloglogn':'a + bn + c n log log n'}
for f in fits:
    if f['scope']=='one' and f['lo']==2 and f['hi']==10:
        xx = np.linspace(2,10,200)
        ax[0,0].plot(xx,matrix(xx,f['model'])@f['coefficients'],label=labels[f['model']])
        ax[1,1].plot(x[1:],f['residual_observed_minus_fitted'],'o-',label=labels[f['model']])
ax[0,0].set(ylabel='log S_n',title='Four fits to one-vertex counts, n=2…10')
ax[0,0].legend(fontsize=8)
for s,series in [('one vertex',LIT_ONE),('all vertices',LIT_ALL)]:
    xx = np.arange(1,len(series)+1); yy = np.log(series)
    ax[0,1].plot(xx,yy/xx,'o-',label=s)
    ax[1,0].plot(xx[1:],np.array(series[1:])/series[:-1],'o-',label=s)
ax[0,1].set(ylabel='log(S_n)/n',title='Normalized log count'); ax[0,1].legend()
ax[1,0].set(ylabel='S_n / S_(n−1)',title='Successive ratios'); ax[1,0].legend()
ax[1,1].axhline(0,color='gray',lw=.8)
ax[1,1].set(ylabel='Observed − fitted log count',title='Residuals, one vertex')
for a in ax.flat:
    a.set_xlabel('Tetrahedra n'); a.grid(alpha=.2)
fig.suptitle('Recognized S³ triangulations by tetrahedron count\nUnlabelled, orientation forgotten; Burton (2011), Burton–He (2024), and local checks',fontsize=12)
fig.savefig(ROOT/'sphere_census_growth.png',dpi=180); fig.savefig(ROOT/'sphere_census_growth.svg')
inputs = ['schreier_census.cpp','schreier-census.tsv','schreier-n9.txt','schreier-regina-results.json','face_pairing_census.py','recognize.py','sphere_fibres.py','sphere-fibres.md','subgroup-enumeration.md']
json.dump({s:hashlib.sha256((ROOT/s).read_bytes()).hexdigest() for s in inputs},open(ROOT/'sphere_census_input_sha256.json','w'),indent=2)
print('Wrote counts through n=10, fits, PNG/SVG; local checks and independent subgroup recurrence passed.')
