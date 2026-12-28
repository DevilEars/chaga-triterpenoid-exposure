"""Fetch ChEMBL activity records, with backoff and a recorded download."""

from __future__ import annotations

import json
import time
from datetime import UTC, datetime
from email.utils import parsedate_to_datetime
from pathlib import Path
from typing import Any

import requests

from research.manifest import record_download

BASE = "https://www.ebi.ac.uk/chembl/api/data"
RETRY_STATUS = (429, 502, 503, 504)


def retry_after_seconds(resp, attempt: int, pause: float, cap: float = 300.0) -> float:
    """Seconds to wait: the server's Retry-After when it sends one, else backoff.

    Retry-After may be a delay in seconds or an HTTP date; both are accepted.
    The value is capped so a hostile or mistaken header cannot stall a run.
    """
    header = resp.headers.get("Retry-After") if resp is not None else None
    if header:
        try:
            return min(float(header), cap)
        except ValueError:
            try:
                when = parsedate_to_datetime(header)
            except TypeError, ValueError:
                when = None
            if when is not None:
                if when.tzinfo is None:
                    when = when.replace(tzinfo=UTC)
                return min(max((when - datetime.now(UTC)).total_seconds(), 0.0), cap)
    return pause * (attempt + 1)


def _get(url: str, tries: int = 5, pause: float = 10.0, timeout: int = 180):
    """GET, honouring Retry-After and backing off on the statuses ChEMBL uses."""
    for attempt in range(tries):
        try:
            resp = requests.get(url, timeout=timeout)
            if resp.status_code in RETRY_STATUS and attempt < tries - 1:
                time.sleep(retry_after_seconds(resp, attempt, pause))
                continue
            resp.raise_for_status()
            return resp
        except requests.RequestException:
            if attempt == tries - 1:
                return None
            time.sleep(pause * (attempt + 1))
    return None


def fetch_activities(
    molecule_chembl_id: str,
    standard_types: tuple[str, ...],
    dest: Path,
    page_size: int = 200,
) -> list[dict[str, Any]] | None:
    """Page through every potency record for one molecule and record the download.

    Returns the records, or None when ChEMBL could not be reached.
    """
    types = ",".join(standard_types)
    activities: list[dict[str, Any]] = []
    offset = 0
    first_url = None
    while True:
        url = (
            f"{BASE}/activity.json?molecule_chembl_id={molecule_chembl_id}"
            f"&standard_type__in={types}&limit={page_size}&offset={offset}"
        )
        first_url = first_url or url
        resp = _get(url)
        if resp is None:
            return None
        payload = resp.json()
        batch = payload.get("activities", [])
        activities.extend(batch)
        total = payload.get("page_meta", {}).get("total_count", 0)
        offset += len(batch)
        if not batch or offset >= total:
            break
        time.sleep(1.5)

    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_text(json.dumps(activities, indent=1))
    record_download(first_url, dest)
    return activities
