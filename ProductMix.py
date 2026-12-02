import gurobipy as gp
from gurobipy import GRB
import numpy as np

try:
    # Initialize the model
    m = gp.Model("ProdukMainan")

    # Dataset Hardcode
    #A = np.array([
    #   [3, 2, 3],
    #   [3, 5, 2],
    #   [5, 6, 5]])
    A = np.array([[1,1], [2,1]])

    #p = np.array([30, 35, 32])
    p = np.array([3,2])

    #h = np.array([600, 800, 1200])
    h = np.array([80,100])

    # Decision Variables
    upper_bounds = [15, GRB.INFINITY]
    lower_bounds = [5, 66]
    #x = m.addMVar(shape=len(p), lb = 0, vtype=GRB.INTEGER, name="x")
    x = m.addMVar(shape=len(p), lb = lower_bounds, ub =upper_bounds, vtype=GRB.INTEGER, name="x")

    # Constraint
    m.addConstr(A @ x <= h, name="max_machine_processing_constr")

    # Objective Function
    m.setObjective(p @ x, GRB.MAXIMIZE)

    # Optimize
    m.optimize()

    # Display result
    if m.status == GRB.OPTIMAL:
        print("Keuntungan maksimum: %g" % m.ObjVal)

        for var in m.getVars():
            print("%s = %g" % (var.varName, var.x))
    else:
        print("Optimization ended with status %d" % m.status)

except gp.GurobiError as e:
    print("Error code " + str(e.errno) + ": " + str(e))

except AttributeError as e:
    print("Encountered an attribute error:", e)