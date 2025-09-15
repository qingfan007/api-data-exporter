import os
from datetime import datetime
from pathlib import Path
from typing import Optional

import pandas as pd
from apscheduler.schedulers.background import BackgroundScheduler
from apscheduler.triggers.cron import CronTrigger
from apscheduler.triggers.interval import IntervalTrigger

from .providers import get_provider

_scheduler: Optional[BackgroundScheduler] = None


def job_run():
    provider = os.getenv("DEFAULT_PROVIDER")
    out_dir = os.getenv("OUTPUT_DIR")
    if not provider:
        raise RuntimeError("DEFAULT_PROVIDER is not set in .env")
    if not out_dir:
        raise RuntimeError("OUTPUT_DIR is not set in .env")

    rows = get_provider(provider).fetch()
    Path(out_dir).mkdir(parents=True, exist_ok=True)

    ts = datetime.utcnow().strftime("%Y%m%d_%H%M%S")
    path = Path(out_dir) / f"{provider}_{ts}.csv"
    pd.DataFrame(rows).to_csv(path, index=False)
    print(f"[scheduler] Saved {path} rows={len(rows)}")


def _build_trigger():
    """
    Strict mode:
      - If SCHEDULE_CRON is set -> use CronTrigger (UTC)
      - elif SCHEDULE_INTERVAL_SECONDS is set -> use IntervalTrigger (UTC)
      - else -> raise RuntimeError (force explicit config)
    """
    cron = (os.getenv("SCHEDULE_CRON") or "").strip()
    interval = (os.getenv("SCHEDULE_INTERVAL_SECONDS") or "").strip()

    if cron:
        try:
            return CronTrigger.from_crontab(cron, timezone="UTC")
        except Exception as e:
            raise RuntimeError(f"Invalid SCHEDULE_CRON='{cron}'. Use crontab syntax. Error: {e}") from e

    if interval:
        try:
            seconds = int(interval)
            if seconds <= 0:
                raise ValueError("Interval must be > 0")
            return IntervalTrigger(seconds=seconds, timezone="UTC")
        except Exception as e:
            raise RuntimeError(
                f"Invalid SCHEDULE_INTERVAL_SECONDS='{interval}'. Must be integer seconds > 0. Error: {e}"
            ) from e

    raise RuntimeError("No schedule configured. Set SCHEDULE_CRON or SCHEDULE_INTERVAL_SECONDS in .env")


def maybe_start_scheduler():
    enabled = (os.getenv("SCHEDULE_ENABLED") or "false").lower() == "true"
    if not enabled:
        return

    global _scheduler
    if _scheduler is None:
        trigger = _build_trigger()  # will raise if misconfigured
        _scheduler = BackgroundScheduler(timezone="UTC")
        _scheduler.add_job(job_run, trigger)
        _scheduler.start()
        print("[scheduler] started (strict mode) with trigger:", trigger)
