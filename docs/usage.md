# HorizonScout Usage

## CLI
```bash
python -m horizon_scout.cli --count 2
```
- `--seed` makes the rolls repeatable when I document a streak.
- `--action` forces the TODO line so I can skip fresh ideas when I already have a task in mind.
- `--note` tacks on a short headline for copy/paste into a Notion page.

## Weekly Digest Helper
`python scripts/weekly_digest.py` writes a small markdown roundup in `notes/weekly_digest.md`. I usually append that file to the journal I keep in the `notes` folder.

## Next Steps
- Wire the CLI into a simple `make prompt` alias once the tooling settles.
- Add a tiny web dashboard later to visualize the random feeds that HorizonScout is picking up.
