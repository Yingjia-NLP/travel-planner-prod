import json
import uuid

from pathlib import Path
from datetime import datetime
from zoneinfo import ZoneInfo


PENDING_DIR = Path("jobs/pending")

PENDING_DIR.mkdir(
    parents=True,
    exist_ok=True,
)


def create_job(
    email: str,
    survey_data: dict,
    generated_request: str,
) -> str:

    job_id = uuid.uuid4().hex[:12]

    payload = {
        "job_id": job_id,
        "status": "pending",
        "status_updated_at": datetime.now(
            ZoneInfo("America/New_York")
        ).isoformat(),

        "email": email,

        "created_at": datetime.now(
            ZoneInfo("America/New_York")
        ).isoformat(),

        "report_file": None,

        "survey_data": survey_data,
        "generated_request": generated_request,
    }

    with open(
        PENDING_DIR / f"{job_id}.json",
        "w",
        encoding="utf-8",
    ) as f:

        json.dump(
            payload,
            f,
            indent=2,
            ensure_ascii=False,
        )

    return job_id