"""Reproducible four-compartment amount model reconstructed from the 2023 PK scripts.

Original author attribution: Christopher Murray (archive identifier 19735).
This is a reconstruction, not a validated patient-specific PK model.
"""
import numpy as np
from scipy.integrate import solve_ivp

PARAMETERS = ('a12','a13','a21','a23','a31','a32','a34','a43')
PHYSIOLOGICAL = (1, .000001, .8, .05, .002, .0002, .95, .95)
HIGH_RATE = (1, .000005, .8, .08, .005, .001, 1, 1)
ELIMINATION = (.05, .05, .15, .25)


def transfer_matrix(rates, elimination=(0,0,0,0)):
    """Return amount-flow matrix; each a_ij transports from i to j."""
    rates = np.asarray(rates, dtype=float)
    elimination = np.asarray(elimination, dtype=float)
    if rates.shape != (8,) or elimination.shape != (4,) or not np.all(np.isfinite(rates)) or not np.all(np.isfinite(elimination)) or np.any(rates < 0) or np.any(elimination < 0):
        raise ValueError('Expected eight finite nonnegative rates and four elimination rates')
    mat = np.zeros((4,4))
    for (i,j),rate in zip(((0,1),(0,2),(1,0),(1,2),(2,0),(2,1),(2,3),(3,2)),rates):
        mat[j,i] += rate
        mat[i,i] -= rate
    mat -= np.diag(elimination)
    return mat


def simulate(rates=PHYSIOLOGICAL, elimination=ELIMINATION, initial=(0,0,1,0), duration=100., sample_count=401, dose_interval=24., dose_width=.5, dose_rate=1.):
    """Integrate piecewise-constant infusion windows at t=0,24,... .

    Drug state is amount, not concentration; rates use inverse-time units.
    No compartment volumes are available to convert amounts to concentrations.
    """
    if not all(np.isfinite(v) for v in (duration, dose_interval, dose_width, dose_rate)) or duration <= 0 or sample_count < 2 or dose_interval <= 0 or dose_width <= 0 or dose_rate < 0:
        raise ValueError('Invalid simulation controls')
    x0 = np.asarray(initial,dtype=float)
    if x0.shape != (4,) or not np.all(np.isfinite(x0)) or np.any(x0 < 0):
        raise ValueError('Initial amounts must be four finite nonnegative values')
    M=transfer_matrix(rates,elimination)
    t=np.linspace(0,duration,sample_count)
    edges={0.,float(duration)}
    for center in np.arange(0,duration+dose_interval,dose_interval):
        edges.add(max(0.,min(float(duration),float(center-dose_width/2))))
        edges.add(max(0.,min(float(duration),float(center+dose_width/2))))
    edges=sorted(edges)
    states=np.empty((len(t),4))
    current=x0.copy()
    for lo,hi in zip(edges[:-1],edges[1:]):
        if hi <= lo:continue
        midpoint=(lo+hi)/2
        active=any(abs(midpoint-c)<dose_width/2 for c in np.arange(0,duration+dose_interval,dose_interval))
        u=np.array([0,0,dose_rate if active else 0,0])
        idx=np.where((t>=lo-1e-12)&(t<=hi+1e-12))[0]
        evals=np.unique(np.r_[t[idx],hi])
        sol=solve_ivp(lambda _,x:M@x+u,(lo,hi),current,t_eval=evals,rtol=1e-9,atol=1e-11)
        if not sol.success:raise RuntimeError(sol.message)
        for k in idx:
            pos=np.searchsorted(evals,t[k]);states[k]=sol.y[:,pos]
        current=sol.y[:,-1]
    return t,states


def interpolate_brain(t,amounts,step=.1):
    """Linear interpolation of simulated brain amount, without extrapolation."""
    if step <= 0:raise ValueError('step must be positive')
    grid=np.arange(float(t[0]),float(t[-1]),step)
    return grid,np.interp(grid,t,np.asarray(amounts)[:,0])

if __name__ == '__main__':
    for name,rates in [('physiological',PHYSIOLOGICAL),('high_rate',HIGH_RATE)]:
        t,x=simulate(rates)
        print(name, 'final amounts',x[-1].round(6).tolist())
