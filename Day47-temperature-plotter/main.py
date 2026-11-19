# Day 47 - Temperature Plotter
# Concept: Plotting Trends
# Goal: Practice plotting time-series data and spotting trends - rolling
#       averages, min/max highlighting, and comparing multiple trends

# Requires: pip install pandas matplotlib numpy
import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

# --- Generating 60 days of somewhat realistic, noisy temperature data ---
np.random.seed(42)   # makes the "random" data reproducible every time you run this
days = pd.date_range(start="2026-01-01", periods=60, freq="D")

# a gentle upward trend + daily random noise, to simulate real weather data
trend = np.linspace(20, 30, 60)
noise = np.random.normal(0, 2, 60)
temperatures = trend + noise

df = pd.DataFrame({"Date": days, "Temperature": temperatures})
print("--- Sample of the data ---")
print(df.head())

# ============================================================
# Step 1: A basic trend line
# ============================================================
plt.figure(figsize=(10, 5))
plt.plot(df["Date"], df["Temperature"], label="Daily Temperature", alpha=0.6)
plt.title("Daily Temperature Trend")
plt.xlabel("Date")
plt.ylabel("Temperature (°C)")
plt.xticks(rotation=45)
plt.legend()
plt.tight_layout()
plt.savefig("basic_trend.png")
plt.show()
plt.close()

# ============================================================
# Step 2: Smoothing the noise with a ROLLING AVERAGE
# ============================================================
# Raw daily data is noisy - a rolling average smooths it out so the
# underlying TREND becomes clearer. This is a very common real technique.
df["7_Day_Average"] = df["Temperature"].rolling(window=7).mean()

plt.figure(figsize=(10, 5))
plt.plot(df["Date"], df["Temperature"], label="Daily Temperature", alpha=0.4)
plt.plot(df["Date"], df["7_Day_Average"], label="7-Day Rolling Average", color="red", linewidth=2)
plt.title("Temperature Trend with Rolling Average")
plt.xlabel("Date")
plt.ylabel("Temperature (°C)")
plt.xticks(rotation=45)
plt.legend()
plt.tight_layout()
plt.savefig("rolling_average.png")
plt.show()
plt.close()

# ============================================================
# Step 3: Highlighting the min and max points on the chart
# ============================================================
max_temp_row = df.loc[df["Temperature"].idxmax()]   # the FULL row where the max occurs
min_temp_row = df.loc[df["Temperature"].idxmin()]

print(f"\nHighest temperature: {max_temp_row['Temperature']:.1f}°C on {max_temp_row['Date'].date()}")
print(f"Lowest temperature: {min_temp_row['Temperature']:.1f}°C on {min_temp_row['Date'].date()}")

plt.figure(figsize=(10, 5))
plt.plot(df["Date"], df["Temperature"], label="Daily Temperature")

# scatter() draws just a single highlighted point on top of the line
plt.scatter(max_temp_row["Date"], max_temp_row["Temperature"], color="red", s=100, zorder=5, label="Max")
plt.scatter(min_temp_row["Date"], min_temp_row["Temperature"], color="blue", s=100, zorder=5, label="Min")

plt.title("Temperature Trend with Min/Max Highlighted")
plt.xlabel("Date")
plt.ylabel("Temperature (°C)")
plt.xticks(rotation=45)
plt.legend()
plt.tight_layout()
plt.savefig("min_max_highlighted.png")
plt.show()
plt.close()

# ============================================================
# Step 4: Comparing trends across TWO cities
# ============================================================
city_a_temps = temperatures
city_b_temps = trend + np.random.normal(-3, 2, 60)   # a cooler city, similar trend

plt.figure(figsize=(10, 5))
plt.plot(df["Date"], city_a_temps, label="City A")
plt.plot(df["Date"], city_b_temps, label="City B")
plt.title("Temperature Trend Comparison")
plt.xlabel("Date")
plt.ylabel("Temperature (°C)")
plt.xticks(rotation=45)
plt.legend()
plt.tight_layout()
plt.savefig("city_comparison.png")
plt.show()
plt.close()

# ============================================================
# Step 5: Filling the area between two trend lines
# ============================================================
plt.figure(figsize=(10, 5))
plt.plot(df["Date"], city_a_temps, label="City A")
plt.plot(df["Date"], city_b_temps, label="City B")
plt.fill_between(df["Date"], city_a_temps, city_b_temps, alpha=0.2, color="gray")
plt.title("Temperature Difference Between Cities")
plt.xlabel("Date")
plt.ylabel("Temperature (°C)")
plt.xticks(rotation=45)
plt.legend()
plt.tight_layout()
plt.savefig("filled_comparison.png")
plt.show()
plt.close()

# ============================================================
# Step 6: Detecting a simple trend direction using linear regression
# ============================================================
# np.polyfit fits a straight line (degree=1) through the data points,
# giving us the slope - a positive slope means "warming trend"
x_numeric = np.arange(len(df))   # convert dates to plain numbers for the math
slope, intercept = np.polyfit(x_numeric, df["Temperature"], deg=1)

print(f"\nTrend slope: {slope:.4f}°C per day")
if slope > 0:
    print("Overall trend: warming")
elif slope < 0:
    print("Overall trend: cooling")
else:
    print("Overall trend: stable")

trend_line = slope * x_numeric + intercept

plt.figure(figsize=(10, 5))
plt.plot(df["Date"], df["Temperature"], label="Daily Temperature", alpha=0.4)
plt.plot(df["Date"], trend_line, label="Trend Line", color="green", linewidth=2)
plt.title("Temperature with Fitted Trend Line")
plt.xlabel("Date")
plt.ylabel("Temperature (°C)")
plt.xticks(rotation=45)
plt.legend()
plt.tight_layout()
plt.savefig("trend_line.png")
plt.show()
plt.close()

print("\nAll trend charts saved as .png files in this folder.")