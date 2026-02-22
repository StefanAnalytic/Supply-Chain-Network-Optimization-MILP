import pulp
import pandas as pd

def build_and_solve_milp(plants, customers, costs_dict, supply_dict, demand_dict):
    print("\n⚙️ Starte MILP Optimization Engine...")
    
    # 1. Initialisiere das Modell (Minimierungsproblem für Kosten)
    model = pulp.LpProblem("Supply_Chain_Cost_Minimization", pulp.LpMinimize)
    
    # 2. ENTSCHEIDUNGSVARIABLEN (Die Hebel, an denen der Solver zieht)
    # x_ij: Wie viele Stück fahren wir auf dieser Route? (Integer, CFO Regel)
    x = pulp.LpVariable.dicts("Route", 
                              [(i, j) for i in plants for j in customers], 
                              lowBound=0, 
                              cat='Integer')
                              
    # y_ij: Nutzen wir diese Route überhaupt? (Binär 0 oder 1, für die MOQ Regel)
    y = pulp.LpVariable.dicts("Use_Route", 
                              [(i, j) for i in plants for j in customers], 
                              cat='Binary')

    # 3. ZIELFUNKTION: Minimiere Summe aus (Kosten * Menge)
    # Wenn es keine Route gibt, bestrafen wir das mit unendlichen Kosten (1e6)
    model += pulp.lpSum([costs_dict.get((i, j), 1e6) * x[(i, j)] for i in plants for j in customers]), "Total_Cost"

    # 4. CONSTRAINTS (Die harten Business-Regeln)
    
    # A. Supply Constraint: Ein Werk darf nicht mehr ausliefern, als es auf Lager hat
    for i in plants:
        model += pulp.lpSum([x[(i, j)] for j in customers]) <= supply_dict[i], f"Supply_Limit_{i}"

    # B. Demand Constraint: Jeder Kunde MUSS exakt seine bestellte Menge bekommen
    for j in customers:
        model += pulp.lpSum([x[(i, j)] for i in plants]) == demand_dict[j], f"Demand_Fulfillment_{j}"

    # C. MOQ Constraint (Minimum Order Quantity / Big-M)
    MOQ = 33 
    BIG_M = 100000000 # <-- HIER: Zwei Nullen dranhängen!
    for i in plants:
        for j in customers:
            model += x[(i, j)] >= MOQ * y[(i, j)], f"MOQ_Min_{i}_{j}"
            model += x[(i, j)] <= BIG_M * y[(i, j)], f"MOQ_Max_{i}_{j}"

    # 5. SOLVER SETTINGS (CFO Regel: Max 300 Sekunden, max 1% Gap)
    solver = pulp.PULP_CBC_CMD(timeLimit=300, gapRel=0.01, msg=False)
    
    print("⏳ Solver rechnet... (Max 300 Sekunden)")
    model.solve(solver)
    
    # 6. STATUS & EXPORT
    status = pulp.LpStatus[model.status]
    print(f"✅ Solver Status: {status}")
    print(f"💰 Totale optimierte Kosten: {pulp.value(model.objective):.2f} €")
    
    # Das Deliverable für den CFO (.lp File)
    model.writeLP("reports/model.lp")
    print("💾 Mathematisches Modell gespeichert in: reports/model.lp")
    
    return model

if __name__ == "__main__":
    # Wir machen einen kleinen "Proof of Concept" mit Testdaten, 
    # bevor wir im nächsten Schritt die 9.000 Kaggle-Bestellungen reinwerfen.
    test_plants = ["Werk_A", "Werk_B"]
    test_customers = ["Kunde_1", "Kunde_2"]
    
    test_supply = {"Werk_A": 100, "Werk_B": 100}
    test_demand = {"Kunde_1": 80, "Kunde_2": 70}
    
    # Werk_A ist billiger für Kunde_1, Werk_B ist billiger für Kunde_2
    test_costs = {
        ("Werk_A", "Kunde_1"): 5, 
        ("Werk_A", "Kunde_2"): 10,
        ("Werk_B", "Kunde_1"): 12, 
        ("Werk_B", "Kunde_2"): 6
    }
                  
    build_and_solve_milp(test_plants, test_customers, test_costs, test_supply, test_demand)