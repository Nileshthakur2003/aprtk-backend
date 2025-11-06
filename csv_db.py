import pandas as pd
import sqlite3
from tqdm import tqdm

# --- CONFIG ---
CSV_FILE = 'products.csv'         # Replace with your actual CSV filename
DB_FILE = 'finaldb.db'             # SQLite DB file
TABLE_NAME = 'products'            # Target table name
CHUNK_SIZE = 1000                  # Rows per chunk

# --- STEP 1: Count total rows ---
total_rows = sum(1 for _ in open(CSV_FILE, encoding="utf-8")) - 1  # exclude header

# --- STEP 2: Connect to SQLite ---
conn = sqlite3.connect(DB_FILE)

# --- STEP 3: Read and insert in chunks with progress ---
with tqdm(total=total_rows, desc="Importing rows", unit="rows") as pbar:
    for chunk in pd.read_csv(CSV_FILE, chunksize=CHUNK_SIZE):
        chunk.to_sql(TABLE_NAME, conn, if_exists='append', index=False)
        pbar.update(len(chunk))

# --- STEP 4: Close connection ---
conn.close()
print(f"\n✅ Imported {total_rows} rows into '{TABLE_NAME}' table in {DB_FILE}")