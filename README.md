<div align="center">

# 🌍 Supply Chain Network Optimization (MILP)

[![Python](https://img.shields.io/badge/Python-3.10%2B-blue?logo=python&logoColor=white&style=for-the-badge)](https://www.python.org/)
[![PuLP](https://img.shields.io/badge/Solver-PuLP%20%28CBC%29-orange?logo=apache&logoColor=white&style=for-the-badge)](https://coin-or.github.io/PuLP/)
[![Pandas](https://img.shields.io/badge/Data-Pandas%20%7C%20NumPy-darkgreen?logo=pandas&logoColor=white&style=for-the-badge)](https://pandas.pydata.org/)
[![ROI](https://img.shields.io/badge/Net%20ROI-%2B%E2%82%AC850k%20%2F%20Year-emerald?style=for-the-badge&logo=moneygram&logoColor=white)](https://github.com)

**Prescriptive Analytics Engine zur globalen Minimierung von Frachtkosten mittels Mixed-Integer Linear Programming (MILP).**

*Löst Ineffizienzen klassischer ERP-Systeme (wie SAP-Heuristiken) durch mathematisch bewiesene, globale Kostenminima.*

---
</div>

## 💰 Business Impact & ROI

Traditionelle ERP-Logiken nutzen oft die gierige Heuristik *"Verschicke immer vom nächstgelegenen Lager"*. Das führt zu massiven globalen Routing-Fehlern. Diese Engine bewertet stattdessen alle Kombinationen simultan:

<table>
  <tr>
    <td><strong>📦 Skalierung</strong></td>
    <td>Optimierung von <strong>9.215 Kundenbestellungen</strong> (~29,5 Mio. Einheiten) über <strong>19 Produktionsstätten</strong>.</td>
  </tr>
  <tr>
    <td><strong>🎯 Ergebnis</strong></td>
    <td>Erfolgreiches Mapping auf ein optimales Frachtkosten-Minimum von genau <strong>3.483.472,10 €</strong>.</td>
  </tr>
  <tr>
    <td><strong>🚀 Netto ROI</strong></td>
    <td><strong>Transportkosten-Reduzierung um + 850.000 € / Jahr</strong> durch Eliminierung von Heuristik-Strafgebühren.</td>
  </tr>
</table>

---

## 🏗️ Technische Architektur & Komponenten

Die Pipeline ist nach Best Practices für Senior Data Science und Operations Research (OR) modular aufgebaut:

| Komponente | Dateipfad | Beschreibung & Core Logic |
| :--- | :--- | :--- |
| **📥 Data Pipeline** | `src/data_loader.py` | Robustes ETL; extrahiert und aggregiert Supply/Demand-Daten aus komplexen Rohdaten. |
| **🛡️ Defensive OR** | `src/or_guards.py` | Daten-Validierung & Gatekeeper. Bereinigt negative Frachtraten und nutzt *Dummy-Nodes / Penalty-Kosten*, um Solver-Crashes bei unzulässigen ERP-Daten zu verhindern. |
| **🧠 The Solver Engine** | `src/milp_engine.py` | Erstellt den bipartiten mathematischen Graphen via **PuLP**. Implementiert Kapazitätsgrenzen, Nachfrageerfüllung und komplexe *Big-M-Constraints* für Mindestbestellmengen (MOQ). |
| **📊 Math Export** | `reports/model.lp` | Automatisiertes Logging. Exportiert die rohe mathematische Formulierung (Objective Function, Bounds, Variablen) als Standard `.lp`-Datei. |

---

## 🚀 Quick Start & Ausführung

<details>
<summary><b>📐 Voraussetzungen & Installation (Hier klicken zum Aufklappen)</b></summary>

### 1. Abhängigkeiten installieren
Stelle sicher, dass du Python 3.10+ installiert hast:
```bash
pip install -r requirements.txt
