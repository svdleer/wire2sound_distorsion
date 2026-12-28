# wire2sound_distorsion

Offline demonstration of a two-wire floor-bell audio defect.

This repository contains only the showcase, derived audio examples, and neutralized analysis notes. It does not contain firmware binaries, device credentials, network addresses, serial numbers, or production captures.

## Run everything

Requirements: Python 3. No third-party Python packages are required.

```sh
python3 run_showcase.py
```

This command:

1. Runs all offline emulator scenarios.
2. Writes `reports/demo-trace.txt`.
3. Starts a local web server.
4. Opens the browser showcase.
5. Explains the observed flow and diagnosis in the terminal.

Open manually at:

```text
http://127.0.0.1:8765/
```

For terminal-only mode:

```sh
python3 run_showcase.py --no-browser
```

## What the showcase demonstrates

```text
floor-bell event
  -> ring_info lookup
  -> ring type / codec selection
  -> audio loader
  -> decoder setup
  -> playback scheduler
```

Scenarios include:

- missing metadata table;
- valid G.711 μ-law metadata;
- wrong codec type;
- wrong file directory;
- wrong file size;
- a synthetic three-second decoder transition.

## Main result

The bundled audio resource is identical in both tested firmware builds. The persistent `ring_info` table is missing. A missing or malformed row prevents ringtone registration and can cause the decoder type to fall back incorrectly during playback.

The repository contains a lab model and derived audio examples. It does not claim that the emulator replaces a hardware trace.
