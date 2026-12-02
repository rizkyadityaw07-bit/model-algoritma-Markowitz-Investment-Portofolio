import gurobipy as gp
from gurobipy import GRB

'''
    Maximize y = 3X1 + 2X2 (2a)
    Subject to:
    X1 + X2 ≤ 80 (2b) 
    2X1 + X2 ≤ 100 (2c) 
    X1 ≤ 40 (2d)
    X1, X2 ≥ 0 (2e) 
    X1, X2 ∈ ℤ (2f)
'''

try:
    # create model
    m = gp.Model("produk_2Jenis")

    # decision variable
    x1 = m.addVar(vtype=GRB.INTEGER, name="jumlah unit p1")
    x2 = m.addVar(vtype=GRB.INTEGER, name="jumlah unit p2")

    # constraints
    m.addConstr(x1 + x2 <= 80, "Maks Bahan Baku")
    m.addConstr(2 * x1 + x2 <= 100, "Maks Mesin")
    m.addConstr(x1 <= 40, "Maks Produksi P1")
    m.addConstr(x1 >= 0, "LBp1")
    m.addConstr(x2 >= 0, "LBp2")

    # objective function
    m.setObjective(3 * x1 + 2 * x2, GRB.MAXIMIZE)

    # optimization
    m.optimize()

    #Penafsiran
    if m.status == GRB.OPTIMAL:
        #display value
        print('Pendapatan: %g' % m.ObjVal)
        #display name
        for v in m.getVars():
            print('%s = %g' % (v.varName, v.x))

    #menampilkan total unit bahan baku dan mesin yang digunakan
    print("penggunaan bahan baku = ", x1.x + x2.x, " unit")
    print("penggunaan mesin = ", 2 * x1.x + x2.x, " unit")  

except gp.GurobiError as e:
    print("Error code " + str(e.errno) + ": " + str(e))

except AttributeError:
    print("Encountered an attribute error")