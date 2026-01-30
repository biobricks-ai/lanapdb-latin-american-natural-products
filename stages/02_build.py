import pandas as pd
import pyarrow as pa
import pyarrow.parquet as parquet
import os
import re

def clean_column_name(col):
    col = str(col).strip()
    col = re.sub(r'[^a-zA-Z0-9_]', '_', col)
    col = col.lower()
    return col

def build_brick():
    input_path = "download/LaNaPDB_version_1.xlsx"
    output_path = "brick/data.parquet"
    
    os.makedirs("brick", exist_ok=True)
    
    print("Reading Excel file...")
    # engine='openpyxl' is required for xlsx
    df = pd.read_excel(input_path, engine='openpyxl')
    
    # Clean column names
    df.columns = [clean_column_name(c) for c in df.columns]
    
    print("Columns found:", df.columns.tolist())
    
    # Save to parquet
    print("Saving to parquet...")
    table = pa.Table.from_pandas(df)
    parquet.write_table(table, output_path)
    print(f"Saved {len(df)} records to {output_path}")

if __name__ == "__main__":
    build_brick()
