import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
import numpy as np
from reconstructed_pk import transfer_matrix,simulate,PHYSIOLOGICAL,ELIMINATION,interpolate_brain

def test_internal_mass_balance():
    assert np.allclose(transfer_matrix(PHYSIOLOGICAL).sum(axis=0),0)

def test_elimination_column_sums():
    assert np.allclose(transfer_matrix(PHYSIOLOGICAL,ELIMINATION).sum(axis=0),-np.array(ELIMINATION))

def test_nonnegative_simulation():
    _,x=simulate(duration=48,sample_count=193)
    assert np.min(x)>=-1e-10

def test_zero_input_conserves_total_without_elimination():
    _,x=simulate(elimination=(0,0,0,0),dose_rate=0,duration=10)
    assert np.allclose(x.sum(axis=1),1,atol=1e-7)

def test_brain_interpolation():
    t,x=simulate(duration=4,sample_count=41)
    grid,y=interpolate_brain(t,x)
    assert np.allclose(y,np.interp(grid,t,x[:,0]))
