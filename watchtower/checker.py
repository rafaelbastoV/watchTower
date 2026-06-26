from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime

import requests

@dataclass(frozen=True)
class Site:
    name: str
    url: str

@dataclass(frozen=True)
class CheckResult:
    site: Site
    status: str
    timestamp: str
    http_status: int | None = None
    error: str | None = None


def check_site(site: Site, timeout_seconds: int = 10) -> CheckResult:
    timestamp = datetime.now().isoformat(timespec="seconds")

    try:
        response = requests.get(site.url, timeout=timeout_seconds)
    except requests.RequestException as exc:
        return CheckResult(
            site=site,
            status="offline",
            timestamp=timestamp,
            error=str(exc),
        )

    status = "online" if response.status_code == 200 else "offline"
    error = None if status == "online" else f"HTTP {response.status_code}"

    return CheckResult(
        site=site,
        status=status,
        timestamp=timestamp,
        http_status=response.status_code,
        error=error,
    )
