# Private scan and decision records

Use Python 3.10 or later. Run the bundled script with these arguments.
Use a new owner-only directory per repository under private evidence.
Use a path such as demo/2026-12-15 under the private root. The parent
name identifies the repository. The import command creates the final
scan directory. The details option takes a filename only and writes
inside that scan directory. Never overwrite it.

```text
import FOLDER security=FILE technical-debt=FILE code-quality=FILE --scan DATE --vault VERSION --revision COMMIT --filters none
review FOLDER --previous LAST --previous OLDER --details comparison.jsonl
summary FOLDER OTHER_REPOSITORY_FOLDER
```

Supply only available categories. Use unmapped for an unconfirmed category.
Omit unknown metadata and describe filters explicitly. Confirm scan order
and scope manually before comparing. Use one completed scan per folder.
If an export is rejected, keep the original private, reconcile its actual
schema and counts, and qualify support before retrying. Empty input needs
independent confirmation of zero findings.

The importer accepts UTF-8 JSON arrays and CSV with equivalent headers.
Each source finding needs issue_id, issue_type, file, line or start_line, optional
end_line and message or description. It preserves original bytes and
checksums alongside manifest.json and derived findings.jsonl. Unsupported
unlocated records need a separately reviewed mapping.
Never silently discard them.

Technical debt component rows use vendor, component and example_paths.
Keep the original version and licensing claims in the private export.
The register preserves null scanner IDs and lines. A derived vendor and
component key suggests continuity. Verify all example paths and actual
provenance before accepting any dependency or upgrade claim.

Match category and issue ID across collections. A changed row fingerprint
triggers review. A returning ID after absence needs regression review.
Compare previous references and signatures across shifted lines and ID
changes. Candidate groups share a rule signature, location or issue ID.
Inspect related calls and data flows for different rules and locations.
Never merge on a shared line or ID alone. Compare absent rows against
filters, scanner rules, coverage, revision and status. Retain prior records.

Create decisions.jsonl beside findings.jsonl. Use one JSON object per
reviewed occurrence. Copy the exact ref from the current register.
For example, replace all illustrative values before use.

```json
{"ref":"example","kind":"insufficient","state":"open","priority":"P2","reason":"Artifact unavailable","evidence":"Inventory E1","assessed_revision":"reviewed revision","trigger":"archive restored","validation":"pending","deployment":"unknown","rescan":"pending","task":"W-001","next_check":"Compare signed archive"}
```

Use [the classification table](assessment.md). Set primary for duplicates,
task for actionable items, next_check for insufficient evidence and owner
and task for deferred work. State is open, deferred, local, published,
deployed, verified or none. Keep deployment, validation and rescan fields
independent and cite results or reasons for inapplicability. Preserve
previous decisions before changing them. Never edit original exports.
The utility validates structure. The reviewer must substantiate the claims.

Imported equals assessed primary plus verified duplicates plus pending.
Insufficient evidence stays pending. Verify category coverage and prior
absence separately even when pending is zero. Use a new details filename
per comparison. Keep detailed comparisons private. Retrieve older evidence
by the previous references and collection times in the comparison.
