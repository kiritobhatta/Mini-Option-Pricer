def test_geometric_asian():
    test_cases = [
    {"S": 100, "K": 100, "T": 3, "r": 0.05, "sigma": 0.3, "option_type": "P", "m": 100000, "n": 50},
    {"S": 100, "K": 100, "T": 3, "r": 0.05, "sigma": 0.3, "option_type": "P", "m": 100000, "n": 100},
    {"S": 100, "K": 100, "T": 3, "r": 0.05, "sigma": 0.4, "option_type": "P", "m": 100000, "n": 50},

    {"S": 100, "K": 100,  "T": 3, "r": 0.05, "sigma": 0.3, "option_type": "C", "m": 100000, "n": 50},
    {"S": 100, "K": 100, "T": 3, "r": 0.05, "sigma": 0.3, "option_type": "C", "m": 100000, "n": 100},
    {"S": 100, "K": 100, "T": 3, "r": 0.05, "sigma": 0.4, "option_type": "C", "m": 100000, "n": 50}
    ]

    return test_cases

def test_geometric_basket():
    test_cases = [
    {"S1": 100, "S2": 100, "K": 100, "T": 3, "r": 0.05, "sigma1": 0.3, "sigma2": 0.3, "option_type": "P", "rho": 0.5},
    {"S1": 100, "S2": 100, "K": 100, "T": 3, "r": 0.05, "sigma1": 0.3, "sigma2": 0.3, "option_type": "P", "rho": 0.9},
    {"S1": 100, "S2": 100, "K": 100, "T": 3, "r": 0.05, "sigma1": 0.1, "sigma2": 0.3, "option_type": "P", "rho": 0.5},
    {"S1": 100, "S2": 100, "K": 80, "T": 3, "r": 0.05, "sigma1": 0.3, "sigma2": 0.3, "option_type": "P", "rho": 0.5},
    {"S1": 100, "S2": 100, "K": 120, "T": 3, "r": 0.05, "sigma1": 0.3, "sigma2": 0.3, "option_type": "P", "rho": 0.5},
    {"S1": 100, "S2": 100, "K": 100, "T": 3, "r": 0.05, "sigma1": 0.5, "sigma2": 0.5, "option_type": "P", "rho": 0.5},

    {"S1": 100, "S2": 100, "K": 100, "T": 3, "r": 0.05, "sigma1": 0.3, "sigma2": 0.3, "option_type": "C", "rho": 0.5},
    {"S1": 100, "S2": 100, "K": 100, "T": 3, "r": 0.05, "sigma1": 0.3, "sigma2": 0.3, "option_type": "C", "rho": 0.9},
    {"S1": 100, "S2": 100, "K": 100, "T": 3, "r": 0.05, "sigma1": 0.1, "sigma2": 0.3, "option_type": "C", "rho": 0.5},
    {"S1": 100, "S2": 100, "K": 80, "T": 3, "r": 0.05, "sigma1": 0.3, "sigma2": 0.3, "option_type": "C", "rho": 0.5},
    {"S1": 100, "S2": 100, "K": 120, "T": 3, "r": 0.05, "sigma1": 0.3, "sigma2": 0.3, "option_type": "C", "rho": 0.5},
    {"S1": 100, "S2": 100, "K": 100, "T": 3, "r": 0.05, "sigma1": 0.5, "sigma2": 0.5, "option_type": "C", "rho": 0.5}
    ]

    return test_cases

def test_bs():
    test_cases = [
    {"S": 100, "K": 100, "T": 3, "r": 0.05, "q": 0.05, "sigma": 0.3, "option_type": "P"},
    {"S": 110, "K": 100, "T": 3, "r": 0.05, "q": 0.05, "sigma": 0.3, "option_type": "P"},
    {"S": 100, "K": 110, "T": 3, "r": 0.05, "q": 0.05, "sigma": 0.3, "option_type": "P"},
    {"S": 100, "K": 100, "T": 5, "r": 0.05, "q": 0.05, "sigma": 0.3, "option_type": "P"},
    {"S": 100, "K": 100, "T": 3, "r": 0.10, "q": 0.05, "sigma": 0.3, "option_type": "P"},
    {"S": 100, "K": 100, "T": 3, "r": 0.05, "q": 0.10, "sigma": 0.3, "option_type": "P"},
    {"S": 100, "K": 100, "T": 3, "r": 0.05, "q": 0.05, "sigma": 0.6, "option_type": "P"},

    {"S": 100, "K": 100, "T": 3, "r": 0.05, "q": 0.05, "sigma": 0.3, "option_type": "C"},
    {"S": 110, "K": 100, "T": 3, "r": 0.05, "q": 0.05, "sigma": 0.3, "option_type": "C"},
    {"S": 100, "K": 110, "T": 3, "r": 0.05, "q": 0.05, "sigma": 0.3, "option_type": "C"},
    {"S": 100, "K": 100, "T": 5, "r": 0.05, "q": 0.05, "sigma": 0.3, "option_type": "C"},
    {"S": 100, "K": 100, "T": 3, "r": 0.10, "q": 0.05, "sigma": 0.3, "option_type": "C"},
    {"S": 100, "K": 100, "T": 3, "r": 0.05, "q": 0.10, "sigma": 0.3, "option_type": "C"},
    {"S": 100, "K": 100, "T": 3, "r": 0.05, "q": 0.05, "sigma": 0.6, "option_type": "C"}
    ]

    return test_cases

def test_iv():
    test_cases = [
    {"S": 100, "K": 100, "T": 3, "r": 0.05, "q": 0.05, "price": 20, "option_type": "P"},
    {"S": 110, "K": 100, "T": 3, "r": 0.05, "q": 0.05, "price": 20, "option_type": "P"},
    {"S": 100, "K": 110, "T": 3, "r": 0.05, "q": 0.05, "price": 20, "option_type": "P"},
    {"S": 100, "K": 100, "T": 5, "r": 0.05, "q": 0.05, "price": 20, "option_type": "P"},
    {"S": 100, "K": 100, "T": 3, "r": 0.10, "q": 0.05, "price": 20, "option_type": "P"},
    {"S": 100, "K": 100, "T": 3, "r": 0.05, "q": 0.10, "price": 20, "option_type": "P"},
    {"S": 100, "K": 100, "T": 3, "r": 0.05, "q": 0.05, "price": 40, "option_type": "P"},

    {"S": 100, "K": 100, "T": 3, "r": 0.05, "q": 0.05, "price": 20, "option_type": "C"},
    {"S": 110, "K": 100, "T": 3, "r": 0.05, "q": 0.05, "price": 20, "option_type": "C"},
    {"S": 100, "K": 110, "T": 3, "r": 0.05, "q": 0.05, "price": 20, "option_type": "C"},
    {"S": 100, "K": 100, "T": 5, "r": 0.05, "q": 0.05, "price": 20, "option_type": "C"},
    {"S": 100, "K": 100, "T": 3, "r": 0.10, "q": 0.05, "price": 20, "option_type": "C"},
    {"S": 100, "K": 100, "T": 3, "r": 0.05, "q": 0.10, "price": 20, "option_type": "C"},
    {"S": 100, "K": 100, "T": 3, "r": 0.05, "q": 0.05, "price": 40, "option_type": "C"}
    ]

    return test_cases

def test_arithmetic_asian():
    test_cases = [
    {"S": 100, "K": 100, "T": 3, "r": 0.05, "sigma": 0.3, "option_type": "P", "m": 100000, "n": 50, "cv": False},
    {"S": 100, "K": 100, "T": 3, "r": 0.05, "sigma": 0.3, "option_type": "P", "m": 100000, "n": 100, "cv": False},
    {"S": 100, "K": 100, "T": 3, "r": 0.05, "sigma": 0.4, "option_type": "P", "m": 100000, "n": 50, "cv": False},

    {"S": 100, "K": 100,  "T": 3, "r": 0.05, "sigma": 0.3, "option_type": "C", "m": 100000, "n": 50, "cv": False},
    {"S": 100, "K": 100, "T": 3, "r": 0.05, "sigma": 0.3, "option_type": "C", "m": 100000, "n": 100, "cv": False},
    {"S": 100, "K": 100, "T": 3, "r": 0.05, "sigma": 0.4, "option_type": "C", "m": 100000, "n": 50, "cv": False},

    {"S": 100, "K": 100, "T": 3, "r": 0.05, "sigma": 0.3, "option_type": "P", "m": 100000, "n": 50, "cv": True},
    {"S": 100, "K": 100, "T": 3, "r": 0.05, "sigma": 0.3, "option_type": "P", "m": 100000, "n": 100, "cv": True},
    {"S": 100, "K": 100, "T": 3, "r": 0.05, "sigma": 0.4, "option_type": "P", "m": 100000, "n": 50, "cv": True},

    {"S": 100, "K": 100,  "T": 3, "r": 0.05, "sigma": 0.3, "option_type": "C", "m": 100000, "n": 50, "cv": True},
    {"S": 100, "K": 100, "T": 3, "r": 0.05, "sigma": 0.3, "option_type": "C", "m": 100000, "n": 100, "cv": True},
    {"S": 100, "K": 100, "T": 3, "r": 0.05, "sigma": 0.4, "option_type": "C", "m": 100000, "n": 50, "cv": True}
    ]

    return test_cases

def test_arithmetic_basket():
    test_cases = [
    {"S1": 100, "S2": 100, "K": 100, "T": 3, "r": 0.05, "sigma1": 0.3, "sigma2": 0.3, "option_type": "P", "rho": 0.5, "m": 100000, "cv": False},
    {"S1": 100, "S2": 100, "K": 100, "T": 3, "r": 0.05, "sigma1": 0.3, "sigma2": 0.3, "option_type": "P", "rho": 0.9, "m": 100000, "cv": False},
    {"S1": 100, "S2": 100, "K": 100, "T": 3, "r": 0.05, "sigma1": 0.1, "sigma2": 0.3, "option_type": "P", "rho": 0.5, "m": 100000, "cv": False},
    {"S1": 100, "S2": 100, "K": 80, "T": 3, "r": 0.05, "sigma1": 0.3, "sigma2": 0.3, "option_type": "P", "rho": 0.5, "m": 100000, "cv": False},
    {"S1": 100, "S2": 100, "K": 120, "T": 3, "r": 0.05, "sigma1": 0.3, "sigma2": 0.3, "option_type": "P", "rho": 0.5, "m": 100000, "cv": False},
    {"S1": 100, "S2": 100, "K": 100, "T": 3, "r": 0.05, "sigma1": 0.5, "sigma2": 0.5, "option_type": "P", "rho": 0.5, "m": 100000, "cv": False},

    {"S1": 100, "S2": 100, "K": 100, "T": 3, "r": 0.05, "sigma1": 0.3, "sigma2": 0.3, "option_type": "C", "rho": 0.5, "m": 100000, "cv": False},
    {"S1": 100, "S2": 100, "K": 100, "T": 3, "r": 0.05, "sigma1": 0.3, "sigma2": 0.3, "option_type": "C", "rho": 0.9, "m": 100000, "cv": False},
    {"S1": 100, "S2": 100, "K": 100, "T": 3, "r": 0.05, "sigma1": 0.1, "sigma2": 0.3, "option_type": "C", "rho": 0.5, "m": 100000, "cv": False},
    {"S1": 100, "S2": 100, "K": 80, "T": 3, "r": 0.05, "sigma1": 0.3, "sigma2": 0.3, "option_type": "C", "rho": 0.5, "m": 100000, "cv": False},
    {"S1": 100, "S2": 100, "K": 120, "T": 3, "r": 0.05, "sigma1": 0.3, "sigma2": 0.3, "option_type": "C", "rho": 0.5, "m": 100000, "cv": False},
    {"S1": 100, "S2": 100, "K": 100, "T": 3, "r": 0.05, "sigma1": 0.5, "sigma2": 0.5, "option_type": "C", "rho": 0.5, "m": 100000, "cv": False},

    {"S1": 100, "S2": 100, "K": 100, "T": 3, "r": 0.05, "sigma1": 0.3, "sigma2": 0.3, "option_type": "P", "rho": 0.5, "m": 100000, "cv": True},
    {"S1": 100, "S2": 100, "K": 100, "T": 3, "r": 0.05, "sigma1": 0.3, "sigma2": 0.3, "option_type": "P", "rho": 0.9, "m": 100000, "cv": True},
    {"S1": 100, "S2": 100, "K": 100, "T": 3, "r": 0.05, "sigma1": 0.1, "sigma2": 0.3, "option_type": "P", "rho": 0.5, "m": 100000, "cv": True},
    {"S1": 100, "S2": 100, "K": 80, "T": 3, "r": 0.05, "sigma1": 0.3, "sigma2": 0.3, "option_type": "P", "rho": 0.5, "m": 100000, "cv": True},
    {"S1": 100, "S2": 100, "K": 120, "T": 3, "r": 0.05, "sigma1": 0.3, "sigma2": 0.3, "option_type": "P", "rho": 0.5, "m": 100000, "cv": True},
    {"S1": 100, "S2": 100, "K": 100, "T": 3, "r": 0.05, "sigma1": 0.5, "sigma2": 0.5, "option_type": "P", "rho": 0.5, "m": 100000, "cv": True},

    {"S1": 100, "S2": 100, "K": 100, "T": 3, "r": 0.05, "sigma1": 0.3, "sigma2": 0.3, "option_type": "C", "rho": 0.5, "m": 100000, "cv": True},
    {"S1": 100, "S2": 100, "K": 100, "T": 3, "r": 0.05, "sigma1": 0.3, "sigma2": 0.3, "option_type": "C", "rho": 0.9, "m": 100000, "cv": True},
    {"S1": 100, "S2": 100, "K": 100, "T": 3, "r": 0.05, "sigma1": 0.1, "sigma2": 0.3, "option_type": "C", "rho": 0.5, "m": 100000, "cv": True},
    {"S1": 100, "S2": 100, "K": 80, "T": 3, "r": 0.05, "sigma1": 0.3, "sigma2": 0.3, "option_type": "C", "rho": 0.5, "m": 100000, "cv": True},
    {"S1": 100, "S2": 100, "K": 120, "T": 3, "r": 0.05, "sigma1": 0.3, "sigma2": 0.3, "option_type": "C", "rho": 0.5, "m": 100000, "cv": True},
    {"S1": 100, "S2": 100, "K": 100, "T": 3, "r": 0.05, "sigma1": 0.5, "sigma2": 0.5, "option_type": "C", "rho": 0.5, "m": 100000, "cv": True}
    ]

    return test_cases

def test_KIKO_put():
    test_cases = [
    {"S": 100, "K": 100, "T": 3, "r": 0.05, "sigma": 0.3, "L": 80, "U": 120, "n": 50, "R": 4},
    {"S": 110, "K": 100, "T": 3, "r": 0.05, "sigma": 0.3, "L": 80, "U": 120, "n": 50, "R": 4},
    {"S": 100, "K": 120, "T": 3, "r": 0.05, "sigma": 0.3, "L": 80, "U": 120, "n": 50, "R": 4},
    {"S": 100, "K": 100, "T": 5, "r": 0.05, "sigma": 0.3, "L": 80, "U": 120, "n": 50, "R": 4},
    {"S": 100, "K": 100, "T": 3, "r": 0.20, "sigma": 0.3, "L": 80, "U": 120, "n": 50, "R": 4},
    {"S": 100, "K": 100, "T": 3, "r": 0.05, "sigma": 0.5, "L": 80, "U": 120, "n": 50, "R": 4},
    {"S": 100, "K": 100, "T": 3, "r": 0.05, "sigma": 0.5, "L": 90, "U": 120, "n": 50, "R": 4},
    {"S": 100, "K": 100, "T": 3, "r": 0.05, "sigma": 0.5, "L": 80, "U": 160, "n": 50, "R": 4},
    {"S": 100, "K": 100, "T": 3, "r": 0.05, "sigma": 0.5, "L": 80, "U": 120, "n": 150, "R": 4},
    {"S": 100, "K": 100, "T": 3, "r": 0.05, "sigma": 0.5, "L": 80, "U": 120, "n": 50, "R": 10}
    ]

    return test_cases

def test_binomial_american():
    test_cases = [
    {"S": 100, "K": 100, "T": 3, "r": 0.05, "sigma": 0.3, "N": 20, "option_type": "P"},
    {"S": 110, "K": 100, "T": 3, "r": 0.05, "sigma": 0.3, "N": 20, "option_type": "P"},
    {"S": 100, "K": 120, "T": 3, "r": 0.05, "sigma": 0.3, "N": 20, "option_type": "P"},
    {"S": 100, "K": 100, "T": 5, "r": 0.05, "sigma": 0.3, "N": 20, "option_type": "P"},
    {"S": 100, "K": 100, "T": 3, "r": 0.20, "sigma": 0.3, "N": 20, "option_type": "P"},
    {"S": 100, "K": 100, "T": 3, "r": 0.05, "sigma": 0.5, "N": 20, "option_type": "P"},
    {"S": 100, "K": 100, "T": 3, "r": 0.05, "sigma": 0.3, "N": 50, "option_type": "P"},

    {"S": 100, "K": 100, "T": 3, "r": 0.05, "sigma": 0.3, "N": 20, "option_type": "C"},
    {"S": 110, "K": 100, "T": 3, "r": 0.05, "sigma": 0.3, "N": 20, "option_type": "C"},
    {"S": 100, "K": 120, "T": 3, "r": 0.05, "sigma": 0.3, "N": 20, "option_type": "C"},
    {"S": 100, "K": 100, "T": 5, "r": 0.05, "sigma": 0.3, "N": 20, "option_type": "C"},
    {"S": 100, "K": 100, "T": 3, "r": 0.20, "sigma": 0.3, "N": 20, "option_type": "C"},
    {"S": 100, "K": 100, "T": 3, "r": 0.05, "sigma": 0.5, "N": 20, "option_type": "C"},
    {"S": 100, "K": 100, "T": 3, "r": 0.05, "sigma": 0.3, "N": 50, "option_type": "C"}
    ]

    return test_cases