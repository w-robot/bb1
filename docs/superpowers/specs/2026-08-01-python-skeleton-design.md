# bb1 Python Skeleton — Design

## Purpose

`bb1` ("Battle Bots 1") is an FLL robot built on a SPIKE Prime / Robot Inventor
hub. This project needs a minimal Python skeleton for writing the on-hub
Pybricks program and deploying it via `pybricksdev` over BLE during
development.

## Target environment

- Hub: SPIKE Prime / Robot Inventor hub (Pybricks firmware, pre-flashed
  separately via the Pybricks Code web installer — out of scope for this
  skeleton).
- Deployment: `pybricksdev run ble` — compiles and streams the program to the
  hub over Bluetooth each run. Hub BLE name/address is passed on the command
  line (`--name`/`--address`), not stored in a config file.
- PC-side dependency management: `uv`.

## Structure

```
bb1/
├── pyproject.toml         # uv-managed, hatchling build backend, package "bb1"
├── .gitignore
├── src/
│   └── bb1/
│       ├── __init__.py    # empty — package is never imported, only shipped to hub
│       └── main.py        # on-hub program (Pybricks MicroPython)
├── tests/
│   └── .gitkeep           # placeholder — no testable pure-Python logic yet
├── docs/
│   └── .gitkeep           # placeholder for future season/mission notes
├── README.md
└── LICENSE                # existing, untouched
```

Canonical `src`-layout is used even though `bb1` is never `pip install`-ed or
imported by anything on the PC side (the program is shipped wholesale to the
hub as MicroPython source via `pybricksdev`). It's used for consistency with
standard Python project conventions and to leave room for the package to
grow (additional modules under `src/bb1/`) without restructuring later.

## Components

### `pyproject.toml`

- `[build-system]`: `hatchling`.
- `[project]`: `name = "bb1"`, `requires-python = ">=3.11"`,
  `dependencies = ["pybricksdev"]`.
- No dev/test dependencies — `tests/` is a placeholder for now (see Testing
  below).

### `src/bb1/__init__.py`

Empty. Exists to satisfy the package convention; nothing imports `bb1` as a
library.

### `src/bb1/main.py`

The on-hub program. Contains:

- Imports from `pybricks.hubs.PrimeHub`, `pybricks.pupdevices.Motor`,
  `pybricks.parameters` (`Port`, `Direction`, `Stop`), and
  `pybricks.robotics.DriveBase`.
- A `Robot` class wrapping the hub and a placeholder `DriveBase` built from
  two `Motor`s on ports `A`/`B` (stand-in ports — swap for the real
  drivetrain ports once the robot is built).
- Startup behavior: wait for the hub's center button press, then set the hub
  light to green as a "ready" indicator.
- One `run()` method with a `# TODO` marking where mission code goes.

### `tests/`

Empty except for `.gitkeep`. Pybricks hub code imports the `pybricks`
MicroPython API, which doesn't exist off-hub, so `main.py` itself can't be
unit-tested without a mocking layer. The directory exists so that if
testable pure-Python logic (e.g. path-planning math) gets extracted later,
there's already a place for its tests.

### `docs/`

Empty except for `.gitkeep`, reserved for future season/mission notes. (This
design doc itself lives under `docs/superpowers/specs/`, which is a
process/tooling convention distinct from the season notes this directory is
reserved for.)

### `README.md`

Updated from the current 2-line stub to include:

- What the project is.
- Setup: `uv sync`.
- Run: `uv run pybricksdev run ble src/bb1/main.py --name <your-hub-name>`.
- Note that hub firmware must already be flashed with Pybricks (one-time
  setup, out of scope here).

## Out of scope

- Sensor/mission modules beyond the single placeholder `run()` method.
- CI configuration.
- Editor type-stubs for the `pybricks` on-hub API (skipped to keep the
  skeleton minimal; can be added later as a dev dependency if desired).
- Firmware flashing instructions beyond a pointer to the Pybricks Code web
  installer.
