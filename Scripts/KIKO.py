from scipy.stats import norm, qmc
import numpy as np
from Utils.input_check import check_kiko_params
from Utils.test_cases import test_KIKO_put
import warnings
warnings.filterwarnings("ignore")

class KIKO:
    def __init__(self):
        pass

    def get_payoffs(self, S, K, T, r, sigma, L, U, n, R, Z):
        dt = T / n
        
        samples = (r - 0.5 * sigma**2) * dt + (sigma * np.sqrt(dt)) * Z
        cum_samples = np.cumsum(samples, axis=1)
        
        S_paths = S * np.exp(cum_samples)
        
        payoffs = np.zeros(Z.shape[0])
        
        max_prices = np.max(S_paths, axis=1)
        hit_U = max_prices >= U
        
        if np.any(hit_U):
            hit_U_paths = S_paths[hit_U]
            
            knockout_time = np.argmax(hit_U_paths >= U, axis=1)
            
            rebate_discount = np.exp(-knockout_time * r * dt)
            payoffs[hit_U] = R * rebate_discount
        
        min_prices = np.min(S_paths, axis=1)
        hit_L = min_prices <= L
        
        mask_in = (~hit_U) & hit_L
        
        if np.any(mask_in):
            S_T = S_paths[mask_in, -1]
            payoffs[mask_in] = np.maximum(K - S_T, 0) * np.exp(-r * T)
        
        return payoffs

    def kiko_price(self, S, K, T, r, sigma, L, U, n, R):
        m = int(1e5) 
        seed = 100

        check_kiko_params(S, K, T, r, sigma, L, U, n)
        
        sampler = qmc.Sobol(d=n, seed=seed)
        Z = norm.ppf(sampler.random(n=m))
        
        discounted_payoffs = self.get_payoffs(S, K, T, r, sigma, L, U, n, R, Z)
        price = np.mean(discounted_payoffs)
        std_err = np.std(discounted_payoffs, ddof=1) / np.sqrt(m)
        
        conf_iv = (float(price - 1.96 * std_err), float(price + 1.96 * std_err))
        
        dS = 0.01 * S
        
        p_up = np.mean(self.get_payoffs(S + dS, K, T, r, sigma, L, U, n, R, Z))
        p_down = np.mean(self.get_payoffs(S - dS, K, T, r, sigma, L, U, n, R, Z))
        
        delta = (p_up - p_down) / (2 * dS)

        return float(price), conf_iv, float(delta)


if __name__ == "__main__":
    model = KIKO()
    test_cases = test_KIKO_put()
    print(f"{'Case':<6} | {'S':<5} | {'K':<5} | {'T':<4} | {'r':<4} | {'Sigma':<6} | {'L':<6} | {'U':<6} | {'n':<6} | {'R':<6} | {'Price':<10} | {'Delta':<10} | {'Confidence interval':<12}")
    print("-" * 140)

    for i, case in enumerate(test_cases):
        price, conf_iv, delta = model.kiko_price(case['S'], case['K'], case['T'], case['r'], case['sigma'], case['L'], case['U'], case['n'], case['R'])
        print(f"{i+1:<6} | {case['S']:<5} | {case['K']:<5} | {case['T']:<4} | {case['r']:<4} | {case['sigma']:<6} | {case['L']:<6} | {case['U']:<6} | {case['n']:<6} | {case['R']:<6} | {price:10.6f} | {delta:10.6f} | ({conf_iv[0]:.6f}, {conf_iv[1]:.6f})")