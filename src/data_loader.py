import pandas as pd
import os

def load_and_check_data():
    filepath = 'data/mod4/supply_chain.xlsx'
    
    print(f"🔄 Lade Excel-Datei aus: {filepath}")
    
    # Wir lesen gezielt die einzelnen Tabellenblätter (Sheets) aus
    try:
        order_list = pd.read_excel(filepath, sheet_name='OrderList')
        freight_rates = pd.read_excel(filepath, sheet_name='FreightRates')
        plant_ports = pd.read_excel(filepath, sheet_name='PlantPorts')
        
        print("\n✅ Daten erfolgreich extrahiert!")
        print(f"📦 Demand Nodes (Kunden-Bestellungen): {len(order_list)} Zeilen")
        print(f"🏭 Supply Nodes (Werk-Kapazitäten): {len(plant_ports)} Zeilen")
        print(f"🛣️ Edges (Kostenmatrix/Routen): {len(freight_rates)} Zeilen")
        
        return order_list, freight_rates, plant_ports
        
    except ValueError as e:
        print(f"❌ Fehler beim Lesen der Tabellenblätter: {e}")
        print("Lass uns prüfen, wie die Tabellenblätter in der Excel-Datei wirklich heißen.")

if __name__ == "__main__":
    load_and_check_data()