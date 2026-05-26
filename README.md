# FastBox Delivery System

This project simulates one day of deliveries for a fictional logistics company called FastBox. It reads warehouse, delivery agent, and package data from a JSON file, assigns each package to the nearest agent, calculates delivery distances, and saves a delivery report.

## Folder Structure

Place `main.py` and all JSON files in the same folder:

```text
DeliverySystemAssignment/
  main.py
  base_case.json
  test_case_1.json
  test_case_2.json
  test_case_3.json
  test_case_4.json
  test_case_5.json
  test_case_6.json
  test_case_7.json
  test_case_8.json
  test_case_9.json
  test_case_10.json
```

## Requirements

- Python 3
- No external libraries are required

The program only uses built-in Python modules:

- `json`
- `math`
- `argparse`
- `pathlib`
- `csv`

## How It Works

1. Reads the input JSON file.
2. Loads warehouses, agents, and packages.
3. For each package, finds the nearest agent to the package warehouse using Euclidean distance.
4. Calculates the total distance traveled by each agent:

```text
agent to warehouse + warehouse to destination
```

5. Calculates each agent's efficiency:

```text
total_distance / packages_delivered
```

6. Selects the best agent with the lowest efficiency value.
7. Saves the final result to `report.json`.
8. Exports the best agent details to a CSV file.
9. Creates an ASCII route visualization file.

## Assumptions

1. Each package is assigned to the nearest delivery agent based on Euclidean distance from the agent's location to the package warehouse.

2. Delivery distance is calculated as:

```text
agent to warehouse + warehouse to destination
```

3. Agent locations remain fixed during the simulation. Each package assignment is calculated from the agent's original starting location.

4. Efficiency is calculated as:

```text
total_distance / packages_delivered
```

5. The best agent is the agent with the lowest efficiency value.

6. If two agents are at the same distance from a warehouse, the alphabetically first agent is selected.

7. The program supports both input JSON formats provided with the assignment:

- `base_case.json` uses list-based `warehouses` and `agents`, and package data uses `warehouse_id`.
- `test_case_*.json` uses dictionary-based `warehouses` and `agents`, and package data uses `warehouse`.

## How to Run

Run the program from the project folder.

For the base case:

```powershell
python main.py base_case.json
```

This creates:

```text
report.json
best_agent.csv
routes_ascii.txt
```

To choose a custom output file:

```powershell
python main.py base_case.json -o my_report.json
```

To choose custom bonus output files:

```powershell
python main.py base_case.json -o report.json --csv top_agent.csv --routes routes.txt
```

To run a test case:

```powershell
python main.py test_case_1.json -o report_test_case_1.json
```

## Bonus Features

This project includes two optional bonus features from the assignment.

### CSV Export

The best performing agent is exported to `best_agent.csv`.

Example:

```csv
agent_id,packages_delivered,total_distance,efficiency
A3,1,14.14,14.14
```

### ASCII Route Visualization

Each delivery route is saved to `routes_ascii.txt`.

Example:

```text
P1: A1 (5, 5) -> W1 (0, 0) -> Destination (30, 40) [distance: 57.07]
```

## Example Output

The generated report will look like this:

```json
{
    "A1": {
        "packages_delivered": 2,
        "total_distance": 78.28,
        "efficiency": 39.14
    },
    "A2": {
        "packages_delivered": 2,
        "total_distance": 72.24,
        "efficiency": 36.12
    },
    "A3": {
        "packages_delivered": 1,
        "total_distance": 14.14,
        "efficiency": 14.14
    },
    "best_agent": "A3"
}
```

## Notes

- The program supports both JSON formats provided in the assignment.
- `base_case.json` uses `warehouse_id`.
- The test cases use `warehouse`.
- The total number of delivered packages should always match the total number of packages in the input file.