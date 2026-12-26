"""Reproduce results/results.json (illustrative contract, labeled synthetic parameters)."""
import json, os, sys
sys.path.insert(0,'src')
import numpy as np
from options import *
S,K,T,r,vol=100,100,1,0.03,0.20
mc,mcse=mc_price(S,K,T,r,vol)
pnls=[delta_hedge_pnl(S,K,T,r,0.30,0.20,seed=s) for s in range(200)]
pnls2=[delta_hedge_pnl(S,K,T,r,0.20,0.20,seed=s) for s in range(200)]
out={"contract":"S=K=100,T=1,r=3%,sigma=20% (illustrative, labeled synthetic parameters)",
 "bs_call":round(float(bs_price(S,K,T,r,vol)),4),"bs_put":round(float(bs_price(S,K,T,r,vol,'put')),4),
 "binomial_eu_500":round(binomial_price(S,K,T,r,vol,500),4),
 "binomial_american_put_500":round(binomial_price(S,K,T,r,vol,500,'put',True),4),
 "mc_call":round(mc,4),"mc_se":round(mcse,4),
 "greeks":{a:round(b,4) for a,b in greeks(S,K,T,r,vol).items()},
 "hedge_pnl_realvol30_hedge20_mean":round(float(np.mean(pnls)),3),
 "hedge_pnl_realvol20_hedge20_mean":round(float(np.mean(pnls2)),3),
 "hedge_pnl_realvol20_sd":round(float(np.std(pnls2)),3)}
os.makedirs('results',exist_ok=True); json.dump(out,open('results/results.json','w'),indent=2); print(out)
