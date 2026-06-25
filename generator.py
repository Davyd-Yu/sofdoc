import csv
import random


def generate_csv(filename="insurance_data.csv", rows=1050):
    countries = ["Somalia", "Afghanistan", "Syria", "Yemen", "Mali"]
    health_statuses = ["Excellent", "Good", "Fair", "Poor"]

    with open(filename, mode='w', newline='', encoding='utf-8') as file:
        writer = csv.writer(file)
        writer.writerow(["client_name", "age", "country", "health_status", "base_price"])
        for i in range(rows):
            writer.writerow([f"Client_{i}", random.randint(18, 75), random.choice(countries),
                             random.choice(health_statuses), round(random.uniform(500.0, 2500.0), 2)])
    print(f"File '{filename}' generated with {rows} rows.")


if __name__ == "__main__":
    generate_csv()