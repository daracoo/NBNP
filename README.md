# Movie Dataset Cleaner

A Python script that cleans and preprocesses [movie dataset](https://www.kaggle.com/datasets/shubhamchandra235/imdb-and-tmdb-movie-metadata-big-dataset-1m) for use with both PostgreSQL and MongoDB databases. The script handles encoding issues, data type conversions, and produces optimized outputs for different database systems.

## Dataset

This script is designed to work with the [IMDB and TMDB Movie Metadata Dataset](https://www.kaggle.com/datasets/shubhamchandra235/imdb-and-tmdb-movie-metadata-big-dataset-1m) from Kaggle, which contains over 1 million movie records with comprehensive metadata.

## Features

- **Dual Database Support**: Generates separate files optimized for PostgreSQL (CSV) and MongoDB (JSON)
- **Data Type Optimization**: Proper handling of numeric, datetime, and boolean columns
- **Encoding Safety**: Removes problematic characters that cause CSV/PostgreSQL encoding issues
- **List Parsing**: Converts JSON-like string fields into proper arrays for MongoDB
- **Duplicate Removal**: Eliminates duplicate records based on ID
- **Missing Data Handling**: Intelligent filling of missing values

## Requirements

```bash
pip install pandas numpy
```

## Usage

1. **Prepare your dataset**:
   - Place your raw movie dataset (CSV format) in the same directory as the script
   - Rename it to `Movies.csv`

2. **Run the script**:
   ```bash
   python clean_dataset.py
   ```

3. **Output files**:
   - `cleaned_movies.csv` - Optimized for PostgreSQL import
   - `cleaned_movies.json` - Optimized for MongoDB import

## Data Transformations

### General Cleaning
- Removes duplicate entries based on `id` field
- Handles missing values appropriately for each data type
- Converts text encoding to ASCII-safe format

### Column-Specific Processing

| Column Type | Transformation |
|-------------|----------------|
| `revenue`, `budget`, `runtime`, `vote_average`, `vote_count` | Fill NaN with 0 |
| `release_date` | Convert to datetime format |
| `release_year` | Ensure integer format (removes .0 decimals) |
| `adult` | Convert to boolean |
| `original_language` | Normalize to lowercase, fill missing with "unknown" |
| List columns* | Parse JSON strings to arrays (MongoDB) / Keep as strings (PostgreSQL) |

*List columns include: `production_companies`, `production_countries`, `spoken_languages`, `keywords`, `genres_list`, `Cast_list`, `all_combined_keywords`

### Encoding Fixes

The script automatically removes or replaces problematic characters:
- Non-ASCII characters that cause import issues
- Smart quotes → Regular quotes
- Em-dashes → Regular dashes
- Control characters that break CSV parsing

## File Structure

```
your-project/
├── clean_dataset.py
├── Movies.csv              # Download from Kaggle (not included in repo)
├── cleaned_movies.csv      # Generated (ignored by git)
├── cleaned_movies.json     # Generated (ignored by git)
└── README.md
```

## Example Output

```
📂 Loading dataset...
🧹 Cleaning dataset...
💾 Saving cleaned dataset...
✅ Done!
   PostgreSQL file: cleaned_movies.csv
   MongoDB file   : cleaned_movies.json
   Final shape    : (45466, 23)
   Release year sample: [1995, 2003, 1995, 2004, 1999]
   Release year type: int64
```

## Database Integration

### PostgreSQL
Use the `cleaned_movies.csv` file for importing into PostgreSQL:
```sql
COPY movies FROM '/path/to/cleaned_movies.csv' WITH CSV HEADER;
```

### MongoDB
Import the `cleaned_movies.json` file into MongoDB:
```bash
mongoimport --db your_database --collection movies --file cleaned_movies.json --jsonArray
```

## Error Handling

The script includes robust error handling for:
- Missing input files
- Malformed JSON strings in list columns
- Date parsing errors
- Encoding issues

## Team

- **Darko Kuzmanoski 213153**
- **Marko Spirkoski 211058** 
- **Blagoja Ovezoski 211521**