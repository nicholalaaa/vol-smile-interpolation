import numpy as np
from scipy.stats import norm


def bs_call_delta(S, K, T, r, q, sigma):
    """Call delta under Black-Scholes with continuous dividend yield q."""
    if T <= 0 or sigma <= 0 or S <= 0 or K <= 0:
        return np.nan
    d1 = (np.log(S/K) + (r - q + 0.5*sigma*sigma)*T) / (sigma*np.sqrt(T))
    return np.exp(-q*T) * norm.cdf(d1)


def bs_put_delta(S, K, T, r, q, sigma):
    cd = bs_call_delta(S, K, T, r, q, sigma)
    return cd - np.exp(-q*T)


def moneyness(S, K):
    return K / S
