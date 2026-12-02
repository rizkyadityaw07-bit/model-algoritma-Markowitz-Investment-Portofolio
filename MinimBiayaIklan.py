#535250110_Rizky_Aditya_Wardana_soal no 1
import gurobipy as gp
from gurobipy import GRB

'''
    Minimize y = 50X1 + 100X2 (3a) minimalkan biaya iklan
    Subject to:
    7X1 + 2X2 ≥ 28 (3b) minim penonton wanita
    2X1 + 12X2 ≥ 24 (3c) minim penonton pria
    X1, X2 ≥ 0 (3d)
    X1, X2 ∈ ℤ (3e)
'''

try:
    # create model
    m = gp.Model("iklan_produk")

    # decision variable
    x1 = m.addVar(vtype=GRB.INTEGER, name="jumlah spot komedi")
    x2 = m.addVar(vtype=GRB.INTEGER, name="jumlah spot sepak bola")

    # constraints
    m.addConstr(7 * x1 + 2 * x2 >= 28, "Min Penonton Wanita")
    m.addConstr(2 * x1 + 12 * x2 >= 24, "Min Penonton Pria")
    m.addConstr(x1 >= 0, "LBx1")
    m.addConstr(x2 >= 0, "LBx2")

    # objective function, pake minimize karena untuk meminimalkan biaya iklan
    m.setObjective(50 * x1 + 100 * x2, GRB.MINIMIZE)

    # optimization
    m.optimize()

    # Penafsiran
    if m.status == GRB.OPTIMAL:
        # display value
        print('minimal biaya pengeluaran: %g' % m.ObjVal)
        # display name
        for v in m.getVars():
            print('%s = %g' % (v.varName, v.x))

    # menampilkan total pencapaian penonton wanita dan pria
    print("total penonton wanita = ", 7 * x1.x + 2 * x2.x, " juta")
    print("total penonton pria = ", 2 * x1.x + 12 * x2.x, " juta")  

except gp.GurobiError as e:
    print("Error code " + str(e.errno) + ": " + str(e))

except AttributeError:
    print("Encountered an attribute error")