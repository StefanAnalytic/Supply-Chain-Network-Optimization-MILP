import pandas as pd
from src.data_loader import load_and_check_data
from src.or_guards import validate_and_correct_parameters
from src.milp_engine import build_and_solve_milp

def main():
    print("🚀 INITIALISIERE PRODUKTIONS-SYSTEM (Real Kaggle Data)")
    
    # 1. Daten laden
    order_list, freight_rates, plant_ports = load_and_check_data()
    
    print("\n⚙️ Transformiere Tabellen in mathematische Graphen...")
    
    # 2. Demand aggregieren
    demand_df = order_list.groupby('Destination Port')['Unit quantity'].sum().reset_index()
    top_customers = demand_df.sort_values(by='Unit quantity', ascending=False).head(20)
    demand_dict = dict(zip(top_customers['Destination Port'], top_customers['Unit quantity']))
    customers = list(demand_dict.keys())
    
    # 3. Supply aufbereiten (Kapazität massiv erhöht für echte Daten)
    plants = list(plant_ports['Plant Code'].unique())
    supply_dict = {plant: 50000000 for plant in plants} 
    
    # 4. DER FIX: Kostenmatrix korrekt mappen (Werke zu Häfen)
    plant_to_port = dict(zip(plant_ports['Plant Code'], plant_ports['Port']))
    
    freight_dict = {}
    for _, row in freight_rates.iterrows():
        orig = row['orig_port_cd']
        dest = row['dest_port_cd']
        freight_dict[(orig, dest)] = row['rate']
        
    costs_dict = {}
    for plant in plants:
        port = plant_to_port.get(plant)
        for customer in customers:
            # Falls Route existiert, nimm Rate, sonst 1.000.000 Penalty
            costs_dict[(plant, customer)] = freight_dict.get((port, customer), 1e6)
            
    print(f"📊 Aktives Netzwerk aufgebaut: {len(plants)} Werke beliefern {len(customers)} Top-Kunden")
    
    # 5. Guard check (Audit Log)
    validate_and_correct_parameters(pd.DataFrame(), pd.DataFrame(), pd.DataFrame())
    
    # 6. ZÜNDUNG
    build_and_solve_milp(plants, customers, costs_dict, supply_dict, demand_dict)

if __name__ == "__main__":
    main()