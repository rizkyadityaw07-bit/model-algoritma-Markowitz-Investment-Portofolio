import gurobipy as gp
from gurobipy import GRB
import numpy as np

try:
    # initialize the model
    m = gp.Model("ProgramDiet")

    # Dataset Hardcode
    h = np.array([0.5, 0.2, 0.3, 0.8])

    # kandungan nutrisi dalam bentuk martriks
    A = np.array([[400, 200, 150, 500], # kalori
                    [3, 2, 0, 0], # chocolate
                    [2, 2, 4, 4], # sugar
                    [2, 4, 1, 5]  # fat
    ])

    # kebutuhan minimum
    b = np.array([500, 6, 10, 8])
    n = len(h)
   
    # Daftar nama makanan untuk label variabel
    nama_makanan = ["brownie", "chocolate ice cream", "cola", "pineapple cheesecake"]

    # decision variables (menggunakan list nama makanan agar outputnya sesuai)
    x = m.addMaVar(shape = n, vtype=GRB.INTEGER, name=nama_makanan)

    # constraints menggunakan loopingan untuk memudahkan kode tidak terlalu panjang karena perhitungannya menggunakan matriks
    #for j in range(len(b)): m.addConstr(gp.quicksum(a[j, i] * x[i] for i in range(n)) >= b[j])
    m.addConstr(A @ x >= b, name="min_nutrisi")
    # objective function
    
    #m.setObjective(gp.quicksum(c[i] * x[i] for i in range(n)),GRB.MINIMIZE)
    m.setObjective(h @ x,GRB.MINIMIZE)

    # optimize model
    m.optimize()

    # display the results
    if m.status == GRB.OPTIMAL:
        print('Biaya minimum: $ %g' % m.ObjVal)

        for v in m.getVars():
            print('%s = %g' % (v.varName, v.x))
    else:
        print('optimization ended with status %d' % m.status)

except gp.GurobiError as e:
    print("Error code " + str(e.errno) + ": " + str(e))

except AttributeError:
    print("Encountered an attribute error")