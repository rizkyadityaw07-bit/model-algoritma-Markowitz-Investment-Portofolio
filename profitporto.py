import numpy as np
import gurobipy as gp
from gurobipy import GRB

# 1. Data Saham Blue-Chip BEI (Input Manual / Statis)
tickers = ['BBCA', 'BBRI', 'BMRI', 'BBNI', 'TLKM', 
           'ASII', 'UNTR', 'ICBP', 'KLBF', 'AMRT']

# Harga per lembar (Rp)
prices = np.array([10200, 4800, 6900, 5300, 2900, 
                   5100, 26500, 11800, 1550, 3100])

# Ekspektasi return tahunan (mu)
mu = np.array([0.14, 0.16, 0.18, 0.15, 0.10, 
               0.11, 0.17, 0.13, 0.12, 0.19])

# Matriks Kovarians (Cov) - dibuat dari volatilitas & korelasi antar saham
std = np.array([0.16, 0.22, 0.21, 0.23, 0.19, 0.20, 0.24, 0.15, 0.17, 0.25])
corr = np.full((10, 10), 0.30)       # Asumsi korelasi moderat 0.30 antar saham
np.fill_diagonal(corr, 1.0)
cov = np.outer(std, std) * corr

cost_lot = 100 * prices              # Harga per 1 lot (100 lembar)
m, B, sigma_max = len(tickers), 100_000_000, 0.04

# 2. Gurobi QCP (Eksak)
model = gp.Model()
model.setParam('OutputFlag', 0)

z = model.addMVar(m, vtype=GRB.INTEGER, lb=0)
x = (z * cost_lot) / B

model.setObjective(x @ mu, GRB.MAXIMIZE)
model.addConstr(x @ cov @ x <= sigma_max)       # Batas risiko
model.addConstr(x @ mu >= 0.12)                 # Target return min 12%
model.addConstr(z @ cost_lot <= B)              # Batas budget
model.optimize()

# 3. Greedy Max Return (Aproksimasi)
z_greedy, sisa = np.zeros(m, dtype=int), B
marginal_ret = (cost_lot / B) * mu

while True:
    valid = np.where(cost_lot <= sisa)[0]
    if len(valid) == 0:
        break
    best_j = valid[np.argmax(marginal_ret[valid])]
    z_greedy[best_j] += 1
    sisa -= cost_lot[best_j]

# 4. Cetak Hasil
def cetak(nama, z_val):
    x_val = (z_val * cost_lot) / B
    print(f"\n=== {nama} ===")
    for t, lot, w in zip(tickers, z_val, x_val):
        if lot > 0:
            print(f"{t:<6} : {int(lot):>3} lot ({w*100:>5.2f}%)")
    print(f"Return : {(x_val @ mu)*100:.2f}% | Variance: {x_val @ cov @ x_val:.5f}")

if model.status == GRB.OPTIMAL:
    cetak("GUROBI QCP", np.round(z.X))
cetak("GREEDY MAX RETURN", z_greedy)