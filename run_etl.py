import sys
from pathlib import Path

# Ensure the repository root is on sys.path when running as a script.
ROOT = Path(__file__).resolve().parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from pipeline.etl import merge_data
from storage.db import save_to_db

def main():
    print("🚀 Starting ETL Pipeline...")
    try:
        merged_df = merge_data()
        print(f"📊 Merged data preview:\n{merged_df.head(2)}")
        print("💾 Saving to database (sales_data.csv)...")
        save_to_db(merged_df, "sales_data")
        print("✅ ETL pipeline completed successfully and database updated!")
    except Exception as e:
        print(f"❌ ETL pipeline failed: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()
