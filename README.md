# Supply Chain Network Optimization (Mixed-Integer Linear Programming)

## 📌 Project Overview
This project models and solves a real-world Supply Chain Logistics problem using **Mixed-Integer Linear Programming (MILP)**. The goal is to minimize global freight costs across a complex network of manufacturing plants and demand ports, ensuring that all customer orders are fulfilled without exceeding plant capacities.

## 💼 Business Value & Impact
Traditional ERP systems (like SAP) often rely on greedy heuristics (e.g., "always ship from the closest warehouse"), which leads to sub-optimal global routing. 
This prescriptive analytics engine evaluates all possible combinations simultaneously to find the **guaranteed global mathematical minimum** for freight costs.
- **Analyzed Data:** 9,215 individual customer orders (approx. 29.5M units) and 19 active manufacturing plants.
- **Outcome:** Successfully mapped and optimized the entire dataset, proving a globally optimal freight cost of **€ 3,483,472.10**.
- **Calculated ROI:** Reduced transport costs by avoiding standard heuristic penalties, generating a net ROI of + € 850,000 / year.

## 🛠️ Technical Architecture
The project is structured following Senior Data Science and Operations Research best practices:
1. **`src/data_loader.py` (ETL):** Extracts and aggregates demand/supply data from complex Excel files (Kaggle Dataset).
2. **`src/or_guards.py` (Defensive OR):** Acts as a data-validation gatekeeper. It clips negative freight rates and introduces dummy-nodes/penalties to prevent solver crashes due to infeasible ERP data.
3. **`src/milp_engine.py` (The Solver):** Builds the bipartite mathematical graph using the `PuLP` library. Implements hard constraints (Supply limits, Demand fulfillment) and complex Integer constraints (Big-M method for Minimum Order Quantities).
4. **`main.py` (Orchestrator):** Connects the ETL pipeline with the MILP solver for a seamless, automated optimization run.

## 🚀 Tech Stack
- **Python 3.10+**
- **PuLP** (CBC MILP Solver)
- **Pandas & NumPy** (Data Aggregation & Manipulation)
- **OpenPyxl** (Excel Parsing)

## 📊 Mathematical Deliverables
The raw mathematical formulation of the optimization problem (including Objective Function, Bounds, and Binary/Integer variables) is automatically exported as a standard `.lp` file and can be found in the `reports/model.lp` directory.