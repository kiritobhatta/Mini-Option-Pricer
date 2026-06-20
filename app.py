import sys
import os
sys.path.append(os.path.abspath("Scripts"))
from Scripts.arithmetic_asian import arithmetic_asian
from Scripts.black_scholes import black_scholes
from Scripts.arithmetic_basket import arithmetic_basket
from Scripts.geometric_asian import geometric_asian
from Scripts.geometric_basket import geometric_basket
from Scripts.KIKO import KIKO   
from Scripts.implied_vol import iv_calculator
from Scripts.binomial_american import binomial_american
from flask import Flask, render_template, request

app = Flask(__name__)

@app.route('/', methods=['GET', 'POST'])
def index():
    price = None
    confidence_interval = None
    delta=None
    method = request.form.get('method', 'black_scholes') 
    
    if request.method == 'POST':
        try:
            if method == 'black_scholes':
                model = black_scholes()
                price = model.bs_price(
                   float(request.form['S']), float(request.form['K']),
                   float(request.form['T']), float(request.form['r']), float(request.form['q']),
                   float(request.form['sigma']), str(request.form['option_type'])
                )
            elif method == 'implied_vol':
                model = iv_calculator()
                price = model.implied_vol(
                    float(request.form['S']), float(request.form['K']), float(request.form['T']),
                    float(request.form['r']), float(request.form['q']), float(request.form['price']),
                    str(request.form['option_type'])
                )
            elif method == 'arithmetic_asian':
                model = arithmetic_asian()
                price, confidence_interval = model.aa_price(
                    float(request.form['S']), float(request.form['K']),
                    float(request.form['T']), float(request.form['r']),
                    float(request.form['sigma']), str(request.form['option_type']),
                    int(request.form['n']), int(request.form['m']), request.form.get('cv') == 'True'
                )
            elif method == 'geometric_asian':
                model = geometric_asian()
                price = model.ga_price(
                    float(request.form['S']), float(request.form['K']),
                    float(request.form['T']), float(request.form['r']),
                    float(request.form['sigma']), str(request.form['option_type']), int(request.form['n'])
                )
            elif method == 'arithmetic_basket':
                model = arithmetic_basket()
                price, confidence_interval = model.ab_price(
                    float(request.form['S1']), float(request.form['S2']),
                    float(request.form['K']), float(request.form['T']),
                    float(request.form['r']), float(request.form['sigma1']), float(request.form['sigma2']),
                    str(request.form['option_type']), float(request.form['rho']), int(request.form['m']), request.form.get('cv') == 'True'
                )
            elif method == 'geometric_basket':
                model = geometric_basket()
                price = model.gb_price(
                    float(request.form['S1']), float(request.form['S2']),
                    float(request.form['K']), float(request.form['T']),
                    float(request.form['r']), float(request.form['sigma1']), float(request.form['sigma2']),
                    str(request.form['option_type']), float(request.form['rho'])
                )
            elif method == 'kiko':
                model = KIKO()
                price, confidence_interval, delta = model.kiko_price(
                    float(request.form['S']), float(request.form['K']),
                    float(request.form['T']), float(request.form['r']),
                    float(request.form['sigma']), float(request.form['L']),
                    float(request.form['U']), int(request.form['n']), float(request.form['R'])
                )
            elif method == 'binomial_american':
                model = binomial_american()
                price = model.ba_price(
                    float(request.form['S']), float(request.form['K']),
                    float(request.form['T']), float(request.form['r']),
                    float(request.form['sigma']), str(request.form['option_type']),
                    int(request.form['N'])
                )
        except (ValueError, KeyError) as e:
            price = f"{str(e)}"

    return render_template('index.html', price=price, confidence_interval=confidence_interval,delta=delta,method=method)

if __name__ == '__main__':
    app.run(debug=True)