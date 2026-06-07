import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

import pandas as pd
from storage.db import read_from_db

def check_pipeline_accuracy():
    print("\n====== 📊 PIPELINE ACCURACY REPORT ======\n")

    df = read_from_db("sales_data")

    # Total rows
    total_rows = len(df)
    print(f"✅ Total Rows Loaded: {total_rows}")

    # Missing values
    missing = df.isnull().sum()
    missing_pct = (missing / total_rows * 100).round(2)
    print(f"\n🔍 Missing Values Per Column:")
    print(missing_pct[missing_pct > 0])

    # Completeness score
    complete_rows = df.dropna().shape[0]
    completeness = round((complete_rows / total_rows) * 100, 2) if total_rows > 0 else 0.0
    print(f"\n📌 Data Completeness: {completeness}%")

    # Duplicate check
    duplicates = df.duplicated().sum()
    duplicate_pct = round((duplicates / total_rows) * 100, 2) if total_rows > 0 else 0.0
    print(f"📌 Duplicate Rows: {duplicates} ({duplicate_pct}%)")

    # Revenue validity
    negative_revenue = df[df['revenue'] < 0].shape[0]
    print(f"📌 Negative Revenue Rows: {negative_revenue}")

    # Overall pipeline score
    pipeline_score = completeness - duplicate_pct
    print(f"\n🏆 Pipeline Accuracy Score: {pipeline_score}%")

    if pipeline_score >= 90:
        print("✅ EXCELLENT - Pipeline is production ready!")
    elif pipeline_score >= 75:
        print("⚠️ GOOD - Minor issues to fix")
    else:
        print("❌ POOR - Pipeline needs improvement")

if __name__ == "__main__":
    check_pipeline_accuracy()