from fastapi import FastAPI, Query
from fastapi.responses import StreamingResponse
from io import StringIO, BytesIO
import pandas as pd
from dotenv import load_dotenv
load_dotenv()

from src.providers import get_provider, list_providers
from src.scheduler import maybe_start_scheduler

app = FastAPI(title="API→CSV/Excel Exporter", version="1.0.0")

maybe_start_scheduler()  # 启动定时任务（如果在 .env 开启）


@app.get("/health")
def health():
    return {"status": "ok", "providers": list_providers()}


@app.get("/download")
def download(provider: str = Query(..., description=f"one of: {', '.join(list_providers())}"),
             format: str = Query("csv", description="csv or xlsx")):
    p = get_provider(provider)
    rows = p.fetch()
    df = pd.DataFrame(rows)

    if format.lower() == "xlsx":
        buf = BytesIO()
        with pd.ExcelWriter(buf, engine="openpyxl") as writer:
            df.to_excel(writer, index=False, sheet_name="data")
        buf.seek(0)
        headers = {"Content-Disposition": f"attachment; filename={provider}.xlsx"}
        return StreamingResponse(buf, media_type="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
                                 headers=headers)

    buf = StringIO()
    df.to_csv(buf, index=False)
    buf.seek(0)
    headers = {"Content-Disposition": f"attachment; filename={provider}.csv"}
    return StreamingResponse(buf, media_type="text/csv", headers=headers)


@app.get("/")
def root():
    return {
        "message": "See /download?provider=open_meteo&format=csv",
        "providers": list_providers(),
    }
