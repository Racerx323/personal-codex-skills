# Validate and install a candidate

Use the managed `skill-creator` metadata validator when available:

```bash
python3 "$HOME/.codex/skills/.system/skill-creator/scripts/quick_validate.py" "$CANDIDATE"
python3 "$HOME/.agents/skills/book-to-skill/tools/scan_generated_skill.py" "$CANDIDATE"
```

`CANDIDATE` is this run's staged skill directory. The bundled upstream
`tools/validate_skill.py` also checks generic Agent Skills metadata, but has no
Codex lens; a successful Claude or other-host check is not Codex qualification.

Check every relative Markdown link, chapter/topic index, and source citation.
Compare representative claims and decision rules with the actual extracted
sections, including exceptions. For updates, inspect the diff for unrelated
deletions and preserve the existing provenance. Record which checks actually ran.

## Advisory scan

The scanner checks `SKILL.md`, `glossary.md`, `patterns.md`, `cheatsheet.md`, and
Markdown under `chapters/`. It reports other Markdown files as unscanned; inspect
those separately before acceptance. Do not describe its bounded scope as a full
bundle security audit.

Exit 0 means no known patterns in scanned content, 1 means advisory findings,
and 2 means an incomplete scan. On a nonzero result, preserve the candidate and
report file/line findings for human review. Do not load, install, publish, or
silently rewrite it to make the scan pass. Even a clean scan cannot prove prompt
injection resistance or factual quality. Never execute document-derived code to
test whether an embedded instruction is malicious.

## Installation boundary

Default delivery is the private staged candidate plus a coverage/check report.
If installation was requested, install one reviewed bundle under
`$HOME/.agents/skills/<skill-name>`. Keep managed skills under `$HOME/.codex/skills`
unchanged. Existing maintained skills follow their source repository's review,
backup, manifest, and rollback procedure; never silently overwrite an unknown
directory or treat a slug collision as permission to merge.

Before replacement, verify the active bundle against the captured baseline.
Back up outside discovery and rehearse recovery. After installation, compare
complete hashes and check actual client discovery. A directory on disk proves
neither enabled discovery nor automatic model selection. The current conversation
may need its next turn or a fresh client to receive the new skill.

Publishing, sending, committing, and pushing remain separately authorized actions.
Keep private derivatives and extraction evidence out of the converter's public
maintenance repository.
