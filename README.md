# Options Pricing and Delta Hedging

Ahmed Khubaib — MS in Quantitative Risk Analysis and Management, Georgia State University (expected May 2027); BSc (Hons) Management Science, LUMS.

## Abstract
European and American option pricing by three independent routes —
Black-Scholes closed form, Cox-Ross-Rubinstein binomial tree, antithetic
Monte Carlo — cross-validated against each other, with analytic Greeks,
implied-volatility inversion, and a discrete delta-hedging simulation that
quantifies hedging error under volatility misspecification.

## Contribution
The three pricers agree to within Monte Carlo error on the same contract, and
the hedging experiment isolates the textbook result empirically: hedging a
short call at 20% volatility when realized volatility is 30% loses money on
average, while hedging at the realized volatility is mean-zero with residual
discrete-hedging dispersion.

## Methods
Black-Scholes with continuous dividend yield; CRR tree with American early
exercise; antithetic Monte Carlo with standard errors; Greeks checked against
finite differences in tests; implied volatility by Brent root-finding with a
no-arbitrage bound check; daily delta rebalancing with cash account earning r.

## Data and provenance
Illustrative contract parameters (S=K=100, T=1, r=3%, σ=20%), labeled
synthetic — this is a methods implementation, not a market calibration. No
proprietary data.

## Results (verified run, 2026-12-25)
| Quantity | Value |
|---|---|
| Black-Scholes call / put | 9.4134 / 6.458 |
| Binomial European call (500 steps) | 9.4094 |
| Binomial American put (500 steps) | 6.7411 |
| Monte Carlo call (antithetic) | 9.4375 ± 0.0317 |
| Delta / gamma / vega | 0.5987 / 0.0193 / 38.6668 |
| Mean hedge P&L, realized vol 30% vs hedge vol 20% | -3.986 |
| Mean hedge P&L, realized = hedge vol 20% | 0.024 (SD 0.455) |

## Reproducibility
`pip install -r requirements.txt && python reproduce.py && pytest -q`

## Limitations
Constant volatility and rates; no jumps, stochastic volatility, transaction
costs, or discrete dividends; hedging simulation is risk-neutral drift with
daily rebalancing only.

## References
Black & Scholes (1973), J. Political Economy 81:637–654. Cox, Ross &
Rubinstein (1979), J. Financial Economics 7:229–263. Hull (2022), Options,
Futures, and Other Derivatives, 11th ed.

## Citation
See `CITATION.cff`.

## License

Code: MIT — see `LICENSE`.
