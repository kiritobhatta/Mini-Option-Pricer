from scipy.stats import norm
import numpy as np
from Utils.input_check import check_ga_params
from Utils.test_cases import test_geometric_asian

class geometric_asian:
    def __init__(self):
        pass

    def compute_sigma_mu(self, r, sigma, n):
        sigma_hat = sigma * np.sqrt((n + 1) * ((2 * n) + 1) / (6 * n**2))
        mu_hat = (r - 0.5 * sigma**2) * (n + 1) / (2 * n) + (0.5 * sigma_hat**2)

        return sigma_hat, mu_hat

    def compute_d1_d2(self, sigma_hat, mu_hat, S, K, T):

        d1 = (np.log(S / K) + (mu_hat + 0.5 * sigma_hat**2) * T) / (sigma_hat * np.sqrt(T))
        d2 = d1 - sigma_hat * np.sqrt(T)

        return d1, d2


    def ga_call(self, S, K, T, r, sigma, n):

        sigma_hat, mu_hat = self.compute_sigma_mu(r, sigma, n)

        if T == 0:
            return max(S - K, 0)
        if sigma_hat == 0:
            return max(np.exp(-r * T) * (S * np.exp(mu_hat * T) - K), 0)
        
        d1, d2 = self.compute_d1_d2(sigma_hat, mu_hat, S, K, T)

        return np.exp(-r * T) * (S * np.exp(mu_hat * T) * norm.cdf(d1) - K * norm.cdf(d2))

    def ga_put(self, S, K, T, r, sigma, n):
        sigma_hat, mu_hat = self.compute_sigma_mu(r, sigma, n)

        if T == 0:
            return max(K - S, 0)
        if sigma == 0:
            return max(np.exp(-r * T) * (K - S * np.exp(mu_hat * T)), 0)
        
        d1, d2 = self.compute_d1_d2(sigma_hat, mu_hat, S, K, T)
        
        return np.exp(-r * T) * (K * norm.cdf(-d2) - S * np.exp(mu_hat * T) * norm.cdf(-d1))

    def ga_price(self, S, K, T, r, sigma, option_type, n):
        check_ga_params(S, K, T, r, sigma, option_type, n)
        if option_type == 'C':
            return self.ga_call(S, K, T, r, sigma, n)
        else:
            return self.ga_put(S, K, T, r, sigma, n)
        
if __name__ == "__main__":
    model = geometric_asian()
    test_cases = test_geometric_asian()

    print(f"{'Case':<6} | {'Type':<6} | {'S':<5} | {'K':<5} | {'T':<4} | {'r':<4} | {'Sigma':<6} | {'Num of observation':<10} | {'Price':<12}")
    print("-" * 70)

    for i, case in enumerate(test_cases):
        result = model.ga_price(case['S'], case['K'], case['T'], case['r'], case['sigma'], case['option_type'], case['n'])
        print(f"{i+1:<6} | {case['option_type']:<6} | {case['S']:<5} | {case['K']:<5} | {case['T']:<4} | {case['r']:<4} | {case['sigma']:<6} | {case['n']:<10} | {result:.6f}")