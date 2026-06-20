from scipy.stats import norm
import numpy as np
from black_scholes import black_scholes
from Utils.input_check import check_iv_params
from Utils.test_cases import test_iv

class iv_calculator:
    def __init__(self):
        self.model = black_scholes()
        pass

    def vega(self, S, K, T, r, q, sigma):
        if T == 0 or sigma <= 0:
            return 0
        d1 = (np.log(S / K) + (r - q + 0.5 * sigma**2) * T) / (sigma * np.sqrt(T))
        return S * np.exp(-q * T) * np.sqrt(T) * norm.pdf(d1)
    
    def implied_vol(self, S, K, T, r, q, price, option_type='C', tol=1e-8, max_iter=1000):
        check_iv_params(S, K, T, r, q, price, option_type)
        sigmahat = max(np.sqrt(2 * abs(np.log(S / K) + (r - q) * T) / T), 0.1)
        sigmadiff = 1
        n = 1
        sigma = sigmahat
        while (sigmadiff >= tol and n < max_iter):
            intrinsic_price = self.model.bs_price(S, K, T, r, q, sigma, option_type)
            Cvega = self.vega(S, K, T, r, q, sigma)
            increment = (intrinsic_price - price) / Cvega
            sigma = sigma - increment
            n = n + 1
            sigmadiff = abs(increment)
    
        return sigma

if __name__ == "__main__":
    model = iv_calculator()
    test_cases = test_iv()

    print(f"{'Case':<6} | {'Type':<6} | {'S':<5} | {'K':<5} | {'T':<4} | {'r':<4} | {'q':<4} | {'Premium':<6} | {'Implied Vol':<12}")
    print("-" * 75)

    for i, case in enumerate(test_cases):
        result = model.implied_vol(case['S'], case['K'], case['T'], case['r'], case['q'], case['price'], case['option_type'])
        print(f"{i+1:<6} | {case['option_type']:<6} | {case['S']:<5} | {case['K']:<5} | {case['T']:<4} | {case['r']:<4} | {case['q']:<4} | {case['price']:<6} | {result:.6f}")