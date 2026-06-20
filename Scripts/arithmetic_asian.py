from scipy.stats import norm
import numpy as np
from Utils.input_check import check_ar_params
from Utils.test_cases import test_arithmetic_asian
from geometric_asian import geometric_asian

class arithmetic_asian:
    def __init__(self):
        pass

    def get_payoffs(self, S, K, T, r, sigma, option_type, n, m):
        Dt = T / n
        Z = np.random.standard_normal((m, n))
    
        growth_factors = np.exp((r - 0.5 * sigma**2) * Dt + sigma * np.sqrt(Dt) * Z)
        
        Spath = S * np.cumprod(growth_factors, axis=1)
        
        ar_means = np.mean(Spath, axis=1)
        gr_means = np.exp(np.mean(np.log(Spath), axis=1))
        
        if option_type == "C":
            ar_payoffs = np.maximum(ar_means - K, 0)
            gr_payoffs = np.maximum(gr_means - K, 0)
        else:
            ar_payoffs = np.maximum(K - ar_means, 0)
            gr_payoffs = np.maximum(K - gr_means, 0)
        return ar_payoffs, gr_payoffs

    def aa_price(self, S, K, T, r, sigma, option_type, n, m, cv):
        np.random.seed(100)
        check_ar_params(S, K, T, r, sigma, option_type, n, m)
    
        ar_payoffs, gr_payoffs = self.get_payoffs(S, K, T, r, sigma, option_type, n, m)
        
        if cv:
            ga_model = geometric_asian()
            gr_theoretical_T = ga_model.ga_price(S, K, T, r, sigma, option_type, n) * np.exp(r * T)
            
            cov_matrix = np.cov(ar_payoffs, gr_payoffs)
            theta = cov_matrix[0, 1] / cov_matrix[1, 1]
            
            z = ar_payoffs + theta * (gr_theoretical_T - gr_payoffs)
        else:
            z = ar_payoffs

        discount = np.exp(-r * T)
        z_mean = np.mean(z) * discount
        z_std = np.std(z, ddof=1) * discount
        
        margin_error = 1.96 * (z_std / np.sqrt(m))
        conf_iv = (float(z_mean - margin_error), float(z_mean + margin_error))

        return z_mean, conf_iv
        
if __name__ == "__main__":
    model = arithmetic_asian()
    test_cases = test_arithmetic_asian()
    print(f"{'Case':<6} | {'Type':<6} | {'S':<5} | {'K':<5} | {'T':<4} | {'r':<4} | {'Sigma':<6} | {'n':<5} | {'m':<8} | {'cv':<6} | {'Price':<10} | {'Confidence interval':<12}")
    print("-" * 120)

    for i, case in enumerate(test_cases):
        price, conf_iv = model.aa_price(case['S'], case['K'], case['T'], case['r'], case['sigma'], case['option_type'], case['n'], case['m'], case['cv'])
        print(f"{i+1:<6} | {case['option_type']:<6} | {case['S']:<5} | {case['K']:<5} | {case['T']:<4} | {case['r']:<4} | {case['sigma']:<6} | {case['n']:<5} | {case['m']:<8} | {str(bool(case['cv'])):<6} | {price:10.6f} | ({conf_iv[0]:.6f}, {conf_iv[1]:.6f})")