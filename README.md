# WatchTower

WatchTower is a small HTTP endpoint monitor written in Python. It checks the URLs listed in `config/sites.yaml`, stores the latest status in `data/state.json`, and sends Discord alerts when a service goes down or comes back up.

An endpoint is treated as online only when it returns HTTP `200`. Timeouts, connection errors, and any other status code are treated as offline. Alerts are sent only when the status changes.

## Setup

Requirements:

- Python 3.12
- `pip`

Create a virtual environment and install the dependencies:

```bash
python -m venv .venv
pip install -r requirements.txt
```

Copy the environment file:

```bash
cp .env.example .env
```

On Windows, use:

```powershell
copy .env.example .env
```

Set your Discord webhook URL in `.env`:

```env
DISCORD_WEBHOOK_URL=https://discord.com/api/webhooks/...
```

## Configuration

Edit `config/sites.yaml`:

```yaml
interval: 60

sites:
  - name: Main API
    url: https://httpbin.org/status/200

  - name: Test Endpoint
    url: https://httpbin.org/status/500
```

`interval` is the number of seconds between checks.

## Run

With the virtual environment active:

```bash
python -m watchtower.main
```

Stop it with `Ctrl+C`.

## Docker

Create `.env`, set `DISCORD_WEBHOOK_URL`, then run:

```bash
docker compose up -d
```

To stop:

```bash
docker compose down
```

The `config` and `data` folders are mounted as volumes, so configuration changes and saved state stay outside the container.
