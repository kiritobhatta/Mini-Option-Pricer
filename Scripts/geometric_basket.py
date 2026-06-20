from scipy.stats import norm
import numpy as np
from Utils.input_check import check_gb_params
from Utils.test_cases import test_geometric_basket

class geometric_basket:
    def __init__(self):
        pass
    
    def compute_BG_mu(self, S1, S2, r, sigma1, sigma2, rho):
        BG = np.sqrt(S1 * S2)

        sigma_BG = np.sqrt((sigma1 ** 2 + 2 * rho * sigma1 * sigma2 + sigma2 ** 2)) / 2
        mu_BG = r - (0.5 * (sigma1**2 + sigma2**2) / 2) + (0.5 * sigma_BG**2)

        return BG, sigma_BG, mu_BG

    def compute_d1_d2(self, BG, sigma_BG, mu_BG, K, T):

        d1 = (np.log(BG / K) + (mu_BG + 0.5 * sigma_BG**2) * T) / (sigma_BG * np.sqrt(T))
        d2 = d1 - sigma_BG * np.sqrt(T)

        return d1, d2


    def gb_call(self, S1, S2, K, T, r, sigma1, sigma2, rho):

        BG, sigma_BG, mu_BG = self.compute_BG_mu(S1, S2, r, sigma1, sigma2, rho)

        if T == 0:
            return max(BG - K, 0)
        if sigma_BG == 0:
            return max(np.exp(-r * T) * (BG * np.exp(mu_BG * T) - K), 0)
        
        d1, d2 = self.compute_d1_d2(BG, sigma_BG, mu_BG, K, T)
        return np.exp(-r * T) * (BG * np.exp(mu_BG * T) * norm.cdf(d1) - K * norm.cdf(d2))

    def gb_put(self, S1, S2, K, T, r, sigma1, sigma2, rho):

        BG, sigma_BG, mu_BG = self.compute_BG_mu(S1, S2, r, sigma1, sigma2, rho)

        if T == 0:
            return max(K - BG, 0)
        if sigma_BG == 0:
            return max(np.exp(-r * T) * (K - BG * np.exp(mu_BG * T)), 0)
        
        d1, d2 = self.compute_d1_d2(BG, sigma_BG, mu_BG, K, T)
        return np.exp(-r * T) * (K * norm.cdf(-d2) - BG * np.exp(mu_BG * T) * norm.cdf(-d1))

    def gb_price(self, S1, S2, K, T, r, sigma1, sigma2, option_type, rho):
        check_gb_params(S1, S2, K, T, r, sigma1, sigma2, option_type, rho)
        if option_type == 'C':
            return self.gb_call(S1, S2, K, T, r, sigma1, sigma2, rho)
        else:
            return self.gb_put(S1, S2, K, T, r, sigma1, sigma2, rho)
        
if __name__ == "__main__":
    model = geometric_basket()
    test_cases = test_geometric_basket()

    print(f"{'Case':<6} | {'Type':<6} | {'S1':<5} | {'S2':<5} | {'K':<5} | {'T':<4} | {'r':<4} | {'Sigma1':<6} | {'Sigma2':<6} | {'Corr':<6} | {'Price':<6}")
    print("-" * 60)

    for i, case in enumerate(test_cases):
        result = model.gb_price(case['S1'], case['S2'], case['K'], case['T'], case['r'], case['sigma1'], case['sigma2'], case['option_type'], case['rho'])
        print(f"{i+1:<6} | {case['option_type']:<6} | {case['S1']:<5} | {case['S2']:<5} | {case['K']:<5} | {case['T']:<4} | {case['r']:<4} | {case['sigma1']:<6} | {case['sigma2']:<6} | {case['rho']:<6} | {result:.6f}")