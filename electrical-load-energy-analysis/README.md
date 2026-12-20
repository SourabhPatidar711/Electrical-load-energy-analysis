# Electrical Load & Energy Consumption Analysis

A beginner-friendly Python project that estimates electrical energy consumption and monthly electricity cost from appliance ratings, quantity, and daily operating hours.

This project demonstrates basic electrical load assessment, energy-unit calculations (kWh), and simple cost estimation—useful concepts for understanding residential and small-facility energy usage.

## Project Objectives

- Record appliances and their rated power in watts.
- Estimate daily energy consumption for each appliance.
- Calculate estimated monthly consumption in kilowatt-hours (kWh).
- Estimate monthly electricity cost using an editable tariff.
- Export a detailed report in CSV format that can be opened in Microsoft Excel or Google Sheets.

## Technology Used

- Python 3
- CSV (Python standard library)
- Microsoft Excel / Google Sheets (for viewing and further analysis)

No third-party Python packages are required.

## Project Structure

```text
electrical-load-energy-analysis/
├── data/
│   └── appliance_data.csv       # Sample appliance inputs
├── outputs/
│   └── energy_analysis.csv      # Generated report (after running)
├── src/
│   └── energy_calculator.py     # Energy calculation program
├── README.md
├── requirements.txt
└── .gitignore
```

## Calculation Method

For each appliance:

**Daily Energy (kWh)**

`(Rated Power (W) × Quantity × Hours Used per Day) / 1000`

**Monthly Energy (kWh)**

`Daily Energy (kWh) × 30`

**Estimated Monthly Cost**

`Monthly Energy (kWh) × Tariff per kWh`

The script currently uses an illustrative tariff of **₹7 per kWh** and a 30-day month. Update `TARIFF_PER_KWH` in `src/energy_calculator.py` to use a different assumed tariff.

## Input Data

The sample file `data/appliance_data.csv` contains:

| Field | Description |
|---|---|
| appliance | Appliance name |
| rated_power_watts | Rated power of one appliance in watts |
| quantity | Number of appliances |
| hours_per_day | Estimated daily operating hours |

The sample appliance ratings and usage hours are illustrative values, not measured readings or manufacturer-verified specifications. Replace them with actual appliance nameplate ratings and realistic usage estimates for a meaningful assessment.

## How to Run

### 1. Clone the repository

```bash
git clone https://github.com/YOUR-USERNAME/electrical-load-energy-analysis.git
cd electrical-load-energy-analysis
```

### 2. Run the program

```bash
python src/energy_calculator.py
```

### 3. View the generated report

After execution, the file `outputs/energy_analysis.csv` is created. Open it in Excel or Google Sheets to review appliance-wise daily energy, monthly energy, and estimated monthly cost.

## Sample Output

The program prints the estimated total daily consumption, monthly consumption, and monthly cost in the terminal. Exact values are calculated from the sample CSV data and the tariff configured in the script.

## Scope and Limitations

- This is an educational estimate based on entered rated power and operating hours.
- It does not measure actual electrical consumption.
- It does not perform detailed circuit design, cable sizing, protection coordination, power-factor correction, or electrical safety certification.
- Actual bills may differ due to tariff slabs, fixed charges, taxes, demand charges, and appliance duty cycles.

## Possible Future Improvements

- Add appliance-category summaries and charts.
- Read tariff values from a separate configuration file.
- Create an Excel dashboard with charts and filters.
- Compare estimated consumption across multiple months.
- Add actual meter readings for estimate-versus-actual comparison.

## Author

**Sourabh Patidar**

B.Tech – Electronics & Telecommunication

---

*Created as a learning project to practice basic electrical energy calculations and structured data analysis.*
