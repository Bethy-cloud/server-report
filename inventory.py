
import json
import csv


def load_servers():
    try:
        with open("servers.json", "r") as file:
            servers = json.load(file)
            return servers

    except FileNotFoundError:
        print("Error: servers.json was not found.")
        return []


def count_servers(servers):
    total = len(servers)
    running = 0
    stopped = 0

    for server in servers:
        if server["status"] == "running":
            running += 1
        elif server["status"] == "stopped":
            stopped += 1

    print(f"Servers: {total}")
    print(f"Running: {running}")
    print(f"Stopped: {stopped}")


def find_missing_owners(servers):
    missing_owners = []

    for server in servers:
        if "owner" not in server["tags"]:
            missing_owners.append(server["name"])

    print("Missing owner tag:", ", ".join(missing_owners))

    return missing_owners


servers = load_servers()

count_servers(servers)
find_missing_owners(servers)


def find_high_cpu(servers):
    high_cpu_servers = []

    for server in servers:
        if server["cpu"] >= 80:
            high_cpu_servers.append(server["name"])

    print("High CPU (80%+):", ", ".join(high_cpu_servers))

    return high_cpu_servers

servers = load_servers()

count_servers(servers)
find_missing_owners(servers)
find_high_cpu(servers)


def save_report(servers):
    with open("report.csv", "w", newline="") as file:
        fieldnames = ["name", "env", "status", "cpu"]

        writer = csv.DictWriter(file, fieldnames=fieldnames)

        writer.writeheader()

        for server in servers:
            writer.writerow({
                "name": server["name"],
                "env": server["env"],
                "status": server["status"],
                "cpu": server["cpu"]
            })

    print("Report saved to report.csv")

servers = load_servers()

count_servers(servers)
find_missing_owners(servers)

high_cpu_servers = [
    server for server in servers if server["cpu"] >= 80
]

find_high_cpu(servers)
save_report(high_cpu_servers)