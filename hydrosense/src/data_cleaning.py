import os
import pandas as pd
import numpy as np

# -----------------------------
# PROJECT ROOT
# -----------------------------
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

weather_path = os.path.join(BASE_DIR, "data", "raw", "weather_daily.csv")
soil_path = os.path.join(BASE_DIR, "data", "raw", "soil_sensor_data.csv")
crop_path = os.path.join(BASE_DIR, "data", "raw", "crop_zone_parameters.csv")

output_path = os.path.join(BASE_DIR, "data", "processed", "cleaned_irrigation_dataset.csv")

# -----------------------------
# CREATE OUTPUT FOLDER
# -----------------------------
os.makedirs(os.path.dirname(output_path), exist_ok=True)

# -----------------------------
# LOAD DATA
# -----------------------------
weather = pd.read_csv(weather_path)
soil = pd.read_csv(soil_path)
crop = pd.read_csv(crop_path)

# -----------------------------
# CLEAN WEATHER
# -----------------------------
weather = weather.drop_duplicates()

if "ts" in weather.columns:
    weather["ts"] = pd.to_datetime(weather["ts"])

num_cols = weather.select_dtypes(include=np.number).columns
weather[num_cols] = weather[num_cols].fillna(weather[num_cols].mean())

# -----------------------------
# CLEAN SOIL
# -----------------------------
soil = soil.drop_duplicates()
num_cols = soil.select_dtypes(include=np.number).columns
soil[num_cols] = soil[num_cols].fillna(soil[num_cols].median())

# -----------------------------
# CLEAN CROP
# -----------------------------
crop = crop.drop_duplicates()

# FIXED LINE (IMPORTANT)
crop = crop.ffill()

# -----------------------------
# MERGE DATASETS
# -----------------------------
df = weather.copy()

if "zone_id" in df.columns and "zone_id" in soil.columns:
    df = df.merge(soil, on="zone_id", how="left")

if "zone_id" in df.columns and "zone_id" in crop.columns:
    df = df.merge(crop, on="zone_id", how="left")

# -----------------------------
# FINAL CLEANING
# -----------------------------
df = df.dropna()

# -----------------------------
# SAVE OUTPUT
# -----------------------------
df.to_csv(output_path, index=False)

print("Dataset created successfully!")
print("Saved at:", output_path)
print("Shape:", df.shape)