# Day 49 - COVID-19 Dashboard
# Concept: Capstone Project
# Goal: Bring together everything from Day43-48 - NumPy, pandas, matplotlib,
#       data analysis, trend plotting, and API/data fetching - into one project

# Requires: pip install requests pandas matplotlib

import requests
import pandas as pd
import matplotlib.pyplot as plt

# --- disease.sh is a free, public COVID-19 API - no API key needed ---
# (a real, live public API, similar in spirit to Day19's wttr.in)
BASE_URL = "https://disease.sh/v3/covid-19"


def fetch_global_summary():
    try:
        response = requests.get(f"{BASE_URL}/all", timeout=10)
        response.raise_for_status()
        return response.json()
    except requests.exceptions.RequestException as error:
        print(f"Could not fetch global data: {error}")
        return None


def fetch_country_data(country):
    try:
        response = requests.get(f"{BASE_URL}/countries/{country}", timeout=10)
        response.raise_for_status()
        return response.json()
    except requests.exceptions.RequestException as error:
        print(f"Could not fetch data for '{country}': {error}")
        return None


def fetch_historical_data(country, days=30):
    try:
        response = requests.get(f"{BASE_URL}/historical/{country}?lastdays={days}", timeout=10)
        response.raise_for_status()
        return response.json()
    except requests.exceptions.RequestException as error:
        print(f"Could not fetch historical data: {error}")
        return None


# ============================================================
# Step 1: Global summary
# ============================================================
global_data = fetch_global_summary()

if global_data:
    print("--- Global COVID-19 Summary ---")
    print(f"Total cases: {global_data['cases']:,}")
    print(f"Total deaths: {global_data['deaths']:,}")
    print(f"Total recovered: {global_data['recovered']:,}")
    print(f"Active cases: {global_data['active']:,}")
else:
    print("Global summary unavailable - check your internet connection.")


# ============================================================
# Step 2: Comparing multiple countries using pandas (Day44-style)
# ============================================================
countries_to_compare = ["USA", "India", "Brazil", "UK", "Germany"]
country_records = []

for country in countries_to_compare:
    data = fetch_country_data(country)
    if data:
        country_records.append({
            "Country": data["country"],
            "Cases": data["cases"],
            "Deaths": data["deaths"],
            "Recovered": data["recovered"],
            "Active": data["active"],
            "Population": data["population"],
        })

if country_records:
    df = pd.DataFrame(country_records)

    # --- Calculated column, like Day44 ---
    df["Cases_per_Million"] = (df["Cases"] / df["Population"]) * 1_000_000

    print("\n--- Country Comparison ---")
    print(df)

    # --- Sorting to find the worst-affected by this measure ---
    df_sorted = df.sort_values("Cases_per_Million", ascending=False)
    print("\n--- Sorted by Cases per Million ---")
    print(df_sorted[["Country", "Cases_per_Million"]])

    # --- Bar chart comparison (Day45/46-style) ---
    df_sorted.plot(x="Country", y="Cases", kind="bar", legend=False, color="crimson", title="Total Cases by Country")
    plt.ylabel("Total Cases")
    plt.xticks(rotation=0)
    plt.tight_layout()
    plt.savefig("cases_by_country.png")
    plt.show()
    plt.close()

    df_sorted.plot(x="Country", y="Cases_per_Million", kind="bar", legend=False, color="orange", title="Cases per Million by Country")
    plt.ylabel("Cases per Million")
    plt.xticks(rotation=0)
    plt.tight_layout()
    plt.savefig("cases_per_million.png")
    plt.show()
    plt.close()

    df.to_csv("country_comparison.csv", index=False)
    print("\nSaved country_comparison.csv")
else:
    print("\nNo country data could be fetched.")


# ============================================================
# Step 3: Historical trend for one country (Day47-style trend plotting)
# ============================================================
historical = fetch_historical_data("India", days=30)

if historical:
    timeline = historical["timeline"]

    # --- Converting the API's nested date->value dict into a DataFrame ---
    hist_df = pd.DataFrame({
        "Date": list(timeline["cases"].keys()),
        "Cases": list(timeline["cases"].values()),
        "Deaths": list(timeline["deaths"].values()),
    })

    # --- Converting the string dates into real datetime objects (Day20-style) ---
    hist_df["Date"] = pd.to_datetime(hist_df["Date"], format="%m/%d/%y")

    # --- Daily NEW cases, since the API gives a running TOTAL ---
    hist_df["New_Cases"] = hist_df["Cases"].diff()

    # --- Smoothing with a rolling average (Day47-style) ---
    hist_df["7_Day_Avg_New_Cases"] = hist_df["New_Cases"].rolling(window=7).mean()

    print("\n--- Historical trend sample (India, last 5 days) ---")
    print(hist_df.tail())

    plt.figure(figsize=(10, 5))
    plt.plot(hist_df["Date"], hist_df["New_Cases"], label="Daily New Cases", alpha=0.4)
    plt.plot(hist_df["Date"], hist_df["7_Day_Avg_New_Cases"], label="7-Day Average", color="red", linewidth=2)
    plt.title("India - Daily New COVID-19 Cases (Last 30 Days)")
    plt.xlabel("Date")
    plt.ylabel("New Cases")
    plt.xticks(rotation=45)
    plt.legend()
    plt.tight_layout()
    plt.savefig("india_trend.png")
    plt.show()
    plt.close()

    hist_df.to_csv("india_historical_data.csv", index=False)
    print("Saved india_historical_data.csv and india_trend.png")
else:
    print("\nHistorical data unavailable.")


# ============================================================
# Interactive part: look up any country
# ============================================================
print("\n--- Look up a country ---")
user_country = input("Enter a country name (e.g. Japan, France, Canada): ")
data = fetch_country_data(user_country)

if data:
    print(f"\n{data['country']} Summary:")
    print(f"Cases: {data['cases']:,}")
    print(f"Deaths: {data['deaths']:,}")
    print(f"Recovered: {data['recovered']:,}")
    print(f"Active: {data['active']:,}")
else:
    print(f"No data found for '{user_country}'. Check the spelling and try again.")