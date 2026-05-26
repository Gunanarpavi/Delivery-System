import argparse
import csv
import json
import math
from pathlib import Path


def normalize_locations(raw_items):
    """Return {"id": [x, y]} for both assignment JSON formats."""
    if isinstance(raw_items, dict):
        return raw_items

    locations = {}
    for item in raw_items:
        locations[item["id"]] = item["location"]
    return locations


def distance(point_a, point_b):
    return math.sqrt((point_a[0] - point_b[0]) ** 2 + (point_a[1] - point_b[1]) ** 2)


def nearest_agent(agent_locations, warehouse_location):
    return min(
        sorted(agent_locations),
        key=lambda agent_id: distance(agent_locations[agent_id], warehouse_location),
    )


def package_warehouse_id(package):
    return package.get("warehouse_id") or package.get("warehouse")


def build_report(data):
    warehouses = normalize_locations(data["warehouses"])
    agents = normalize_locations(data["agents"])
    routes = []

    report = {
        agent_id: {
            "packages_delivered": 0,
            "total_distance": 0.0,
            "efficiency": 0.0,
        }
        for agent_id in agents
    }

    for package in data["packages"]:
        warehouse_id = package_warehouse_id(package)
        warehouse_location = warehouses[warehouse_id]
        agent_id = nearest_agent(agents, warehouse_location)

        delivery_distance = (
            distance(agents[agent_id], warehouse_location)
            + distance(warehouse_location, package["destination"])
        )

        report[agent_id]["packages_delivered"] += 1
        report[agent_id]["total_distance"] += delivery_distance
        routes.append(
            {
                "package_id": package["id"],
                "agent_id": agent_id,
                "agent_location": agents[agent_id],
                "warehouse_id": warehouse_id,
                "warehouse_location": warehouse_location,
                "destination": package["destination"],
                "distance": delivery_distance,
            }
        )

    for agent_report in report.values():
        delivered = agent_report["packages_delivered"]
        total_distance = agent_report["total_distance"]

        agent_report["total_distance"] = round(total_distance, 2)
        agent_report["efficiency"] = round(total_distance / delivered, 2) if delivered else 0.0

    report["best_agent"] = find_best_agent(report)
    return report, routes


def find_best_agent(report):
    active_agents = {
        agent_id: agent_report
        for agent_id, agent_report in report.items()
        if isinstance(agent_report, dict) and agent_report["packages_delivered"] > 0
    }

    if not active_agents:
        return None

    return min(active_agents, key=lambda agent_id: active_agents[agent_id]["efficiency"])


def load_json(path):
    with Path(path).open("r", encoding="utf-8") as file:
        return json.load(file)


def save_json(path, data):
    with Path(path).open("w", encoding="utf-8") as file:
        json.dump(data, file, indent=4)


def save_best_agent_csv(path, report):
    best_agent = report["best_agent"]
    best_agent_report = report[best_agent]

    with Path(path).open("w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerow(["agent_id", "packages_delivered", "total_distance", "efficiency"])
        writer.writerow(
            [
                best_agent,
                best_agent_report["packages_delivered"],
                best_agent_report["total_distance"],
                best_agent_report["efficiency"],
            ]
        )


def format_point(point):
    return f"({point[0]}, {point[1]})"


def save_ascii_routes(path, routes):
    lines = ["FastBox ASCII Route Visualization", ""]

    for route in routes:
        lines.append(
            f'{route["package_id"]}: '
            f'{route["agent_id"]} {format_point(route["agent_location"])} -> '
            f'{route["warehouse_id"]} {format_point(route["warehouse_location"])} -> '
            f'Destination {format_point(route["destination"])} '
            f'[distance: {round(route["distance"], 2)}]'
        )

    with Path(path).open("w", encoding="utf-8") as file:
        file.write("\n".join(lines))


def main():
    parser = argparse.ArgumentParser(description="FastBox delivery system simulator")
    parser.add_argument("input_file", help="Path to input JSON file")
    parser.add_argument(
        "-o",
        "--output",
        default="report.json",
        help="Path to save report JSON file",
    )
    parser.add_argument(
        "--csv",
        default="best_agent.csv",
        help="Path to save best agent CSV file",
    )
    parser.add_argument(
        "--routes",
        default="routes_ascii.txt",
        help="Path to save ASCII route visualization",
    )
    args = parser.parse_args()

    data = load_json(args.input_file)
    report, routes = build_report(data)
    save_json(args.output, report)
    save_best_agent_csv(args.csv, report)
    save_ascii_routes(args.routes, routes)
    print(f"Report saved to {args.output}")
    print(f"Best agent CSV saved to {args.csv}")
    print(f"ASCII routes saved to {args.routes}")


if __name__ == "__main__":
    main()