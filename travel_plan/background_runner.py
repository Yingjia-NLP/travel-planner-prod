from pathlib import Path
import asyncio
import threading

from travel_plan.job_worker import process_job


def start_job_in_background(
    job_id: str,
) -> None:

    job_file = (
        Path(f"jobs/pending/{job_id}.json")
    )

    if not job_file.exists():
        raise FileNotFoundError(
            f"Pending job file not found: {job_file}"
        )

    thread = threading.Thread(
        target=_run_job_thread,
        args=(job_file,),
        daemon=True,
    )

    thread.start()


def _run_job_thread(
    job_file: Path,
) -> None:

    asyncio.run(
        process_job(job_file)
    )