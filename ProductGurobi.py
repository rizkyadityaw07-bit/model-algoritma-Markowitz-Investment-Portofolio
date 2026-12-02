import gurobipy as gp
from gurobipy import GRB

'''
max 30000x1 + 50000x2 -> max pendapatan penjualan
s.t.
  x1 + x2 <= 20 -> maksimal jumlah klng soda yng ada
  x1 + 3x2 <= 30 -> maks jumlah klng susu yg ada
  x1 > 0 -> min klng soda yg terjual
  x2 > 0 -> min klng susu yg terjual

'''

try:
  #create model
  m = gp.Model("minumangurobi")

  #decision var
  x1 = m.addVar(vtype=GRB.CONTINUOUS, name="banyak liter minum A")
  x2 = m.addVar(vtype=GRB.CONTINUOUS, name="banyak liter minum B")

  m.addConstr(x1 + x2 <= 20, "maks soda")
  m.addConstr(x1 + 3 * x2 <= 30, "maks susu")
  m.addConstr(x1 >= 0, "min soda")
  m.addConstr(x2 >= 0, "min susu")

  m.setObjective(30000*x1 + 50000*x2, GRB.MAXIMIZE)

  m.optimize()

  print('Pendapatan: %g' % m.ObjVal)

  for v in
      print('%s = %g' % (v.varName, v.x))

except gp.GurobiError as e:
  print('Error code ' + str(e.errno) + ': ' + str(e))
except AttributeError:
  print('Encountered an attribute error')