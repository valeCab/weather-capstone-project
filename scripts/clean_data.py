import pandas as pd
import numpy as np

def clean_weather_data(input_path, output_path):
    # 1. Raw Data
    df_raw = pd.read_csv(input_path)
    print(f"Initial raw rows: {len(df_raw)}")

    df = df_raw.copy()

    # 2. Deduplication
    df = df.drop_duplicates(subset=["city", "source_url"])
    print(f"Rows after deduplication: {len(df)}")

    # 3. Missing Values
    df = df.dropna(subset=["city", "temperature_raw"])

    # 4. Transformations & Cleaning
    # Clean text columns
    df["city"] = df["city"].astype(str).str.strip().str.title()
    df["condition"] = df["condition"].astype(str).str.strip().str.lower()

    # Extract numerical temperature (e.g., convert "22°C" or "72 F" to float)
    df["temperature_numeric"] = (
        df["temperature_raw"]
        .astype(str)
        .str.extract(r"(-?\d+\.?\d*)")[0]
        .astype(float)
    )

    # Filtering out bad parsing artifacts
    df = df.dropna(subset=["temperature_numeric"])
    
    # 5. Show Transformation Summary (Before vs After)
    print("\n--- Cleaning Summary ---")
    print(f"Raw shape:  {df_raw.shape}")
    print(f"Clean shape: {df.shape}")
    print("\nMissing values in clean data:")
    print(df.isnull().sum())
    
    # 6. Save Clean Data
    df.to_csv(output_path, index=False)
    print(f"\nCleaned dataset successfully saved to: {output_path}")

if __name__ == "__main__":
    clean_weather_data("data/raw_weather_data.csv", "data/cleaned_weather_data.csv")