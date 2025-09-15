from typing import List, Dict, Any
from pathlib import Path
import pandas as pd


def write_csv(rows: List[Dict[str, Any]], out_path: str) -> str:
    Path(out_path).parent.mkdir(parents=True, exist_ok=True)
    pd.DataFrame(rows).to_csv(out_path, index=False)
    return out_path


def write_xlsx(rows: List[Dict[str, Any]], out_path: str) -> str:
    Path(out_path).parent.mkdir(parents=True, exist_ok=True)
    with pd.ExcelWriter(out_path, engine="openpyxl") as writer:
        pd.DataFrame(rows).to_excel(writer, index=False, sheet_name="data")
    return out_path
