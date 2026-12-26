import sys, os, numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(__file__),'..','src'))
from options import *
def test_put_call_parity():
    c=bs_price(100,95,1,0.03,0.2,'call'); p=bs_price(100,95,1,0.03,0.2,'put')
    assert abs((c-p)-(100-95*np.exp(-0.03)))<1e-10
def test_binomial_converges():
    assert abs(binomial_price(100,100,1,0.03,0.2,800)-bs_price(100,100,1,0.03,0.2))<0.01
def test_american_put_premium():
    assert binomial_price(100,110,1,0.05,0.2,400,'put',True)>=binomial_price(100,110,1,0.05,0.2,400,'put',False)
def test_mc_within_se():
    price,se=mc_price(100,100,1,0.03,0.2,paths=100000)
    assert abs(price-bs_price(100,100,1,0.03,0.2))<4*se
def test_implied_vol_roundtrip():
    p=bs_price(100,105,0.5,0.02,0.27)
    assert abs(implied_vol(p,100,105,0.5,0.02)-0.27)<1e-6
def test_greeks_finite_difference():
    g=greeks(100,100,1,0.03,0.2); h=0.01
    fd=(bs_price(100+h,100,1,0.03,0.2)-bs_price(100-h,100,1,0.03,0.2))/(2*h)
    assert abs(g['delta_call']-fd)<1e-4
def test_hedge_misspecified_vol_loses():
    pnls=[delta_hedge_pnl(100,100,1,0.03,0.35,0.20,seed=s) for s in range(60)]
    assert np.mean(pnls)<0
