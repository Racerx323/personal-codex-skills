# Nautobot cleanup decisions

The homelab-server-configs project recorded its test necessity review in
`Nautobot/manifests/workload-review.json`, entry W-031. Unused artifacts and
duplicate setup could be retired. Explicit local inputs let the offline bundle
tests freeze and verify a candidate independently of a pending operation.
Native database, capture/upload, restore and recovery checks exercised distinct
failures. Their opt-in status explained when to run them.

The storage review identified three different lifecycles. Repository fixtures
supply repeatable inputs. Protected identity and recovery material requires a
durable owner, a content identity and a usable recovery procedure. Private
historical evidence may remain in `.local-evidence` while routine operation
must work without that directory. A retained hash alone cannot recover an
input. Disposable restore qualification uses owned temporary directories.

For a similar finding, trace a required input through its reader and verify the
replacement before retiring a dependency. Preserve historical receipts and
check for active ownership before proposing disposal of scratch. The local
example paths describe this project's contract. Resolve other projects' paths
from their own configuration.

Source records in a homelab-server-configs checkout:

- `Nautobot/docs/OPERATIONS.md`, “Required inputs and evidence storage” and the preceding offline and native qualification guidance.
- `Nautobot/manifests/workload-review.json`, W-031 and the documentation audit.
