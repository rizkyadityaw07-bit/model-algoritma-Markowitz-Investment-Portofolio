import gurobipy as gp
from gurobipy import GRB
import numpy as np

try:
    #initialize the model
    m = gp.Model("Index01Knapsack")

    #Dataset Hardcode
    c = 15
    w = np.array([5, 2, 12, 2, 2, 2, 3, 6])
    v = np.array([1, 2, 20, 2, 2, 2, 3, 4])
    n = len(w)

    #define a gurobi 1-D Matrix variable (MVar) of the same length
    x = m.addVars(n, vtype=GRB.BINARY, name="x")

    # capacity constraint
    m.addConstr(gp.quicksum(w[i] * x[i] for i in range(n)) <= c, "Capacity")

    # objective function
    m.setObjective(gp.quicksum(v[i] * x[i] for i in range(n)), GRB.MAXIMIZE)

    # solver
    #optimize model
    m.optimize()

    #display the results
    if m.status == GRB.OPTIMAL:
        print('Pendapatan: %g' % m.ObjVal)

        for v in m.getVars():
            print('%s = %g' % (v.varName, v.x))
    else: print('optimization endeed with status %d' % m.status)

except gp.GurobiError as e:
    print("Error code " + str(e.errno) + ": " + str(e))

except AttributeError:
    print("Encountered an attribute error")
