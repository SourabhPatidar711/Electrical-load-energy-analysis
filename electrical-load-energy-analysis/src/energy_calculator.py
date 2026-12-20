import csv
import os

INPUT_FILE = os.path.join("data", "appliance_data.csv")
OUTPUT_DIR = "outputs"
OUTPUT_FILE = os.path.join(OUTPUT_DIR, "energy_analysis.csv")

# Illustrative tariff. Change this value to match the applicable electricity bill.
TARIFF_PER_KWH = 7.0
DAYS_PER_MONTH = 30


def calculate_energy(power_watts, quantity, hours_per_day):
    """Return daily energy consumption in kWh."""
    return (power_watts * quantity * hours_per_day) / 1000


def main():
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    total_daily_kwh = 0.0

    with open(INPUT_FILE, newline="", encoding="utf-8") as source, \
            open(OUTPUT_FILE, "w", newline="", encoding="utf-8") as target:
        reader = csv.DictReader(source)
        fields = [
            "appliance", "rated_power_watts", "quantity", "hours_per_day",
            "daily_energy_kwh", "monthly_energy_kwh", "estimated_monthly_cost"
        ]
        writer = csv.DictWriter(target, fieldnames=fields)
        writer.writeheader()

        for row in reader:
            power = float(row["rated_power_watts"])
            quantity = int(row["quantity"])
            hours = float(row["hours_per_day"])

            daily = calculate_energy(power, quantity, hours)
            monthly = daily * DAYS_PER_MONTH
            cost = monthly * TARIFF_PER_KWH
            total_daily_kwh += daily

            writer.writerow({
                "appliance": row["appliance"],
                "rated_power_watts": power,
                "quantity": quantity,
                "hours_per_day": hours,
                "daily_energy_kwh": round(daily, 3),
                "monthly_energy_kwh": round(monthly, 3),
                "estimated_monthly_cost": round(cost, 2),
            })

    total_monthly_kwh = total_daily_kwh * DAYS_PER_MONTH
    print("Energy analysis completed.")
    print(f"Estimated daily consumption: {total_daily_kwh:.2f} kWh")
    print(f"Estimated monthly consumption: {total_monthly_kwh:.2f} kWh")
    print(f"Estimated monthly cost: Rs. {total_monthly_kwh * TARIFF_PER_KWH:.2f}")
    print(f"Detailed report saved to: {OUTPUT_FILE}")


if __name__ == "__main__":
    main()
