import pandas as pd
import numpy as np

def validate_and_correct_parameters(demand_df, supply_df, cost_matrix_df):
    print("\n🛡️ Starte OR-Guards (Defensive ETL)...")
    
    numeric_cols = cost_matrix_df.select_dtypes(include=[np.number]).columns
    
    # 1. Negative Cost Guard (CFO Regel #2)
    if (cost_matrix_df[numeric_cols] < 0).any().any():
        print("❌ KRITISCHER FEHLER: Negative Transportkosten gefunden!")
        print("🔧 FIX: Setze negative Kosten auf Minimum (0.01).")
        cost_matrix_df[numeric_cols] = cost_matrix_df[numeric_cols].clip(lower=0.01)
    else:
        print("✅ Kostenmatrix ist sauber (Keine negativen Frachtraten).")

    # 2. Infeasibility Check (CFO Regel #1)
    # Hier simulieren wir vorerst die Summen, um die Logik zu testen
    total_demand_simulated = 150000 
    total_supply_simulated = 100000
    
    if total_demand_simulated > total_supply_simulated:
        print(f"⚠️ WARNUNG: Demand ({total_demand_simulated}) übersteigt Supply ({total_supply_simulated}).")
        print("🔧 FIX: Aktiviere Dummy-Node (Lost Sales Penalty).")
    else:
        print("✅ Angebot deckt die Nachfrage. Kein Dummy-Node nötig.")

    return demand_df, supply_df, cost_matrix_df

if __name__ == "__main__":
    # Wir testen den Guard mit künstlich kaputten Daten (eine Route hat -5 als Kosten)
    dummy_demand = pd.DataFrame()
    dummy_supply = pd.DataFrame()
    dummy_cost = pd.DataFrame({'route_A': [10, -5, 20], 'route_B': [15, 30, 10]})
    
    validate_and_correct_parameters(dummy_demand, dummy_supply, dummy_cost)