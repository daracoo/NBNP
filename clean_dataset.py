import pandas as pd
import ast
import os
import numpy as np

INPUT_FILE = "Movies.csv"
OUTPUT_CSV = "cleaned_movies.csv"
OUTPUT_JSON = "cleaned_movies.json"

def parse_list(x):
    if pd.isna(x):
        return []
    try:
        return ast.literal_eval(x) if isinstance(x, str) and x.startswith("[") else []
    except:
        return []

def clean_text_for_csv(text):
    if pd.isna(text) or not isinstance(text, str):
        return text
    
    replacements = {
        '\x9d': '',
        '\x9c': '',
        '\x93': '"',
        '\x94': '"',
        '\x91': "'",
        '\x92': "'",
        '\x96': '-',
        '\x97': '--',
    }
    
    for old, new in replacements.items():
        text = text.replace(old, new)
    
    text = text.encode('ascii', 'ignore').decode('ascii')
    return text

def main():
    if not os.path.exists(INPUT_FILE):
        print(f"❌ Input file {INPUT_FILE} not found! Please add it to this folder.")
        return

    print("📂 Loading dataset...")
    df = pd.read_csv(INPUT_FILE, low_memory=False)

    print("🧹 Cleaning dataset...")

    df.drop_duplicates(subset=["id"], inplace=True)

    for col in ["revenue", "budget", "runtime", "vote_average", "vote_count"]:
        if col in df.columns:
            df[col] = df[col].fillna(0)

    if "release_date" in df.columns:
        df["release_date"] = pd.to_datetime(df["release_date"], errors="coerce")

    if "adult" in df.columns:
        df["adult"] = df["adult"].astype(str).str.lower().isin(["true", "1", "yes"])

    if "original_language" in df.columns:
        df["original_language"] = df["original_language"].str.lower().fillna("unknown")

    list_cols = [
        "production_companies", "production_countries", "spoken_languages",
        "keywords", "genres_list", "Cast_list", "all_combined_keywords"
    ]
    for col in list_cols:
        if col in df.columns:
            df[col] = df[col].apply(parse_list)

    print("💾 Saving cleaned dataset...")
    
    df.to_json(OUTPUT_JSON, orient="records", force_ascii=False)
    
    df_csv = df.copy()
    
    for col in list_cols:
        if col in df_csv.columns:
            df_csv[col] = df_csv[col].astype(str)
    
    if "release_year" in df_csv.columns:
        df_csv["release_year"] = pd.to_numeric(df_csv["release_year"], errors="coerce").fillna(0).astype('int64')
    
    text_columns = df_csv.select_dtypes(include=['object']).columns
    for col in text_columns:
        if col != 'release_date':
            df_csv[col] = df_csv[col].apply(clean_text_for_csv)
    
    df_csv.to_csv(OUTPUT_CSV, index=False, encoding='utf-8')

    print("✅ Done!")
    print(f"   PostgreSQL file: {OUTPUT_CSV}")
    print(f"   MongoDB file   : {OUTPUT_JSON}")
    print(f"   Final shape    : {df.shape}")
    
    if "release_year" in df_csv.columns:
        print(f"   Release year sample: {df_csv['release_year'].head().tolist()}")
        print(f"   Release year type: {df_csv['release_year'].dtype}")

if __name__ == "__main__":
    main()