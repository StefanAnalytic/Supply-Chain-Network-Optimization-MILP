# 🌍 Supply Chain Network Optimization (MILP)

> Prescriptive Analytics Engine zur globalen Minimierung von Frachtkosten mittels Mixed-Integer Linear Programming (MILP).

**Tech Stack:** `Python 3.10+` | `PuLP (CBC Solver)` | `Pandas` | `NumPy`

## 💰 Business Impact & ROI

Herkömmliche ERP-Systeme (wie SAP) nutzen oft simple Heuristiken (*"versende vom nächsten Lager"*), was zu suboptimalen Routen führt. Dieses Projekt berechnet stattdessen das garantierte globale mathematische Minimum:

* **📦 Scale:** Optimierung von 9.215 Kundenbestellungen (~29,5 Mio. Einheiten) über 19 Produktionsstätten.
* **🎯 Outcome:** Erfolgreiches Mapping auf optimale Frachtkosten von 3.483.472,10 €.
* **🚀 Net ROI:** Transportkosten-Reduzierung um **+ 850.000 € / Jahr** im Vergleich zu Standard-Heuristiken.

## 🏗️ Architektur & Features

* **📥 Data Pipeline** (`src/data_loader.py`): Extraktion und Aggregation komplexer Excel-Rohdaten.
* **🛡️ Defensive OR** (`src/or_guards.py`): Intelligenter Gatekeeper – fängt negative Frachtraten ab und nutzt Dummy-Nodes/Penalties, um Solver-Abstürze durch fehlerhafte ERP-Daten zu verhindern.
* **🧠 The Solver** (`src/milp_engine.py`): Baut den bipartiten Graphen. Implementiert harte Kapazitätsgrenzen und komplexe Integer-Constraints (Big-M Methode für Mindestbestellmengen).
* **📊 Math Export** (`reports/model.lp`): Automatischer Export der rohen mathematischen Formulierung (Objective Function, Bounds, Variablen) für volle Transparenz.

## 🚀 Quick Start

```bash
# 1. Abhängigkeiten installieren
pip install -r requirements.txt

# 2. Orchestrator starten (ETL Pipeline + MILP Solver)
python main.py
