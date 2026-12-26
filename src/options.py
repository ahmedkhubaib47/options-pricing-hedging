"""European/American options: Black-Scholes, binomial, Monte Carlo, Greeks, implied vol."""
import numpy as np
from scipy.stats import norm
from scipy.optimize import brentq

def _d1d2(S,K,T,r,sigma,q=0.0):
    d1=(np.log(S/K)+(r-q+0.5*sigma**2)*T)/(sigma*np.sqrt(T)); return d1,d1-sigma*np.sqrt(T)

def bs_price(S,K,T,r,sigma,kind="call",q=0.0):
    d1,d2=_d1d2(S,K,T,r,sigma,q)
    if kind=="call": return S*np.exp(-q*T)*norm.cdf(d1)-K*np.exp(-r*T)*norm.cdf(d2)
    return K*np.exp(-r*T)*norm.cdf(-d2)-S*np.exp(-q*T)*norm.cdf(-d1)

def greeks(S,K,T,r,sigma,q=0.0):
    d1,d2=_d1d2(S,K,T,r,sigma,q)
    return {"delta_call":float(np.exp(-q*T)*norm.cdf(d1)),
            "gamma":float(np.exp(-q*T)*norm.pdf(d1)/(S*sigma*np.sqrt(T))),
            "vega":float(S*np.exp(-q*T)*norm.pdf(d1)*np.sqrt(T)),
            "theta_call":float(-S*np.exp(-q*T)*norm.pdf(d1)*sigma/(2*np.sqrt(T))
                               -r*K*np.exp(-r*T)*norm.cdf(d2)+q*S*np.exp(-q*T)*norm.cdf(d1)),
            "rho_call":float(K*T*np.exp(-r*T)*norm.cdf(d2))}

def binomial_price(S,K,T,r,sigma,steps=500,kind="call",american=False,q=0.0):
    dt=T/steps; u=np.exp(sigma*np.sqrt(dt)); d=1/u
    p=(np.exp((r-q)*dt)-d)/(u-d); disc=np.exp(-r*dt)
    j=np.arange(steps+1); ST=S*u**j*d**(steps-j)
    V=np.maximum(ST-K,0) if kind=="call" else np.maximum(K-ST,0)
    for i in range(steps-1,-1,-1):
        V=disc*(p*V[1:]+(1-p)*V[:-1])
        if american:
            Si=S*u**np.arange(i+1)*d**(i-np.arange(i+1))
            ex=np.maximum(Si-K,0) if kind=="call" else np.maximum(K-Si,0)
            V=np.maximum(V,ex)
    return float(V[0])

def mc_price(S,K,T,r,sigma,paths=200_000,kind="call",seed=42,antithetic=True):
    rng=np.random.default_rng(seed); z=rng.standard_normal(paths//2 if antithetic else paths)
    if antithetic: z=np.concatenate([z,-z])
    ST=S*np.exp((r-0.5*sigma**2)*T+sigma*np.sqrt(T)*z)
    payoff=np.maximum(ST-K,0) if kind=="call" else np.maximum(K-ST,0)
    disc=np.exp(-r*T); price=disc*payoff.mean()
    se=disc*payoff.std(ddof=1)/np.sqrt(len(payoff))
    return float(price),float(se)

def implied_vol(price,S,K,T,r,kind="call"):
    intrinsic=max(S-K*np.exp(-r*T),0) if kind=='call' else max(K*np.exp(-r*T)-S,0)
    if price<=intrinsic: raise ValueError('price below no-arbitrage bound')
    return float(brentq(lambda v: bs_price(S,K,T,r,v,kind)-price,1e-6,5.0))

def delta_hedge_pnl(S0,K,T,r,sigma_real,sigma_hedge,steps=252,seed=42):
    """Short one call hedged at sigma_hedge; realized vol sigma_real. Returns hedged P&L."""
    rng=np.random.default_rng(seed); dt=T/steps
    S=S0; cash=bs_price(S0,K,T,r,sigma_hedge)
    delta=greeks(S,K,T,r,sigma_hedge)["delta_call"]; cash-=delta*S
    for i in range(1,steps+1):
        S*=np.exp((r-0.5*sigma_real**2)*dt+sigma_real*np.sqrt(dt)*rng.standard_normal())
        cash*=np.exp(r*dt); tau=T-i*dt
        new_delta=greeks(S,K,max(tau,1e-9),r,sigma_hedge)["delta_call"] if tau>0 else float(S>K)
        cash-=(new_delta-delta)*S; delta=new_delta
    return float(cash+delta*S-max(S-K,0))
