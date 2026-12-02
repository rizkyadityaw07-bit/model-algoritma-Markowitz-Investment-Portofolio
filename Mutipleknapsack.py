import gurobipy as gp
from gurobipy import GRB
import numpy as np

try:
    # Initialize the model
    model = gp.Model("Index01Knapsack")

    # Dataset Hardcode
    c = np.array([15, 12])
    w = np.array([5, 2, 12, 2, 2, 2, 3, 6])
    v = np.array([1, 2, 20, 2, 2, 2, 3, 4])

    n = len(w)
    m = len(c)

    # Decision Variables
    x = model.addVars(n, m, vtype=GRB.BINARY, name="x")

    # Constraint
    for j in range(m):
        model.addConstr(
            gp.quicksum(w[i] * x[i, j] for i in range(n)) <= c[j]
        )

    for i in range(n):
        model.addConstr(
            gp.quicksum(x[i, j] for j in range(m)) <= 1
        )

    # Objective Function
    model.setObjective(
        gp.quicksum(v[i] * x[i, j] for i in range(n) for j in range(m) ),
 GRB.MAXIMIZE)

    # Optimize
    model.optimize()

    # Display result
    if model.status == GRB.OPTIMAL:
        print("Pendapatan: %g" % model.ObjVal)

        for var in model.getVars():
            print("%s = %g" % (var.varName, var.x))

    else:
        print("Optimization ended with status %d" % model.status)

except gp.GurobiError as e:
    print("Error code " + str(e.errno) + ": " + str(e))

except AttributeError as e:
    print("Encountered an attribute error:", e)