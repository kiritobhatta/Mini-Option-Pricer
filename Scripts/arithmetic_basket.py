from scipy.stats import norm
import numpy as np
from Utils.input_check import check_ab_params
from Utils.test_cases import test_arithmetic_basket
from geometric_basket import geometric_basket

class arithmetic_basket:
    def __init__(self):
        pass

    def get_payoffs(self, S1, S2, K, T, r, sigma1, sigma2, option_type, rho, m):
        Z1 = np.random.standard_normal(m)
        Z2 = rho * Z1 + np.sqrt(1 - rho**2) * np.random.standard_normal(m)
    
        drift1 = (r - 0.5 * sigma1**2) * T
        drift2 = (r - 0.5 * sigma2**2) * T

        S1_T = S1 * np.exp(drift1 + sigma1 * np.sqrt(T) * Z1)
        S2_T = S2 * np.exp(drift2 + sigma2 * np.sqrt(T) * Z2)
        
        ar_means = (S1_T + S2_T) / 2
        gr_means = np.sqrt(S1_T * S2_T)
        
        if option_type == "C":
            ar_payoffs = np.maximum(ar_means - K, 0)
            gr_payoffs = np.maximum(gr_means - K, 0)
        else:
            ar_payoffs = np.maximum(K - ar_means, 0)
            gr_payoffs = np.maximum(K - gr_means, 0)
        return ar_payoffs, gr_payoffs

    def ab_price(self, S1, S2, K, T, r, sigma1, sigma2, option_type, rho, m, cv):
        check_ab_params(S1, S2, K, T, r, sigma1, sigma2, option_type, rho, m)
        np.random.seed(100)
        ar_payoffs, gr_payoffs = self.get_payoffs(S1, S2, K, T, r, sigma1, sigma2, option_type, rho, m)
        
        if cv:
            gb_model = geometric_basket()
            
            gb_exact_T = gb_model.gb_price(S1, S2, K, T, r, sigma1, sigma2, option_type, rho) * np.exp(r * T)
            
            cov_matrix = np.cov(ar_payoffs, gr_payoffs)
            theta = cov_matrix[0, 1] / cov_matrix[1, 1]
            
            z = ar_payoffs + theta * (gb_exact_T - gr_payoffs)
        else:
            z = ar_payoffs

        discount = np.exp(-r * T)
        price = np.mean(z) * discount
        z_std = np.std(z, ddof=1) * discount
        
        margin_error = 1.96 * (z_std / np.sqrt(m))
        conf_iv = (float(price - margin_error), float(price + margin_error))

        return float(price), conf_iv
        
if __name__ == "__main__":
    model = arithmetic_basket()
    test_cases = test_arithmetic_basket()
    print(f"{'Case':<6} | {'Type':<6} | {'S1':<5} | {'S2':<5} | {'K':<5} | {'T':<4} | {'r':<4} | {'Sigma1':<6} | {'Sigma2':<6} | {'rho':<5} | {'m':<8} | {'cv':<6} | {'Price':<10} | {'Confidence interval':<12}")
    print("-" * 140)

    for i, case in enumerate(test_cases):
        price, conf_iv = model.ab_price(case['S1'], case['S2'], case['K'], case['T'], case['r'], case['sigma1'], case['sigma2'], case['option_type'], case['rho'], case['m'], case['cv'])
        print(f"{i+1:<6} | {case['option_type']:<6} | {case['S1']:<5} | {case['S2']:<5} | {case['K']:<5} | {case['T']:<4} | {case['r']:<4} | {case['sigma1']:<6} | {case['sigma2']:<6} | {case['rho']:<5} | {case['m']:<8} | {str(bool(case['cv'])):<6} | {price:10.6f} | ({conf_iv[0]:.6f}, {conf_iv[1]:.6f})")