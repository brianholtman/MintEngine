# LumenArchive

LumenArchive is a solo micro-journaling workspace that helps me catalog creative bursts and side projects without feeling like a full product effort.

The project is primarily CLI-driven so that I can capture my thoughts quickly, but it also keeps a lightweight specification for a possible small web peek later. Each entry is a mix of TODOs, insights, and snippets.

## Core ideas
- Capture session context with tags, mood, and session duration.
- Keep quick reflection prompts alongside the log so each entry becomes a short story.
- Versions stay local and portable, designed for exporting to markdown or a small dashboard.
- Lean on simple scripts rather than heavy frameworks so this stays a hobby effort and gives me room to tweak later.

## Next steps
1. Sketch the CLI layout (entry, review, export).
2. Define how entries are stored (JSON, TOML, markdown fragments).
3. Build a helper script to seed prompts and track streaks.
4. Keep documentation of assumptions as the project evolves.

## CLI status
- `bin/lumen` delegates to `src.cli.main` and keeps the interface portable.
- `entry` now persists into `data/entries.json` through `src.store.JournalStorage`.
- `review` prints the last few records by reading the same archive, while `export` stays on the to-do list.
- `scripts/review_runner.py` mimics the review loop when I need more visibility without wiring the CLI yet.

## Supporting notes
- `scripts/prompt_seeder.py` rotates five short reflection prompts that I can reuse for habit tracking.
- Defaults live in `configs/default.toml`, which stores data paths, moods, and session timeouts.
- For now documentation lives in `docs/`, covering usage, prompts, configuration, roadmaps, and sample entries.
