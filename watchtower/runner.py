from __future__ import annotations

import time

from watchtower.checker import CheckResult, Site, check_site
from watchtower.notifier import send_discord_alert
from watchtower.storage import load_state, save_state


def run_once(sites: list[Site], webhook_url: str | None) -> None:
    state = load_state()

    for site in sites:
        result = check_site(site)
        previous_status = state.get(site.name)

        if _should_record_transition(previous_status, result):
            send_discord_alert(result, webhook_url=webhook_url)

        state[site.name] = result.status

    save_state(state)

def run_forever(interval: int, sites: list[Site], webhook_url: str | None) -> None:
    while True:
        run_once(sites=sites, webhook_url=webhook_url)
        time.sleep(interval)


def _should_record_transition(previous_status: str | None,result: CheckResult) -> bool:
    if previous_status is None:
        return result.status != "online"
    return previous_status != result.status
