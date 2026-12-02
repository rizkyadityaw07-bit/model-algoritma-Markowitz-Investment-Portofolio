import gurobipy as gp
from gurobipy import GRB
import numpy as np

try:
    # Initialize the model
    m = gp.Model("Index01Knapsack")

    # Dataset Hardcode
    c = 15
    w = np.array([5, 2, 12, 2, 2, 2, 3, 6])
    v = np.array([1, 2, 20, 2, 2, 2, 3, 4])

    # Decision Variables
    x = m.addMVar(shape=len(w), vtype=GRB.BINARY, name="x")

    # Constraint
    m.addConstr(w @ x <= c, name="Knapsack_capacity_constr")

    # Objective Function
    total_val = v @ x
    m.setObjective(total_val, GRB.MAXIMIZE)

    # Optimize
    m.optimize()

    # Display result
    if m.status == GRB.OPTIMAL:
        print("Pendapatan: %g" % m.ObjVal)

        for var in m.getVars():
            print("%s = %g" % (var.varName, var.x))
    else:
        print("Optimization ended with status %d" % m.status)

except gp.GurobiError as e:
    print("Error code " + str(e.errno) + ": " + str(e))

except AttributeError as e:
    print("Encountered an attribute error:", e)