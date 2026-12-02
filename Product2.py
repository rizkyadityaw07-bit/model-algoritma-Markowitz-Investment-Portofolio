import gurobipy as gp
from gurobipy import GRB

'''
max Maximize y = 30X1 + 35X2 + 32X3 (1a)
Subject to:
3X1 + 2X2 + 3X3 ≤ 600 (1b) *M1
3X1 + 5X2 + 2X3 ≤ 800 (1c) *M2
5X1 + 6X2 + 5X3 ≤ 1200 (1d) *M3
X1, X2, X3 ≥ 0 (1e) 
X1, X2, X3 ∈ ℤ (1f)

'''

try:
    #BUAT MODEL
    m = gp.Model("produk_3Jenis")

    #decision var
    x1 = m.addVar(vtype=GRB.INTEGER, name="jumlah unit p1")
    x2 = m.addVar(vtype=GRB.INTEGER, name="jumlah unit p2")
    x3 = m.addVar(vtype=GRB.INTEGER, name="jumlah unit p3")

    #daftar constraint
    m.addConstr(3 * x1 + 2 * x2 + 3 * x3 <= 600, "Maks M1")
    m.addConstr(3 * x1 + 5 * x2 + 2 * x3 <= 800, "Maks M2")
    m.addConstr(5 * x1 + 6 * x2 + 5 * x3 <= 1200, "Maks M3")

    #batas minimal >=tidak boleh negatif
    m.addConstr(x1 >= 0, "LBp1")
    m.addConstr(x2 >= 0, "LBp2")
    m.addConstr(x3 >= 0, "LBp3")

    #setobjective function
    m.setObjective(30 * x1 + 35 * x2 + 32 * x3, GRB.MAXIMIZE)

    #solver
    m.optimize()

    #penafsiran hasil optimasi 
    if m.status == GRB.OPTIMAL:
    #menunjukan hasil
      print('Pendapatan: %g' % m.ObjVal)
    #display hasil
      for v in m.getVars():
        print('%s = %g' % (v.varName, v.x))

    #menampilkan penggunaan mesin
    print("penggunaan mesin M1 = ", 3 * x1.x + 2 * x2.x + 3 * x3.x, " jam")
    print("penggunaan mesin M2 = ", 3 * x1.x + 5 * x2.x + 2 * x3.x, " jam")
    print("penggunaan mesin M3 = ", 5 * x1.x + 6 * x2.x + 5 * x3.x, " jam")

except gp.GurobiError as e:
  print('Error code ' + str(e.errno) + ': ' + str(e))
except AttributeError:
  print('Encountered an attribute error')