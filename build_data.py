# -*- coding: utf-8 -*-
"""Regenerate data.js from 源数据/mydata.xlsx (or the root mydata.xlsx)."""
from pathlib import Path
import json
from datetime import datetime

import pandas as pd

BASE = Path(__file__).resolve().parent
CANDIDATES = [BASE / "源数据" / "mydata.xlsx", BASE / "mydata.xlsx"]
SOURCE = next((path for path in CANDIDATES if path.exists()), CANDIDATES[-1])
OUTPUT = BASE / "data.js"

df = pd.read_excel(SOURCE)
# to_json converts NaN to null, which is exactly what the site should show.
records = json.loads(df.to_json(orient="records", force_ascii=False, double_precision=15))

meta = {
    "source": "mydata.xlsx",
    "generated_at": datetime.now().isoformat(timespec="seconds"),
    "rows": int(len(df)),
    "cities": int(df["city"].nunique()),
    "year_min": int(df["year"].min()),
    "year_max": int(df["year"].max()),
    "columns": list(df.columns),
    "null_cells": int(df.isna().sum().sum()),
}
payload = {"meta": meta, "rows": records}
OUTPUT.write_text(
    "window.MYDATA = " + json.dumps(payload, ensure_ascii=False, allow_nan=False) + ";\n",
    encoding="utf-8",
)
print(f"wrote {OUTPUT} rows={len(records)} cols={len(df.columns)} null_cells={meta['null_cells']}")
