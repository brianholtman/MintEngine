# LumenArchive CLI usage

## Overview
LumenArchive runs from the shell and keeps a handwritten log of micro-project work. The CLI stays intentionally minimal while the storage layer records every entry as JSON.

## Commands
- `entry`: log a session with `--title`, `--content`, `--tags`, and `--mood`. Tags are split by commas.
- `review`: placeholder that will eventually glance over recent entries in memory or via export.
- `export`: future command to push the journal into markdown or plain text for quick sharing.

## Data layout
- Entries land in `data/entries.json`. That folder is ignored by Git to keep the journal private.
- Each entry captures title, mood, created timestamp, and optional tags.
- Storage writes the archive with indentation to keep diffs readable when I open it manually.

## Next steps
1. Wire `review` to paginate and highlight streaks.
2. Let `export` translate into a short HTML snippet for a personal dashboard.
3. Add tests around serialization and parser edge cases so the CLI feels reliable.
