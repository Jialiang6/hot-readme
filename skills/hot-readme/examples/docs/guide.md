# logslice guide

Supporting documentation for the example project in `examples/minimal-cli.md`.

## Windows

Install Node.js 20 or newer from the official Node.js installer, open PowerShell,
and run:

```powershell
npm install -g logslice
logslice report app.log --out report.md
```

## Rules

A grouping rule matches an error message and collects the surrounding lines. Pass a
JSON rule file with `--rules rules.json`:

```json
{
  "patterns": ["ECONNRESET", "ETIMEDOUT"],
  "context_before": 2,
  "context_after": 1,
  "gap_seconds": 30
}
```

Rules match substrings of the message after the log level. The first matching rule
owns the window.

## Redaction

Create `redact.json` with patterns to replace before writing a report:

```json
{
  "patterns": ["sk-[A-Za-z0-9]+", "Bearer [A-Za-z0-9._-]+"]
}
```

Preview the replacements without writing a file:

```bash
logslice redact --test app.log --redact redact.json
```

Redaction is best-effort and pattern-based. Check a report before sharing it.

## CLI reference

| Flag | Applies to | Purpose |
|---|---|---|
| `--out <path>` | `report` | Write the report to this path |
| `--format md\|json\|csv` | `report` | Choose the output format (default `md`) |
| `--since <timestamp>` | `report`, `redact` | Ignore events before this time |
| `--rules <path>` | `report` | Load a custom rule file |
| `--redact <path>` | `report`, `redact` | Load redaction patterns |

Exit codes: `0` success, `1` no matching errors found, `2` invalid input or flags.
