import gurobipy as gp
from gurobipy import GRB
import numpy as np

# 1. Inisialisasi Data Dummy (5 Saham Blue-Chip Indonesia)
stocks = ['BBCA', 'BBRI', 'TLKM', 'BMRI', 'ASII']
n = len(stocks)

# Expected return tahunan
mu = np.array([0.12, 0.15, 0.08, 0.14, 0.10])

# Matriks Covariance (Risiko dan korelasi antar saham)
cov_matrix = np.array([
    [0.040, 0.025, 0.015, 0.020, 0.010],
    [0.025, 0.050, 0.020, 0.030, 0.015],
    [0.015, 0.020, 0.030, 0.010, 0.012],
    [0.020, 0.030, 0.010, 0.060, 0.020],
    [0.010, 0.015, 0.012, 0.020, 0.045]
])

target_return = 0.12 # Target keuntungan minimum 12%

try:
    # 2. Inisialisasi Model Gurobi
    m = gp.Model("Markowitz_Portfolio_Optimization")

    # 3. Definisi Variabel Keputusan (Bobot investasi tiap saham, 0 <= w <= 1)
    w = m.addMVar(n, lb=0.0, ub=1.0, name="weights")

    # 4. Fungsi Objektif: Minimalkan Varians Portofolio (w^T * Cov * w)
    portfolio_variance = w @ cov_matrix @ w
    m.setObjective(portfolio_variance, GRB.MINIMIZE)

    # 5. Constraints (Kendala)
    # Kendala 1: Return portofolio harus memenuhi atau melebihi target return
    m.addConstr(w @ mu >= target_return, "Return_Constraint")

    # Kendala 2: Total bobot investasi harus sama dengan 1 (100% dana dialokasikan)
    m.addConstr(w.sum() == 1.0, "Budget_Constraint")

    # 6. Jalankan Optimasi
    m.optimize()

    # 7. Tampilkan Hasil
    if m.status == GRB.OPTIMAL:
        print("-" * 30)
        print("HASIL OPTIMASI PORTOFOLIO")
        print("-" * 30)
        print(f"Risiko Portofolio (Varians) : {m.objVal:.6f}")
        print(f"Target Return Minimum       : {target_return:.2%}")
        print("\nAlokasi Bobot Optimal:")
        for i in range(n):
            print(f"- {stocks[i]}: {w.X[i]:.2%}")
            
except gp.GurobiError as e:
    print(f"Error code {e.errno}: {e}")
except Exception as e:
    print(f"Terjadi kesalahan: {e}")