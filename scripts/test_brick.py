import pyarrow.parquet as pq
import os
import sys

def test_brick():
    brick_path = "brick/data.parquet"
    if not os.path.exists(brick_path):
        print(f"Error: {brick_path} does not exist")
        sys.exit(1)
    
    try:
        table = pq.read_table(brick_path)
        print(f"Successfully read parquet file. Rows: {table.num_rows}, Columns: {table.num_columns}")
        if table.num_rows == 0:
             print("Error: Table is empty")
             sys.exit(1)
    except Exception as e:
        print(f"Error reading parquet: {e}")
        sys.exit(1)

if __name__ == "__main__":
    test_brick()
