<!-- Illustrative README for the Lite Path. The project is fictional; docs/*.md and
     CONTRIBUTING.md are files that would exist in its repository. -->

# logslice

Turn a noisy log file into a small, shareable error report without uploading it
anywhere.

```bash
npm install -g logslice
logslice report app.log --out report.md
```

Requires Node.js 20 or newer.

## Quick start

1. Install the CLI:

   ```bash
   npm install -g logslice
   ```

2. Build a report from a log file:

   ```bash
   logslice report app.log --out report.md
   ```

3. Expect output like:

   ```text
   Scanned 18,204 lines
   Found 23 error windows
   Wrote report.md (14 KB)
   ```

   Open `report.md`, or run `logslice rules` to see how errors are grouped.

## See it work

Given a log containing a repeated connection error:

```text
2026-03-04T10:12:01Z INFO  request 8f2a started
2026-03-04T10:12:03Z ERROR request 8f2a failed: ECONNRESET upstream=payments
2026-03-04T10:12:04Z INFO  request 8f2a retrying
```

`logslice report app.log --format json` emits one row per error window:

```json
{"first_seen":"2026-03-04T10:12:03Z","count":7,"message":"failed: ECONNRESET upstream=payments","first_request":"8f2a"}
```

## How it works

- Reads the file you name, splits it into events by timestamp, and opens a window at
  the first `ERROR` line.
- Groups matching error messages that occur within a configurable time gap.
- Keeps the lines before and after each window, applies your redaction patterns, and
  writes Markdown, JSON, or CSV.

## Commands

| Command | What it does |
|---|---|
| `logslice report <file>` | Build a report from one log file |
| `logslice rules` | Print the grouping rules currently loaded |
| `logslice redact --test <file>` | Preview redactions without writing a report |

Use `logslice report --help` for the full flag list.

## Documentation

| I want to... | Read... |
|---|---|
| Install on Windows | [`docs/guide.md`](docs/guide.md#windows) |
| Teach logslice my error format | [`docs/guide.md`](docs/guide.md#rules) |
| Hide tokens before sharing a report | [`docs/guide.md`](docs/guide.md#redaction) |
| See every flag and exit code | [`docs/guide.md`](docs/guide.md#cli-reference) |

## Security and limitations

logslice runs locally and only reads the file paths you pass. It makes no network
requests and writes only to the path given to `--out`.

Redaction rules are pattern-based and can miss unusual token formats. Review a report
before sharing it. The tool expects UTF-8, one-event-per-line logs; for very large
files, pass `--since` to limit the scan window.

## FAQ

**Does it send my logs anywhere?**<br>
No. Parsing and report generation happen in the local process.

**Can it read JSON logs?**<br>
Not yet. It expects one event per line. Convert JSON lines first or open an issue with
a sample format.

## Contributing and license

Issues and pull requests are welcome; see `CONTRIBUTING.md` for the local test command.

Released under the MIT license.
