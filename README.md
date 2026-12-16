# dsh-debug-loop

Generic debugging discipline: build the right feedback loop before changing anything, gate on a minimal repro, and suspect the architecture after three failed fixes.

Ships the `debug-loop` skill for [DeepSeek Harness](https://github.com/) as a DSH bundle: install once, the skill registers itself into your DSH session.

## Install

```
dsh plugin install dsh-debug-loop
```

## What is inside

- `skills/debug-loop/SKILL.md` — the operating procedure (Chinese, with trigger words)
- `index.js` — registers the skill via `ctx.skills.register()` at plugin load
- MIT licensed. No telemetry, no network calls.

## Author

ZZR-rui-997
