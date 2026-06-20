from scipy.stats import norm
import numpy as np
from Utils.input_check import check_binomial_params
from Utils.test_cases import test_binomial_american

class binomial_american:
    def __init__(self):
        pass

    def compute_params(self, T, r, sigma, N):
        dt = T / N
        u = np.exp(sigma * np.sqrt(dt))
        d = 1.0 / u
        p = (np.exp(r * dt) - d) / (u - d)
        df = np.exp(-r * dt)
        return u, d, p, df
    
    def ba_call(self, S, K, T, r, sigma, N):
        u, d, p, df = self.compute_params(T, r, sigma, N)
        
        j = np.arange(N + 1)
        S_T = S * (u ** j) * (d ** (N - j))
        
        V = np.maximum(S_T - K, 0)
        
        for i in range(N - 1, -1, -1):
            j = np.arange(i + 1)
            S_i = S * (u ** j) * (d ** (i - j))
            
            C = df * (p * V[1:i+2] + (1 - p) * V[0:i+1])
            I = S_i - K
            
            V = np.maximum(C, I)
            
        return V[0]

    def ba_put(self, S, K, T, r, sigma, N):
        u, d, p, df = self.compute_params(T, r, sigma, N)
        
        j = np.arange(N + 1)
        S_T = S * (u ** j) * (d ** (N - j))
        
        V = np.maximum(K - S_T, 0)
        
        for i in range(N - 1, -1, -1):
            j = np.arange(i + 1)
            S_i = S * (u ** j) * (d ** (i - j))
            
            C = df * (p * V[1:i+2] + (1 - p) * V[0:i+1])
            I = K - S_i
            
            V = np.maximum(C, I)
            
        return V[0]

    def ba_price(self, S, K, T, r, sigma, option_type, N):
        check_binomial_params(S, K, T, r, sigma, option_type, N)
        if option_type == 'C':
            return self.ba_call(S, K, T, r, sigma, N)
        else:
            return self.ba_put(S, K, T, r, sigma, N)


if __name__ == "__main__":
    model = binomial_american()
    test_cases = test_binomial_american()
    print(f"{'Case':<6} | {'Type':<6} | {'S':<5} | {'K':<5} | {'T':<4} | {'r':<4} | {'Sigma':<6} | {'Num of steps':<10} | {'Price':<12}")
    print("-" * 70)

    for i, case in enumerate(test_cases):
        result = model.ba_price(case['S'], case['K'], case['T'], case['r'], case['sigma'], case['option_type'], case['N'])
        print(f"{i+1:<6} | {case['option_type']:<6} | {case['S']:<5} | {case['K']:<5} | {case['T']:<4} | {case['r']:<4} | {case['sigma']:<6} | {case['N']:<10} | {result:.6f}")