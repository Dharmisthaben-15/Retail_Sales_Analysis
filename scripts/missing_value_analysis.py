import pandas as pd
import glob
import os

RAW_DIR = os.path.join("Dataset", "Raw")
OUT_DIR = os.path.join("Dataset", "Cleaned")
REPORT_PATH = os.path.join(OUT_DIR, "missing_value_report.csv")

os.makedirs(OUT_DIR, exist_ok=True)

csv_paths = sorted(glob.glob(os.path.join(RAW_DIR, "*.csv")))
if not csv_paths:
    print(f"No CSV files found in {RAW_DIR}")
    raise SystemExit(1)

rows = []
for path in csv_paths:
    fname = os.path.basename(path)
    try:
        df = pd.read_csv(path)
    except Exception as e:
        print(f"Failed to read {fname}: {e}")
        continue

    total_rows = len(df)
    for col in df.columns:
        missing = df[col].isna().sum()
        pct = 100 * missing / total_rows if total_rows else 0
        dtype = str(df[col].dtype)
        unique = df[col].nunique(dropna=True)
        rows.append({
            "file": fname,
            "column": col,
            "dtype": dtype,
            "total_rows": total_rows,
            "missing_count": int(missing),
            "missing_pct": round(pct, 3),
            "unique_count": int(unique),
        })

report_df = pd.DataFrame(rows)
report_df = report_df.sort_values(["file", "missing_pct"], ascending=[True, False])
report_df.to_csv(REPORT_PATH, index=False)

# Print brief summary
summary = report_df.groupby("file").agg({
    "missing_count": "sum",
    "total_rows": "max",
}).reset_index()
summary["overall_missing_pct"] = 100 * summary["missing_count"] / summary["total_rows"]
print(f"Processed {len(summary)} file(s):")
for _, r in summary.iterrows():
    print(f" - {r['file']}: {r['missing_count']} missing ({r['overall_missing_pct']:.3f}% of rows)")

print(f"Detailed report written to {REPORT_PATH}")
