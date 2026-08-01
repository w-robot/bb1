# bb1

Battle Bots 1 — an FLL robot running [Pybricks](https://pybricks.com/) on a SPIKE Prime / Robot Inventor hub.

## Setup

Install dependencies with [uv](https://docs.astral.sh/uv/):

```bash
uv sync
```

The hub must already be flashed with Pybricks firmware — see the [Pybricks Code web installer](https://code.pybricks.com/) for one-time firmware setup.

## Run

Deploy and run the program on the hub over Bluetooth:

```bash
uv run pybricksdev run ble src/bb1/main.py --name <your-hub-name>
```

Replace `<your-hub-name>` with your hub's Bluetooth name (or use `--address <mac-address>` instead).
