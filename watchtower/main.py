from __future__ import annotations

import os
from pathlib import Path

from dotenv import load_dotenv
import yaml

from watchtower.checker import Site
from watchtower.runner import run_forever


CONFIG_PATH = Path("config/sites.yaml")


def main() -> None:
    load_dotenv()

    with CONFIG_PATH.open("r", encoding="utf-8") as file:
        config = yaml.safe_load(file)

    interval = config["interval"]
    sites = [Site(name=item["name"], url=item["url"]) for item in config["sites"]]

    try:
        run_forever(
            interval=interval,
            sites=sites,
            webhook_url=os.getenv("DISCORD_WEBHOOK_URL"),
        )
    except KeyboardInterrupt:
        pass

if __name__ == "__main__":
    main()