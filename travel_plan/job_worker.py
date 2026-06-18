import asyncio
import json
from pathlib import Path
from datetime import datetime
from zoneinfo import ZoneInfo

from travel_plan.full_trip_workflow import run_full_trip_workflow_from_survey
from travel_plan.email_sender import send_email_with_attachment

report_dir = 'outputs/reports'

PENDING_DIR = Path("jobs/pending")
COMPLETED_DIR = Path("jobs/completed")
FAILED_DIR = Path("jobs/failed")
REPORTS_DIR = Path(report_dir)

for folder in [PENDING_DIR, COMPLETED_DIR, FAILED_DIR, REPORTS_DIR]:
    folder.mkdir(parents=True, exist_ok=True)


def now_et() -> str:
    return datetime.now(
        ZoneInfo("America/New_York")
    ).isoformat()


def safe_filename(text: str) -> str:
    return (
        text.strip()
        .lower()
        .replace(" ", "_")
        .replace("/", "_")
    )


async def process_job(job_file: Path) -> None:
    with open(job_file, "r", encoding="utf-8") as f:
        job = json.load(f)

    job_id = job["job_id"]

    destination = job["survey_data"]["destination"]
    safe_destination = safe_filename(destination)

    try:
        job["status"] = "running"
        job["status_updated_at"] = now_et()

        with open(job_file, "w", encoding="utf-8") as f:
            json.dump(job, f, indent=2, ensure_ascii=False)
        
        
        report_file = f"{report_dir}/{job_id}_{safe_destination}_travel_product.html"
        result = await run_full_trip_workflow_from_survey(
            job["survey_data"],
            output_file=report_file
        )
        send_email_with_attachment(
            to_email=job["email"],
            subject=(
                f"{destination} Travel Brief"
            ),
            body=f"""
            <h2>Your travel report is ready.</h2>

            <p>
            Destination:
            {destination}
            </p>

            <p>
            Reference ID:
            {job_id}
            </p>

            <p>
            The HTML report is attached.
            </p>
            """,
            attachment_path=report_file,
        )

        job["status"] = "completed"
        job["status_updated_at"] = now_et()
        job["completed_at"] = now_et()
        job["report_file"] = report_file
        job['email_status'] = 'sent'
        job['email_sent_at'] = now_et()

        completed_file = COMPLETED_DIR / f"{job_id}.json"

        with open(completed_file, "w", encoding="utf-8") as f:
            json.dump(job, f, indent=2, ensure_ascii=False)

        job_file.unlink()

        print(f"Completed job: {job_id}")

    except Exception as e:
        job["status"] = "failed"
        job["status_updated_at"] = now_et()
        job["failed_at"] = now_et()
        job["error"] = str(e)

        failed_file = FAILED_DIR / f"{job_id}.json"

        with open(failed_file, "w", encoding="utf-8") as f:
            json.dump(job, f, indent=2, ensure_ascii=False)

        job_file.unlink()

        print(f"Failed job: {job_id}")
        print(e)


async def main():
    job_files = sorted(
        PENDING_DIR.glob("*.json")
    )

    if not job_files:
        print("No pending jobs.")
        return

    for job_file in job_files:
        await process_job(job_file)


if __name__ == "__main__":
    asyncio.run(main())