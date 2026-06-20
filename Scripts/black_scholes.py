from scipy.stats import norm
import numpy as np
from Utils.input_check import check_bs_params
from Utils.test_cases import test_bs

class black_scholes:
    def __init__(self):
        pass

    def compute_d1_d2(self, S, K, T, r, q, sigma):
        d1 = (np.log(S / K) + (r - q + 0.5 * sigma**2) * T) / (sigma * np.sqrt(T))
        d2 = d1 - sigma * np.sqrt(T)
        return d1, d2

    def bs_call(self, S, K, T, r, q, sigma):
        if T == 0 or sigma <= 0:
            return max(S * np.exp(-q * T) - K * np.exp(-r * T), 0)
        d1, d2 = self.compute_d1_d2(S, K, T, r, q, sigma)
        return S * np.exp(-q * T) * norm.cdf(d1) - K * np.exp(-r * T) * norm.cdf(d2)

    def bs_put(self, S, K, T, r, q, sigma):
        if T == 0 or sigma <= 0:
            return max(K * np.exp(-r * T) - S * np.exp(-q * T), 0)
        d1, d2 = self.compute_d1_d2(S, K, T, r, q, sigma)
        return K * np.exp(-r * T) * norm.cdf(-d2) - S * np.exp(-q * T) * norm.cdf(-d1)

    def bs_price(self, S, K, T, r, q, sigma, option_type):
        check_bs_params(S, K, T, r, q, sigma, option_type)
        if option_type == 'C':
            return self.bs_call(S, K, T, r, q, sigma)
        else:
            return self.bs_put(S, K, T, r, q, sigma)
        
if __name__ == "__main__":
    model = black_scholes()
    test_cases = test_bs()

    print(f"{'Case':<6} | {'Type':<6} | {'S':<5} | {'K':<5} | {'T':<4} | {'r':<4} | {'q':<4} | {'Sigma':<6} | {'Price':<12}")
    print("-" * 70)

    for i, case in enumerate(test_cases):
        result = model.bs_price(case['S'], case['K'], case['T'], case['r'], case['q'], case['sigma'], case['option_type'])
        print(f"{i+1:<6} | {case['option_type']:<6} | {case['S']:<5} | {case['K']:<5} | {case['T']:<4} | {case['r']:<4} | {case['q']:<4} | {case['sigma']:<6} | {result:.6f}")