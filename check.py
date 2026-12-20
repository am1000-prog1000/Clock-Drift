"""Audit rounded Table 1 of Martins, arXiv:2508.18458v1. No network required."""
import csv
from pathlib import Path
import numpy as np
with Path(__file__).with_name('clocks.csv').open() as f:
    rows=list(csv.reader(f))[1:]
D=np.array([r[1:] for r in rows],float)
assert len(rows)==14
def solve(data,variant):
    y,s,a,m,g,alt=data.T
    if variant=='reciprocal': m=-m
    elif variant=='Cs test': m=alt
    elif variant=='optical test': m=np.where(np.isclose(g,-1.27)&(m==1),-m,m)
    X=np.column_stack((a,m,g))/s[:,None]
    z=y/s
    Q,R=np.linalg.qr(X,mode='reduced')
    coef=np.linalg.solve(R,Q.T@z)
    inv=np.linalg.inv(R)
    C=inv@inv.T
    cost=np.sum((z-X@coef)**2)
    # Constrain A=M=0, allowing g to vary. Every slope contains this point.
    h=X[:,2]
    bound=np.sum((z-h*((h@z)/(h@h)))**2)-cost
    u=coef[:2]
    V=C[:2,:2]
    assert abs(bound-u@np.linalg.solve(V,u))<1e-8
    return 100*coef,100*np.sqrt(C.diagonal()),cost,bound
for variant in ('printed','reciprocal','Cs test','optical test'):
    vals,err,cost,bound=solve(D,variant)
    maximum=max(solve(np.delete(D,i,axis=0),variant)[3] for i in range(len(D)))
    print(variant,'rates and errors in 1e-18/year for alpha, mass ratio, proton g-factor')
    print(vals,err)
    print('residual chi2, slope bound, largest omission bound:',cost,bound,maximum)
    assert max(bound,maximum)<3.841
np.testing.assert_allclose(solve(D,'printed')[0]*[1,-1,1],solve(D,'reciprocal')[0])
