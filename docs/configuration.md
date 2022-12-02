# LumenArchive configuration

The CLI can lean on `configs/default.toml` for sane defaults until I wire a CLI flag parser. Values are intentionally small so the journal stays lightweight.

| Key | Description |
| --- | --- |
| `data.path` | Location of the JSON archive. It defaults to `data/entries.json`. |
| `session.default_mood` | Mood value saved when the user does not provide one. |
| `session.prompt_seed` | Path to the helper script that prints inspiration prompts. |
| `session.review_limit` | How many entries the `review` command should consider once it is implemented. |
| `session.session_timeout_sec` | A reminder to wrap up after about half an hour; allows the CLI to disarm the session sooner rather than later. |
