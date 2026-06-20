# FITE7405 Assignment 3: Mini Option Pricer

---

## 📋 Project Description

This project implements a **Mini Option Pricer** as part of the FITE7405 Techniques in Computational Finance course at the University of Hong Kong. The tool supports pricing of various exotic and standard options using analytical formulas, Monte Carlo simulation (with control variates), Quasi-Monte Carlo, and binomial tree methods.

The application includes a user-friendly web-based GUI built with Flask, allowing easy parameter input and result visualization.

## ✨ Features Implemented

### Core Pricing Models

| Task | Model | Method |
|------|------|--------|
| 1 | European Call/Put | Black-Scholes closed-form |
| 2 | Implied Volatility | Numerical solver |
| 3 | Geometric Asian | Closed-form |
| 3 | Geometric Basket (2 assets) | Closed-form |
| 4 | Arithmetic Asian | Monte Carlo + Control Variate |
| 5 | Arithmetic Basket (2 assets) | Monte Carlo + Control Variate |
| 6 | KIKO Put with Rebate | Quasi-Monte Carlo |
| 7 | American Call/Put | Binomial Tree |

### Additional Features
- Clean web GUI (`app.py`)
- Input validation
- 95% confidence intervals for Monte Carlo methods
- Comprehensive test cases with analysis
- Reproducible results (fixed random seeds)

---

## 🚀 How to Run

### 1. Clone the Repository
```bash
git clone <your-repo-url>
cd FITE7405_Assignment3_Group15