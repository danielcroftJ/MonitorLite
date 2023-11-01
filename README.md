# HorizonScout

HorizonScout is a personal research aide that mixes small web3 data points with creative prompts so I can sketch ideas for experiments or side tools faster. It started as a solo effort to keep evenings productive by turning stray thoughts into structured tasks.

## Vision
- Treat short bursts of downtime as opportunities to prototype new angles on blockspace, tooling, and community rituals.
- Provide a quick generator that spits out combinations of on-chain signals, metaphors, and productivity nudges so follow-up sessions feel intentional.
- Keep the workflow anchored in lightweight Python so refactors stay manageable without full deployments.

## Core Features
1. Randomized prompt frames (theme, scale, edge case) with a mix of web2/web3 references.
2. CLI helpers for saving or reviewing recent sparks.
3. Supporting docs and helper scripts so the notebook feels like a living lab.

## Tech Stack
- Python 3.11+ (no heavy dependencies yet).
- Argparse-driven CLI for quick runs.
- Structured data files under `src/horizon_scout`.

## Getting Started
1. Clone the repo and create a virtualenv (I use `python -m venv .env`).
2. Install dependencies if any pop up later (currently none).
3. Run `python -m horizon_scout.cli` to see a fresh prompt.

## Example Output
```
Theme: off-chain rituals
Channel: private Discord + airdrop tracker
Intensity: laid-back weekend lab
TODO: stub out a monthly recap note and share it with just one buddy to stay accountable.
```

## Roadmap Highlights
- Build a simple parser that ingests CSVs from the block explorers I follow.
- Add a scheduler that emails me a weekly prompt digest.
- Keep a live changelog and small tests so the project feels like the solo builds I admire.

## Supporting Assets
- `docs/usage.md` walks through running the CLI and the weekly digest helper.
- `scripts/weekly_digest.py` can write a short markdown recap into `notes/weekly_digest.md` so the lab notebook stays in sync.
