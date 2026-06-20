def check_spot(S):
    if S <= 0:
        raise ValueError("Please select positive Spot price S.")
    return

def check_strike(K):
    if K <= 0:
        raise ValueError("Please select positive Strike price K.")
    return

def check_ttm(T):
    if T < 0:
        raise ValueError("Please select positive Time to maturity T.")
    return

def check_rf(r):
    if r < 0:
        raise ValueError("Please select positive Risk-free rate r.")
    return

def check_repo(q):
    if q < 0:
        raise ValueError("Please select positive Repo rate q.")
    return

def check_sigma(sigma):
    if sigma < 0:
        raise ValueError("Please select positive Volatility sigma.")
    return

def check_option(option_type):
    avail_type = ['C', 'P']
    if option_type not in avail_type:
        raise ValueError("Please select either Call C or Put P.")
    return

def check_premium(price):
    if price < 0:
        raise ValueError("Please select positive Premium price.")
    return

def check_observations(n):
    if n <= 0:
        raise ValueError("Please select positive number of observation for geometric average n.")
    return

def check_num_of_steps(N):
    if N <= 0:
        raise ValueError("Please select positive number of steps N.")
    return

def check_correlation(rho):
    if abs(rho) > 1:
        raise ValueError("Please select correlation between [-1,1].")
    return

def check_simulation_count(m):
    if m < 0:
        raise ValueError("Please select positive number of paths in the Monte Carlo Simulation m.")
    return

def check_barrier(S, L, U):
    if L >= S:
        raise ValueError("Please select Lower Barrier L lesser than the Spot price at time T=0")
    if U <= S:
        raise ValueError("Please select Upper Barrier U greater than the Spot price at time T=0")
    if U < L:
        raise ValueError("Please select Upper Barrier U greater than the Lower Barrier L")
    return

def check_bs_params(S, K, T, r, q, sigma, option_type):
    check_spot(S)
    check_strike(K)
    check_ttm(T)
    check_rf(r)
    check_repo(q)
    check_sigma(sigma)
    check_option(option_type)

def check_iv_params(S, K, T, r, q, price, option_type):
    check_spot(S)
    check_strike(K)
    check_ttm(T)
    check_rf(r)
    check_repo(q)
    check_premium(price)
    check_option(option_type)

def check_ga_params(S, K, T, r, sigma, option_type, n):
    check_spot(S)
    check_strike(K)
    check_ttm(T)
    check_rf(r)
    check_sigma(sigma)
    check_option(option_type)
    check_observations(n)

def check_gb_params(S1, S2, K, T, r, sigma1, sigma2, option_type, rho):
    check_spot(S1)
    check_spot(S2)
    check_strike(K)
    check_ttm(T)
    check_rf(r)
    check_sigma(sigma1)
    check_sigma(sigma2)
    check_option(option_type)
    check_correlation(rho)

def check_ar_params(S, K, T, r, sigma, option_type, n, m):
    check_spot(S)
    check_strike(K)
    check_ttm(T)
    check_rf(r)
    check_sigma(sigma)
    check_option(option_type)
    check_observations(n)
    check_simulation_count(m)

def check_ab_params(S1, S2, K, T, r, sigma1, sigma2, option_type, rho, m):
    check_spot(S1)
    check_spot(S2)
    check_strike(K)
    check_ttm(T)
    check_rf(r)
    check_sigma(sigma1)
    check_sigma(sigma2)
    check_option(option_type)
    check_correlation(rho)
    check_simulation_count(m)

def check_kiko_params(S, K, T, r, sigma, L, U, n):
    check_spot(S)
    check_strike(K)
    check_ttm(T)
    check_rf(r)
    check_sigma(sigma)
    check_barrier(S,L,U)
    check_observations(n)

def check_binomial_params(S, K, T, r, sigma, option_type, N):
    check_spot(S)
    check_strike(K)
    check_ttm(T)
    check_rf(r)
    check_sigma(sigma)
    check_option(option_type)
    check_num_of_steps(N)
