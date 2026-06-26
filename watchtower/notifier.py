from __future__ import annotations

import requests

from watchtower.checker import CheckResult


def send_discord_alert(result: CheckResult, webhook_url: str | None, timeout_seconds: int = 10) -> bool:
    webhook_url = webhook_url.strip() if webhook_url else None

    if not webhook_url:
        return False

    payload = {"content": _build_discord_message(result)}

    try:
        response = requests.post(
            webhook_url,
            json=payload,
            timeout=timeout_seconds,
        )
        response.raise_for_status()
    except requests.RequestException:
        return False

    return True


def _build_discord_message(result: CheckResult) -> str:
    if result.status == "offline":
        title = "🚨 SERVICE DOWN"
    else:
        title = "✅ SERVICE RECOVERED"

    return (
        f"{title}\n\n"
        f"Site: {result.site.name}\n"
        f"URL: {result.site.url}\n"
        f"Timestamp: {result.timestamp}"
    )
